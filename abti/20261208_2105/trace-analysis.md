# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.35", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 91.59387496765703, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `aeb1873e1c8947b08e3af0955ce5d780` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5a97355d80eb41b4b891dc5ed7760e97` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6c80a4ce67554c47973b0981967b1fa8` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `52c3d91fa7e04dd58a3a87d9781c142b` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `955a5bc0a4cc4f67b506ca31882bfc80` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `622c3ebcd8824d6bbe2a3e6bc3acd25f` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `936112159ba54573b9c0d1702a27158e` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5612881306dc46d78f3bb726187547d6` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1d4236dc01094a1b9fac2124c864d7af` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1661c8dfc2764da4ba3e492155a458f8` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `956bb221b5054830a86290322d8ca08e` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cb0e8a27852743b0a184a798bd8fc22a` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 41, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 72, "motion_identity_observations": 62, "physical_input_events": 267, "semantic_identity_observations": 72, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a94536636aef4a57854c69be17ba57b9` at `28.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d8887067aa60424a8f067fd32b3718cb` at `28.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f0c4d7287e6a4bc486d5a78948bdf932` at `28.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `48cc1557a5b1478ba72d8fda4efbb4a5` at `29.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8b5f16520cd9457592081490cb9984be` at `29.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3e21d23869e643a4bd14b78eb4b249e2` at `29.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fed0dfee1d8c4f3ca3e0ea2991e48e44` at `29.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0c198f6259814ae7965c342f3f2e3ef6` at `29.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e31a5438500e40369ee59b790cec93f5` at `30.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2b9a71e691a54cdd96c4169a407f0974` at `30.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `37031c1ae20d480ead82e3620017c83c` at `30.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0706a507e7d14945ba39a69ef50cc071` at `30.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_2105_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.34"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6308, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [6.228118364000693, 16.68242014304269, 33.7048078320222, 8.722910477896221]}, "macro_acceptance_attempts": 0, "macro_compilation_attempts": 0, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 5, "rejection_reasons": {"expired": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2999, "prompt_tokens": 94814, "total_tokens": 97813}}, "bytes_written": 22213586, "dropped": 0, "dropped_essential": 0, "events": 6246, "finalized": true, "flush_complete": true, "flush_duration_s": 8.718401659280062e-05, "instrumentation_overhead_s": 1.3370752418413758, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.21626623522024602, "total_instrumentation_overhead_s": 1.3370752418413758, "trace_bytes": 22213586, "trace_writer": {"bytes_written": 22213586, "dropped": 0, "dropped_essential": 0, "events": 6246, "flush_complete": true, "flush_duration_s": 8.718401659280062e-05, "instrumentation_overhead_s": 1.3370752418413758, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.21626623522024602, "total_instrumentation_overhead_s": 1.3370752418413758, "trace_bytes": 22213586, "write_errors": 0, "writer_busy_s": 1.268043639138341, "writer_terminated": true, "written": 6246}, "write_errors": 0, "writer_busy_s": 1.268043639138341, "writer_terminated": true, "written": 6246}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.076475, "p95_s": 0.0887, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 293, "mean_s": 0.015022050590117688, "p95_s": 0.017606097972020507, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.112, "p95_s": 0.1341, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2c3c43736f10449ab5163105b68619a3` at `80.58171155792661s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.5872358740307391 s; successful requests 291/291; stage samples 1152.
Value: `{"recommendation_age_s": {"count": 279, "mean": 0.37655283768759795, "p95": 0.5872358740307391}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 279, "mean": 0.37655283768759795, "p95": 0.5872358740307391}, "inference_s": {"count": 291, "mean": 0.12780926494476708, "p95": 0.24404242099262774}, "preprocessing_s": {"count": 291, "mean": 0.03679908965306222, "p95": 0.07893718394916505}, "queue_s": {"count": 291, "mean": 0.06700026409386872, "p95": 0.14899245195556432}}, "submitted": 291, "successful": 291}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 1, "cpu_agreement": 0, "dispatched": 2, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 279, "selected": 1, "visual_view_counts": {}}`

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
Value: `{"blarglike": {"decision_count": 293, "lifecycle_samples": 293, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 267, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 293, "cpu_suppressed_by_lifecycle": 30, "dispatched_actions": 267, "effective_actions": 268, "physical_inputs": 267, "selected_action_decisions": 268, "selected_decisions": 293}}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 12.702665, "p95_s": 33.704808}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 6.5389920979505405}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.34006734006734013, "lifecycle_s": 59.4, "observed_s": 20.200000000000003}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 2, "cues": 15, "unattributed": 2, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 6.5389920979505405}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_2105_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 6.26626775006298, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.014062848989851773, "provisional_before_first_decision": true, "request_id": "9e5be3f04ed446f68d8fcfbf4a8bec84", "stage_timings_s": {"commit_s": 0.021479014889337122, "eligible_wait_s": 0.0008186259074136615, "inference_s": 6.228118, "request_preparation_s": 0.00022936007007956505, "route_to_request_created_s": 0.00140839209780097, "scheduling_s": 0.012689923052676022, "validation_s": 0.0004373200936242938}, "validated_objective_delay_s": 6.264648000942543}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 125, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_2105_r01_01_blarglike_blarglike", "guidance_event_id": "b03c8dbc3b73403e9565ef0c814a1e01", "guidance_request_id": "9e5be3f04ed446f68d8fcfbf4a8bec84", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2105_r01_01_blarglike_blarglike", "guidance_event_id": "ea93429019c44bc49256373cab3c281a", "guidance_request_id": "9e5be3f04ed446f68d8fcfbf4a8bec84", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2105_r01_01_blarglike_blarglike", "guidance_event_id": "9f25f4ca071f4bcb9a41d3617aaeb46a", "guidance_request_id": "9e5be3f04ed446f68d8fcfbf4a8bec84", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2105_r01_01_blarglike_blarglike", "guidance_event_id": "ce759b569dc34b5a803ffa3f03e6d378", "guidance_request_id": "9e5be3f04ed446f68d8fcfbf4a8bec84", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2105_r01_01_blarglike_blarglike", "guidance_event_id": "8c3ece5fc22b42aa9ba2210e16de24d5", "guidance_request_id": "9e5be3f04ed446f68d8fcfbf4a8bec84", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b03c8dbc3b73403e9565ef0c814a1e01` at `5.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ea93429019c44bc49256373cab3c281a` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9f25f4ca071f4bcb9a41d3617aaeb46a` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ce759b569dc34b5a803ffa3f03e6d378` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8c3ece5fc22b42aa9ba2210e16de24d5` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `94730c5db79c49a49d3df4d10da72711` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `347718693e554f04a053ab3783465c36` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `90ef1b0f6ec147efa042b0d3ceccb63d` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0750ec39f0ff43bea03b4cb6723d259f` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0a2bbcc5f91f4e7fb0da44aa076c168d` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0098922511814b15a0ee7fd0a1fd5718` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a90e4744223e4245850307c89220fc5f` at `7.4s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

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

### V82-08 — Evaluator isolation: PASS
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 1}`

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
Value: `{"context_reuses": 0, "events": 353, "malformed": 0, "scene_transitions": 0, "trial_events": 353}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 221.886 | 0.009342858293203124 / 0.011951867956668139 | 298 / 0 | 263 / 30 | 0 | 0 | 263 / 0 | 267 | 0.23465751532869839 / 0.2546355900121853 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 291 | 216.674 | 0.16552239676290975 / 0.3045339609961957 | 291 / 0 | 1 / 278 | 26 | 0 | 1 / 1 | 2 | 0.234664490504656 / 0.23613438894972205 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 279 (100.0%) |
| Strategic LLM | 5 | 3.723 | 16.334564 / 33.704808 | 3 / 1 | 2 / 0 | 0 | 0 | 1 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 1 (20.0%) / 4 (80.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 267}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.009342858293203124 / 0.011951867956668139 | 298 / 0 | 263 / 30 | 263 / 0 | 267 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 291 | 0.16552239676290975 / 0.3045339609961957 | 291 / 0 | 1 / 278 | 1 / 1 | 2 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 279 (100.0%) |
| Strategic LLM | 5 | 16.334564 / 33.704808 | 3 / 1 | 2 / 0 | 1 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (20.0%) | 4 (80.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/279 | 0.0% | no attributable action-effect or objective-progress evidence (253); recommendation rejected without an execution outcome (26) |
| Strategic LLM | 1/5 | 20.0% | valid guidance was accepted/influential but no attributed action outcome is available (2); no accepted, applicable guidance influence record (2) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 146 / 2 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 145 | 145 / 0 | 135 | 135 | 0.0 | 0 |
| 60.0–80.58192589995451 | 0 | 0 / 2 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `bf93f0c7f4994a5c88b89d65a5a88484` |
| 1.2 | 0 | 0 | 0.0 | 0 | `9604b694bda14c458c86981dba0ce593` |
| 2.2 | 1 | 1 | 0.0 | 1 | `48ad29d38c6f4b48a180d58e4326a74c` |
| 3.2 | 1 | 1 | 0.0 | 0 | `395f39a512c54c68ad440890fbb5055c` |
| 4.2 | 1 | 1 | 0.0 | 0 | `46f13b40e68549da9f5cfd8c8175a74b` |
| 5.2 | 1 | 1 | 0.0 | 0 | `86a2e5ed8a224f7695edef46a2cfd966` |
| 6.2 | 1 | 1 | 0.0 | 0 | `32208e32c199410b9f9da1ac5ef87ba5` |
| 7.2 | 1 | 1 | 0.0 | 0 | `45a7c9349cd64d5a9487f5f49cad24db` |
| 8.2 | 1 | 1 | 0.0 | 0 | `7d1e756036db450f9cd0994486fa960c` |
| 9.2 | 1 | 1 | 0.0 | 0 | `8e4e8845f81d42b7b8cd6c1d5b8961eb` |
| 10.2 | 1 | 1 | 0.0 | 0 | `3183aaa86e4041708af43a8a295ffffe` |
| 11.2 | 1 | 1 | 0.0 | 0 | `c0107b22e8a54674bf8a63f8c86da0aa` |
| 12.2 | 1 | 1 | 0.0 | 0 | `fce13dcc1e224e009d9c8c3b9a027278` |
| 13.2 | 1 | 1 | 0.0 | 0 | `84e5263e76f2492b9d8bfd3f3f1e86f2` |
| 14.2 | 0 | 1 | 0.0 | -1 | `76d7ad2a4d0e41349062716afef22dd8` |
| 15.2 | 1 | 1 | 0.0 | 1 | `83f2aedb29a54077bfa90d61ba3e40da` |
| 16.2 | 1 | 1 | 0.0 | 0 | `06b64afce4324830a23c6da9f80f3341` |
| 17.2 | 1 | 1 | 0.0 | 0 | `2eb464ab7fd547bcaa1438297d879368` |
| 18.2 | 1 | 1 | 0.0 | 0 | `7e9e5f428fb84e77a1e696bdcc5a574f` |
| 19.2 | 1 | 1 | 0.0 | 0 | `fb63d95467544cae8285efe5d6f2ccb3` |
| 20.2 | 1 | 1 | 0.0 | 0 | `95d8ef3dbeee4d81a6ac166da3c601d6` |
| 21.2 | 1 | 1 | 0.0 | 0 | `c0dcb21c10124db08b02311fa9642b80` |
| 22.2 | 1 | 1 | 0.0 | 0 | `6e36016f33234cf9af637bb0526f3c56` |
| 23.2 | 1 | 1 | 0.0 | 0 | `b7f908bc8ed24a6a809fed8cebff91fc` |
| 24.2 | 1 | 1 | 0.0 | 0 | `287aff779d0c49949b44b17761b6ed71` |
| 25.2 | 1 | 1 | 0.0 | 0 | `934b41f40d71450cafe6cb096d16527a` |
| 26.2 | 1 | 1 | 0.0 | 0 | `0ee7a3fcd5e4417ba52801624de7cc83` |
| 27.2 | 0 | 1 | 0.0 | -1 | `2440d5dc16944eacb37256013c32be9e` |
| 28.2 | 0 | 1 | 0.0 | 0 | `e3c5c55c7c604bf3ad82e8177f6a500b` |
| 29.2 | 1 | 1 | 0.0 | 1 | `bb6dac0a3c85415daaae2824b1bf268f` |
| 30.2 | 1 | 1 | 0.0 | 0 | `ac8a046c8501419e9b51cc51eae6abbe` |
| 31.2 | 1 | 1 | 0.0 | 0 | `4eea3991d82d466e995884c806cfc181` |
| 32.2 | 1 | 1 | 0.0 | 0 | `9a35fdfff93046a082bd0c887bd0f3dc` |
| 33.2 | 1 | 1 | 0.0 | 0 | `584fe427dd334da0a6db42afb06a91b1` |
| 34.2 | 1 | 1 | 0.0 | 0 | `6ca1de9581b541e3a6c93acc3a2957ce` |
| 35.2 | 1 | 1 | 0.0 | 0 | `500c8c7cd1cc4e6bbbcfc9acf70fd0d2` |
| 36.2 | 1 | 1 | 0.0 | 0 | `fc9dc466b9c64f1cb0afbd1b99eb4e3f` |
| 37.2 | 1 | 1 | 0.0 | 0 | `100bf5a946684abb9728b7c68697e375` |
| 38.2 | 1 | 1 | 0.0 | 0 | `76782bbd64f8401cabe1c21408b37b08` |
| 39.2 | 1 | 1 | 0.0 | 0 | `bb7a38e96a9445f1a3302d243ed69869` |
| 40.2 | 1 | 1 | 0.0 | 0 | `a689aaf2a2ec437c90c032a68a5c454d` |
| 41.2 | 0 | 1 | 0.0 | -1 | `f0382d2548944dc9bd30df6b6d448e34` |
| 42.2 | 1 | 1 | 0.0 | 1 | `067d1da545734dbd889cdb48d450c2a5` |
| 43.2 | 1 | 1 | 0.0 | 0 | `df22f82569c646f1b7b74a2639b50099` |
| 44.2 | 1 | 1 | 0.0 | 0 | `343c2319277746f49fa03d93cf80109f` |
| 45.2 | 1 | 1 | 0.0 | 0 | `80c4c9d5f4ea46f6a3181cfdbdf67da4` |
| 46.2 | 1 | 1 | 0.0 | 0 | `3e380d2e90dc48ecbfd5c9a58fb4d0b9` |
| 47.2 | 1 | 1 | 0.0 | 0 | `49a2efbf798d44dcb62fdb894b01f5ac` |
| 48.2 | 1 | 1 | 0.0 | 0 | `059c0e20a3a74c5e9500803ef5c311ce` |
| 49.2 | 1 | 1 | 0.0 | 0 | `74b9eb8a57d2406b88fd3c000677e74b` |
| 50.2 | 1 | 1 | 0.0 | 0 | `4b097b72218e4905948747e21ed866bb` |
| 51.2 | 1 | 1 | 0.0 | 0 | `33d96d20fbdd4eadbf00192bbe1d72c1` |
| 52.2 | 1 | 1 | 0.0 | 0 | `0b503899b5be4270a4f4abb5d161a739` |
| 53.2 | 1 | 1 | 0.0 | 0 | `9ace411d57a44c88a210048420e8d050` |
| 54.2 | 1 | 1 | 0.0 | 0 | `f83be8dace364b04aa87b0a033b8b14c` |
| 55.2 | 1 | 1 | 0.0 | 0 | `8099017565374395a18cb08afee2afaa` |
| 56.2 | 0 | 1 | 0.0 | -1 | `6b0e5b3e555c43e5b2278815f3424063` |
| 57.2 | 1 | 1 | 0.0 | 1 | `6010a9dbaf0e4cfba269d60292b46415` |
| 58.2 | 1 | 1 | 0.0 | 0 | `53154e96f4e04d49beac080293761965` |
| 59.2 | 1 | 1 | 0.0 | 0 | `e230bdf420984e1dae7f8857f1a1fbfa` |
| 60.0 | 1 | 1 | 0.0 | 0 | `8306587701b940cf915d349d931a6956` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | c774e74304844c9a827a644112f404c3, f10a5c9f0d43413e87f3b32f25bc7c42, 28e18bc8f36b4e3081f05502ccbe37e7, 08adbac6f2ba490abd6d6b88e8189313, ac2110393b394876951b4539b6bfc609 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383, action:88dec47c43791522 | 7407b7aeaf46400ab339a650985572ec, b767eb2ccbe7415c81ce0673aaf57c38, da12b33ef847434bad4c618d03ea4f8a, e82adbcd7c3849e8a0be30900f35e826, f6ca5590a18f426da502ba97fc39c3cf, b422e1269def4c1bb448fc7e802d85d9, 136da14be6ed45aca1fbcde2942db7fa, 9a5d9e29917d45279dfaef06317ee20d, bcfbfc1dd9244767988293287ad8cba5 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5edfd0ba74444b839f9f8abfe41018f4` / `gga-1:blarglike:80` | 69625a25c67b42549ca5fd9e16be831c, 2c1ee865f1f1415a83325eb6c28ba6ab |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `df56f550e7d54162802247ec4fa975a7` / `gga-1:blarglike:440` | 54c9f81f5f824d9b9cab234a4f11e60e, 3102f2950f584fc1aab4b6524aa561c0 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `42c013eecac6436ea779c262016cf131` / `gga-1:blarglike:444` | ae2efe1d917147ef941f0cf641af7ada, 166da90767344f24b03dee5b5840a4bd |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c8301187a09f46b18fc3efd7865f79ed` / `gga-1:blarglike:452` | 064c68c6fead4848a95c3d8b3bea8af2, 8a934d61e8b94c10a8d91a531580c922 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `92a7a9be1ed34772b9f0d1c313b14aa0` / `gga-1:blarglike:456` | a0d4475efc464a528782a34db642f40c, 0c3db083cef641a7a24513a26e867ef4 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `05cb0718fb904baca79c6325d6fbfc2d` / `gga-1:blarglike:464` | c2be049c40d6485582c66ca2cd77d3e0, 0b9be4939abc4b88b1a7748a77970cb9 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `3a7efac5d2884b3ebf1926d134b06b1c` / `gga-1:blarglike:472` | d88cadfabb4b4ef8b9cd529a72851e0a, b4f66cd695854e33b305ff184af6089a |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c5e50185ecb04f73834d9e57ea0a4168` / `gga-1:blarglike:476` | 902d4555c7fe4c16a319c33d04a17d58, 8c49d0180e9d4357b9ea2bea8486c7d4 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6fc1896f253649419e254a079ab6902d` / `gga-1:blarglike:480` | fe01491fbf6948dca12ebe34957425ac, 91577bad62a34fc1b6a9e112b281e723 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `eeea1304a08c4fd1bbdae8ba7d85dd0e` / `gga-1:blarglike:484` | 9378d01fa6a84e87a0a4918560c61b9e, 585d917ba8434c01870d307b1c796de1 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `fa36f1ac72a14aa3a2a6f3470fe6a94d` / `gga-1:blarglike:488` | f0993b6d8d424ff094f42ea41d6799db, fc5e510befe54dcf86e9db82acd3761d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `637acc05a2064532b9c1ebca9423f032` / `gga-1:blarglike:492` | 1fd200a6e1a548bfbb8e0f7d0a85ff9a, 8115279ef3d94b48aa332e7453a5602b |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 1 | trace_explicit_signal | b062367956cd459f8cf9457e7d75a56f |
| objective_misalignment | 1 | trace_explicit_signal | b062367956cd459f8cf9457e7d75a56f |
| stale_guidance | 1 | trace_explicit_signal | 2c3c43736f10449ab5163105b68619a3 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=279
- **Strategic LLM:** insufficient_outcome_evidence=4, invalid_or_erroneous_recommendation=1

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 2 | 5 | 4 | 4 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=2 | 0 / 0 | 0 | 0 / 0 | 0 | 16 | 0 / 0 | 0 | measurement_applicability_or_extraction | alternative_visual_anchor_missing=196, lifecycle_state_not_applicable:success=28, lifecycle_state_not_applicable:uncertain=68 | 19fde34b69d943be897139a6174b2fe6, 300a4a27a31d4658867cd64638f34efa, e0dc86c2b98848fc8dca78328987d91f, 76fa7753938f48cb853649ec34da8026, d3154a963ee44fb096914a0c3c64145b, 246ec531a1bc4934b9ded98cb41488cf, a36adfc9933e4df386ba5d1cfd0f6693, 6f32b7f780434f11a855fa169921aea0 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 162 | 6 | 101 | available (136) | no_positive_active_gameplay_evidence=131, two_frame_activity_or_title_transition_confirmation_not_reached=131, no_confirmed_post_dispatch_gameplay_input_interval=128, feature_frame_not_fresh_valid_or_same_episode_scene=107, current_terminal_loading_or_overlay_evidence_blocks_active=18 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_2105_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 72395554507446c38e601f349392894c
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 41adafb70d4248e4882b077d8abd100b, 8370bcc8075f4feab61c11dace22c82a, 4e351ccb3408496b9ab1d7352d5413c7, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 4433ce53bd1d4d31b93463f536d4f916
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 53.6s; refs: 19fde34b69d943be897139a6174b2fe6, e0dc86c2b98848fc8dca78328987d91f, 76fa7753938f48cb853649ec34da8026, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 01691bdc5f4444d7bd48d6584344e7dc
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: aeb1873e1c8947b08e3af0955ce5d780
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 251a9ec337c74b7faaef50ba7d972ee1
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a90951bccd5b4b0bbab11d459ccd86aa
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 5 times through 1.4s; refs: d817168c4c834710bf850520fc52af4a, 318094d36e9c4658838ff45c0e69afec, cf18377a69814ed28d52008488c3adc7, +2 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: e1588639b0aa44e89fa6df8baacfbcce, de40201ed01045fdb6e4ceb03b9ae292, 8a177a7987ab40ec8dbfe73d15a7d110, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5a97355d80eb41b4b891dc5ed7760e97
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6c80a4ce67554c47973b0981967b1fa8
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 4092f778d6244668a6866873440aa0d2
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: b2f666e2723649078616aee8564fd7c9
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: 52c3d91fa7e04dd58a3a87d9781c142b
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 983368be0c504df99256881f7b0922a8
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: ccfd9694a749469d90b64d922757aeab
- **1.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: 955a5bc0a4cc4f67b506ca31882bfc80
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: f3c8d21ed9cd4953abda8d7c574a24a2
- **1.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: 622c3ebcd8824d6bbe2a3e6bc3acd25f
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 6e6d467f39294cd3ac1223c183977c1a
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: a2e9f32279a444cda7c02d2a0d9f3c0f, b6617a8b743a48a0b22a2e262125cd9c
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: eeabae6afb05448d8c066bda777105d1
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 9e48f8a85fca4edbb83fd915eff2bb83
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: c9183b79f3e846e59b5b9ba316e2451f
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 40a680598f814137be1fc299dce7c167
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.16, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.16; entities=[]; refs: 5612881306dc46d78f3bb726187547d6
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: e1da6f7447054039863bb3dcdb7349de, 0a898d259b9e4473b88a12ff17264396
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: da12b33ef847434bad4c618d03ea4f8a
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: 41740e58bf5c49e8b0b7b32d0ee4d45e, 55bfed3367094c89978b97e089d6aec5, e2d7a9d4d4bd4d60b23289c179668cc1, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 9d8397964ed94bd29aae97f97c79409f, 0c0d8f1fe953403ababe57e9a29b3421
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 41aa74c6e20b43a793439a4f94ed6d25
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.16, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.16; entities=[]; refs: 1d4236dc01094a1b9fac2124c864d7af
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d27c8e7c75304da1bf539b2b048bbd00
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 1cd6c67c90d34232b8ff2192e7a8d1cd
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.16, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.16; entities=[]; refs: 1661c8dfc2764da4ba3e492155a458f8
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 2.8s; refs: e9c1741d79964629b72e166500db23c0, 31795c2796554ef495ad48f207dbbfd4, 89032856a6a94f57a49ffdc9b4a7d88c
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 4d460f8b79074a538e8c2670edc25588
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 2.8s; refs: 584ffed9ac614580b56416207db24353, aaa2d9f7ec444702885640ebe9324dd5, 327f905f9b8144d0938dfcc35945d9c6
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: cb16f673278d4fbaa4ffa4c7534026de
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: 956bb221b5054830a86290322d8ca08e
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 47db258e77c74a0fbf69336ba9bc8ebe
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 91bb563f57374abbb0c6d2030bd0b21f
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: cb0e8a27852743b0a184a798bd8fc22a
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: a72093f1789e4b37b3ccbd971df31919
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: af2d6c97c6234ee0b45b4c43d3be92ac
- **3.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:60; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.2s; refs: be501f012c374330be05e927689d529d, d3c4ed28013a43e7baa48a63eeff70bf
- **3.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:60; expected_effect="produce the documented effect of ArrowRight"; refs: f6ca5590a18f426da502ba97fc39c3cf
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 15 times through 5.8s; refs: 113030bc57f944148f7515f8064c12b7, 8a55419b793149eaa0d60a67a35a04de, c49dae09518c4c4eaba1e41c414daceb, +12 trace refs
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:60; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 3.6s; refs: 5af8bb269fa344f9b44a7ee8ccebd845, dc2eb07dbf7d4a9ea35863b5eecfbecf, 370c6e71fb914fdd97a13e16b7784944, +1 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 7e605bf6145241fd9e69b634b9cfbef1
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: 15a675280cab49adbdf223495e98ff9b
- **3.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: fd312eb52d334065a528b418685186ec
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 80f67e6c0fcc4aa59261beb15ef6e706
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.43; entities=[]; refs: 5d3ee60a76a143c0950f3c57e002a4e1
- **3.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:68; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.6s; refs: b537f07fb8124d6993cf5a8c293c6c61, 5627a414d1b24e5d86ba9fbea1f52671
- **3.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:68; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 3.8s; refs: 5d8e520ac9234bd4b7152aab7b3b2884, bc9718137a3347679cec16455f82ed91
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: da5ffd3167fd4136ac162eab93db5df3
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.43; entities=[]; refs: cc9c13c1add241f5addf32b426f53aab
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: df7826e8df9c4f23ad535927d8421826
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.54; entities=[]; refs: f4819f90e52f4be7a0521b6b9b760c46
- **3.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:76; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 82f0bb0dd65b45a3a2af1c33b432e45a
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:76; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 7.8s; refs: e7dfce0bb97542028851836cbb708f9a, 6a10826e7f3146d489756e514ee569cc, 410c80088822439c8d078307c571614a, +18 trace refs
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 0b44c4e820d04cc2883b12a215e67639
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.54; entities=[]; refs: 7fa54620faa8474eb500af23bf09bbfe
- **4.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 16719c9cb3924883b0ca2e2e0970f888
- **4.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:80; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 6762be713a7b408182046378b8d65649
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 2ef28e963e45465ca33b23c6ca9acb40
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.54; entities=[]; refs: 6c465c5d16ed4b70878581311a796524
- **4.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:84; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 19 times through 7.8s; refs: ebae04116eef47969c6d594249bffa15, 39627efd7e5840e28ed290424d38d604, ef4d7810bd83412c92eadf183e7f9362, +16 trace refs
- **4.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:84; expected_effect="produce the documented effect of ArrowDown"; repeated 3 times through 5.0s; refs: 5eb1a70e0f344bfbb9a9ab8db5984f36, 7e6b225c8e2b4891914540b2734e0a83, 6c2edf9c1c7c4456966bcd9a284899bc
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: ccc9d3864c154c1dbf6f483a05f6045b
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.54; entities=[]; refs: f278a0f277174010ab90d4cccbf48519
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 7a9caccb6e50415b911e72cd1cf91c3d
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.54; entities=[]; refs: 984f0fdbac3740138d96d056df4ca24a
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: b149134bc12c4b589b4ce6c2e3702e6b
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.54; entities=[]; refs: 7276bd042f344d309131aa774b5b809b
- **4.62s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:76; changed_cpu_decision=true; visual=unclear; refs: c00cc30460eb4ffbbeaa52c09a4c4840
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: c28acd75527c4f68946c772f68e4bbce
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.54; entities=[]; refs: d499730e278a4b5385ff72b22c672444
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 20b531b6c76a4d14b0fb28358ac4f398
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.54; entities=[]; refs: 15f725c774494f4080f265c32b29eff1
- **5.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:104; expected_effect="produce the documented effect of ArrowDown"; refs: 3aab3c831c834412835c4e70cb101925
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 8a3a715730504aba82106768ef85aba2
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: c68cc65d48ee41149f099a0c596e1dc5
- **5.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:112; expected_effect="produce the documented effect of ArrowDown"; repeated 6 times through 7.6s; refs: 5159e923d532457dab9f01ea902816d9, 1375f73c4d8d4390a04517f8bc40e39f, e54af6d7475e4200a4e1de909e14f9bb, +3 trace refs
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: d7299391a4154dc59c992cfb4021600c
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 664492f38d7e4d2a8c7d12f3da1c5ceb
- **5.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:116; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7a61e97c5e7e4e0d82de164c4f0ec602
- **6.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:120; state="active"; refs: 9878c2690ac346598db142249be604fd
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 31e5d3a138664e1582d690755cb4040a
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 6dc70660d803413985545d00e2628491
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: bdae45bb4d1842c99f19d9f0372bc522
- **6.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:128; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e551ddecefa64575a16297100ed202e1
- **6.54s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, gathering nutrients from flowers and batteries for power, then reach the stairs down before the battery runs out; score is fl; obs=gga-1:blarglike:8; reason="The primary objective is documented; the immediate objective is to start from the title screen."; refs: 64b4e794dfef42d3a515494644033a6c
- **6.54s | G1** Objective validated: Traverse the turn-based dungeon, gathering nutrients from flowers and batteries for power, then reach the stairs down before the battery runs out; score is floor number multiplied ; obs=gga-1:blarglike:8; refs: 126cfeaae048478bbb8f408d70f493fc
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: a58dd958e5b64e009f6a7c540b9ea1e2
- **6.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:132; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 60787a1194d842ca98e5b69f4658172c
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 2760c1f36e7f48f994fd5ec989e926ed
- **6.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:136; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 22aecee161994d1fa14310e9c91a0dbb
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 83cafccaa2f64e44a5c7c9b4103f5673
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 248f33bc8e2f4965b5d887115c8c927c
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 40d65a20e8e441f9aa18c87aa25ca1e0
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a91d5646e7314c42b00c666e56b87e20
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: 9f51d7b06109407189208849fdaa6ab6
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d4fcd49b5a8f436bb5ed0b361fa7b943
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 4f719d7e51a74b8888a6b2c20c2b48bc
- **7.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:156; repeated 2 times through 9.6s; refs: b9f9387fc1894a0f902ecaa14990a52e, ecc6df9d690743c7a36bb79b3f2551e7
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 454f03ab4a8341b985204543eae51ae6
- **8.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 27 times through 13.2s; refs: ab903dd45eb346b5ab78e657d0fd53ff, bbc4c78e8446454aa0da6d6e29604b0e, 6a59821611154669967497bb34cb5d15, +24 trace refs
- **8.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:160; expected_effect="produce the documented effect of ArrowDown"; refs: 8ee9b1ab91b54c1fbad5c22ac66dde95
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:160; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 13.2s; refs: ce0b520d65f44084b6bb47a8356a9990, b015608fc2e04393aa8c633f7c0511eb, af21281b1ab442899807c3680eb41a52, +24 trace refs
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 17d12fa2a99e4159a643498190f208bb
- **8.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 1f52602005f940908aa2e18d6562fca7
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 0c4c4648f9b94ea8a1b1752d9b75035f
- **8.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; repeated 13 times through 13.2s; refs: 9d5eba27c4ba4f5f8143d2e92d4db08a, 0d2e23fb8c074cf1b0e9324c0421cb2b, 0b1624f68f334c01b91cc83ad6c2fbd2, +10 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: d23899753b934468ba7abea6e2355b7b
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 4a9b6d995c0847eb952fd37be49b0ae9
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 52f100262fa74877b23719926bd13738
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 7d66884e58da4d2d85a6331146d63762
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 4173f7ed36274700b531a329d8fd5c36
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 263f3b6ffb8e454680d8dd32898e9617
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: b93fdb05a9d24e91b13cd637bbb47587
- **9.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 50f479bdb6af4bc4ad7ce62daab9555f
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: a645e172f4ad4ec795d3b31735ee75aa
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 3b6b423d901c483ebe1f72f5b16a0bd7
- **9.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:196; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 99d34e32df964a02a656e3a4ca8b3274
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 0ec90043106843f7b674bdbf59f03edf
- **10.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:200; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3830497545264f45bf4e08dbe6284adb
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 72cec8c1f52b4e56abfcba546bd61817
- **10.30s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:160; repeated 260 times through 79.47670003492385s; refs: 6e4eef724c9f466f84c269f17dc19552, 4c5dc30778cf492c8324632ca90f1e32, 874f4d6d1e004f779614092ef354a9cc, +257 trace refs
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 82a6b837f6ec465395997741301d4e9f
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 36d8d3704a1d420887a7f48298dcf51a
- **10.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d4017e0caf684bf3876fa9ea49953e89
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 4a018f8d2821424cae5c78d8ce0a11c5
- **10.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7e57822f240c4c4c859a00060e024ea1
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: a153bbb250f8405a90dd0fd660e7d8ce
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 0b1e49c4b6244257a9dcfceccac31ae6
- **11.40s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:228; repeated 2 times through 49.2s; refs: 1510f308c6784e88871c6ded87d44cef, 849d47c0407e4b93ac861fbc788aa4c8
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 0df3ad330a4c4de0a5772c3efe26e9b9
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 8ee091221d784020ab1f47010b029409
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b188fea917e545b98eadfceb2c12111f
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 8bf7cead20d849928d123d1c1c0a389d
- **11.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ecd0c4f7e20a40fba6525f3ad108e846
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: fd3f7d21fd8c4056b19bf9f77efe65aa
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 86071275789444b5a74ab5f822f75b9f
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: effd1961f3a4487fb3924a2f27f8ba5a
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 2c66b727036b40fea133dc8b8dd40176
- **12.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e68236b1220b48c597a31e6d07d43502
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 6ab72eeba42145cd90b00c8cc506c98d
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 656f42ff6e1847b18e9ef76c24d2e0bd
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 0e1a3e40e46a4796bfb951cf51b59148
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 28aa0f04852946a5832bfef78a9b31d9
- **13.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:264; refs: 7766f6a155c04742863e4bf6c1e07486
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: b06464fa6c0d4bda9952c87d8ad8f03d
- **13.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:268; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 14.4s; refs: 695a88eb86fd4e5f88bafb7e30bfbbf9, bdeb2af7f22f415893b05b5470b1a849, baed1e1272fc45349cd4865f0f0e8464, +3 trace refs
- **13.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:268; expected_effect="produce the documented effect of ArrowUp"; refs: 8ad927d0de6c4084a415d8b227e37105
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:268; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: eb95c79799974416a46af412f8b44dbc
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: e190f414c1e1454991a056ce91ce4402
- **13.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: b9e9282ab9754bd48fec2e416bcab763
- **13.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:272; state="success"; refs: 4dcf85165e6d4d0bb5c86b56e3d15272
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: be2e68514dd643e69580029fa357ee8c
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: 6facf3be57594d4e897223540502c52e
- **13.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 189f0b1fd1be4491b92c018c9d43a940
- **13.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:276; expected_effect="produce the documented effect of ArrowRight"; refs: 4d466676892a4c30afd0ee538f892d90
- **13.80s | G2** Lifecycle success; obs=gga-1:blarglike:276; state="success"; refs: 4068343b4374452691bc54ccce0b5dfd
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 14.6s; refs: 0e8ed54106ab4317bbb5663ac09819a7, 6155a1aa91764385a184f67b8e88be0a, 5089bad9b6d744db97506937eddfaaf0, +2 trace refs
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 82abfc5b1be44946bf8d8e952d6e0de0
- **14.00s | G2** Lifecycle success; obs=gga-1:blarglike:280; state="success"; refs: 5f0358cd7dfe47f7a54f36c4dcce2310
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 06f88d0e06284822ab18e01c5667480f
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: 68e443c7fd164e49803379df6f54308d
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 2e77548ad8ee4e5ca73dc18820684851
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: 82803e071f5c425fb31bbd3f1d4b7e45
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: 2109526c426b4fc6b40073ab132702e9
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d43985e936ab499db5f55324a08fba82
- **14.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:292; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 24 times through 19.2s; refs: edb7322211544b6ab4e75cf9ed74c208, 45ab9e27ae7a4e068e4e49a229f42c9d, c2539583d8b94a5aace37ac06155eb15, +21 trace refs
- **14.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:292; expected_effect="produce the documented effect of ArrowRight"; refs: 660e7a4cc80a49aa8a011c7f964e1bba
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: 7ca7d08699894116aad8dc4fad589bc0
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 461636355d9c4d10b192917d3d963ca1
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c1714300ad9e481f86978150fbdc579a
- **14.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:296; state="uncertain"; refs: a67be82bb0b34bb3a45c51e781de5477
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 19.2s; refs: 694db5b7ffe94e4babe6dacaea360506, 643d33fbf2674873ad2ebbc914b408d3, 1a7f021d7cd646d3bdcac3bff37e6247, +20 trace refs
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: a7edd5339d254883826125ffc257e2e6
- **14.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7df4f890b9684b36a79846f2a4a913bf
- **15.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 4d47055fd6f94acbb0bdc6561bcb0881
- **15.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:300; state="uncertain"; refs: cddd160f6c924844a16190791be8260d
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 9bc3702279c04c9cb7e03d6a0c0cd037
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: df7a39a6de8e453d980241521435aeb1
- **15.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:304; expected_effect="produce the documented effect of ArrowLeft"; repeated 11 times through 19.2s; refs: 136da14be6ed45aca1fbcde2942db7fa, bcfbfc1dd9244767988293287ad8cba5, cb2c1d809ef74acbb96b6627dc8b4ebf, +8 trace refs
- **15.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: 155127459e9b4a3eb6828bbdea2e4d51
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: daa44fd1152647a3a4f2d7c9c4354feb
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ce56b44b976b4998be8a6be7aa47e764
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: ab2d1c7120bf42cfa59098c67e46f93a
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 358560ac54474ea39e5bb1b6c409ce62
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 6ea7b423b37e445ea021c56e921696de
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: b7335007666648248bf5856862a954a5
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: a80445e0427249a48b5ca00a275ba563
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 6af2d734c5d94c21ae8860a4ffa398dd
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 526d2c3b592e494ab6b741d8d2fb06f9
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 340da503b67e4d76a38f7ca4a458db08
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2dd03b7ecb2841b2b54ec1cedeb823bc
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: afd78847333442efa01c9a2f3ad85eb5
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: fda471a8339f4bd9bd8eeab9894acd55
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 897a5c16b6274875a48e32c58121f7e6
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; repeated 15 times through 19.0s; refs: 17e8ec43ead14494bf23695ebad783e4, 9d396a456058480a8a3268d03efd19c4, 61bb73da8bcd49b9a6086ec49cd6975a, +12 trace refs
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 8745cd1cdfe94596b03fd31c126613b7
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eb02159ff8924ad39dbeb237c6cfb455
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 3e044ef19a7e4bfb914fe4c5ef903044
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 05ebb7d6608540309b1a46001ed9c419
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: ee6c7d5dd44248c39c75e6ea6fdecdb3
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e6e7c9828b0a433ba5f31c82f29559ca
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: df0652a7b29b4313badccf498f7f5d89
- **16.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7f1fcf82872344eeb5814b9709bf9c34
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 43429289ddf1453281f2037757d2cc79
- **17.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c38fae24b7cd4dacb37cc40f136b5a92
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 93d1b519116b4773b94419ade6710283
- **17.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 89154d5239414e8f9ea1e5e700fefecd
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: dbb4350bd50c40399e091ad4b02c6bdb
- **17.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 378b425d2e924f27acf13d32846ec58d
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: 4857a22fcec34c8a890eabd7e0f15be6
- **17.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f37d677aa0b3459c93d4ae68c3c03b05
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 5d8221a8a51e477aac94f44fb2194e8c
- **17.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cdb8597efe9e48f492382c146cd65fd8
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 358e9429df484033a165c6bcc1316932
- **18.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:360; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b5e6ee7671574f9eb1ec85c6f63e673b
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 62a16470d1894c5e8402b614181d075f
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 0c9895a8c9864ad29a931788d2885495
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 795c4cde96b7472db019d6704e5796bf
- **18.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:372; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a1c0ca26d1254cadb73aa043e02bd1b0
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: d774c2a363fb467ba5a93d8fd570f74d
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 27ecc23e60494c3aa39a91b0b43ca691
- **19.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:384; state="active"; refs: 730f519f11134d819d9df861321c5cea
- **19.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:384; repeated 2 times through 21.0s; refs: d7081b7c41a0463192ab5bfffa9f6c9b, e76f4788d9704a40819d4ca7a5cdec81
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: c535fc317b3a4ff0ac4e0d3b40d72361
- **19.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:388; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 14 times through 22.0s; refs: 3ccd641d95e041f596d7b68f46bff045, 1ed44b13f9a04fdfa21fe360498e3f25, 28462ef314d147c0a29d4f47d35c3fa3, +11 trace refs
- **19.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:388; expected_effect="produce the documented effect of ArrowLeft"; refs: 41e99399bbb0448096651faee5534dc0
- **19.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:388; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 36 times through 26.4s; refs: 9248c39cab3a40e4a67f3b5ada694e17, 44310a95a5a9402c9f19715f6f434c58, cdb7e91ce4fb4e18afb969c99dba5087, +33 trace refs
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 3a949424c4624369bf211fb2301917fd
- **19.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d4a542a7c218475282617d2e423c84fd
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 87f5d55a46d647d98a9614174aa6b2e9
- **19.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:396; expected_effect="produce the documented effect of ArrowRight"; repeated 8 times through 22.6s; refs: 3cd50784652044c8bca4fa0c59ea9a08, 14c3797a405d460e97b9c47fa79d667c, 61b007b89fb846c1bbb3e7cc4ea5cefd, +5 trace refs
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: a607116782a24076851ca5356fce5bba
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: ab343b1753d246b89e8a1a4ec68f9025
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: b58cf459b4d04750b71aa3c62463bca3
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 65c46a03876149f793047a41723ac717
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e7c6186ba7f94189a54b2446742ba49a
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 42ec8e42e2ce4022b3c2d2cc4ab52f39
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c9946c30c6de443eaa956e0e6c1f7253
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: 7e8d88de52b442a7834955f07731a5b1
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 39fad177dcc44b4ba62ca26e87f584a4
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: 064148acbfbc4a1bbf9a9fbcd517bad7
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: 9000907ee9d749a390cdd7ec956bd3cf
- **21.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:432; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: e7a9daa5594443ff8297d4f39786d355
- **21.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:432; refs: f622225dd2e54c96bee7a94270e72d42
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 99f3548600d64b06b0b4ef7b036cd443
- **22.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:436; refs: b9d066f9c5af4d6aa9c16062844abfde
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: eec7742a80b44fd98ab59e14378d13eb
- **22.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:444; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 22.4s; refs: 288ae840f2a6440ab3a28e1742b331ac, 80cfa561e5dc46ea9bf8574dd8dba0de
- **22.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:440; refs: 94bf6f99292c480095b1e330aecb1f78
- **22.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:444; refs: 86b89258bd034af089844979209079d3
- **22.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:452; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 22.8s; refs: 1f89fbe37f5b4abcbade6c9498e5b03c, afd9eeecf3ec4b7d87c110dd968edb4d
- **22.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:448; refs: 375973114bac43e8a174567a344618a5
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 85ff63406d4049b78836ae4415660710
- **22.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:452; refs: abd5969ddd52493eb89e992e7134993e
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 6840bd602b1e40d690fca330aa96fb22
- **23.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:460; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 23.6s; refs: ac077b203e814044bc5546639456d8af, 7f9a44353eff4b3cb8b0c32e4fa8b0c6, 1965a54e1d2844ecadcf8e08ef0f4293, +1 trace refs
- **23.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:460; expected_effect="produce the documented effect of ArrowRight"; refs: d1b245e0c85c452cb32fd342216eedee
- **23.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:456; refs: 587a12ddc0be44f9b989ba4e3902904d
- **23.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:460; refs: 9b37396d033b454c8ca55a1a26b4b415
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 0e19af087f3b4c5c90096439666e70c8
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 7053f338820f460f9d71db5578946d0b
- **23.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:468; expected_effect="produce the documented effect of ArrowRight"; repeated 4 times through 24.6s; refs: e409cd7cc9e1433d97a9e92ad04fdcff, 767585fc4d1d45308fad69ac6ecb88cb, 6f1e6edd69cc47ad901835532196977c, +1 trace refs
- **23.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:464; refs: 3b2b0e9c6f584f698c145d333710beef
- **23.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:468; refs: a742ea1c20e042c1ab37ea59ec9f1479
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 11596f623bb84b00b3f7294d65f9f4a7
- **23.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:476; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 24.8s; refs: 1f7e2c94c77647de9e13946fa4bde9c2, fd64cff2840f457fb42999d85054db40, 50990b3d6ca440abbf6d324b92d704fd, +3 trace refs
- **23.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:472; refs: 78f8eee2d4634f5b89a490eab5b3a683
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 1ada99b822ed44df8a2b2a1792563445
- **24.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:476; refs: 22f81132c260415a8e356c3894f2fcb8
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 63f4d3f0211e444c8c6c021cd94faf91
- **24.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:480; refs: 4477096880564408a333bc8017a5d953
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: edee49b2528e4847a4d5733eaa692f26
- **24.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:484; refs: 149850d6687747e488834f8992ea5eaf
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 83c839275f80482fb05c1ebfab6a474c
- **24.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:492; repeated 2 times through 26.4s; refs: 4e8ec3d510a04a5aaef9e6734e092cc2, ca97e0ff96974766b2546d1eda2333d8
- **24.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:488; refs: 8dead5feafc84820bb5730973fce279b
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 0e671c8982394597b89f3f14e17c61da
- **24.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:496; expected_effect="produce the documented effect of ArrowRight"; repeated 10 times through 26.6s; refs: ffaa4811c08c4ac6a4200514bf475d97, fc3c4c84fad64f738be171b628053ff1, 7ecc6c3899e1488f95312f7c2fa2c629, +7 trace refs
- **24.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:492; refs: b605b4bb8c5f44ae952159a1d8a0fd7c
- **25.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:500; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 73c48585a42e4438956d931c0207c9af
- **25.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:496; refs: ae513dfdf7c349288aefb396974a0a78
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 914c093dab244faf9aca362a09c5fc2e
- **25.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:504; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: d1ee0255701c4c858d1e83f544ed0c9c
- **25.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:500; refs: e83307e2a3e348b3a6e0fe60828f662e
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 1a33f0f149fc4bfcad955b42ef776ed1
- **25.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:508; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 25.6s; refs: 71e6de0efdc0466890d69d6ccb0c652d, 038cd3ca561c459aad66d59101de9ed5
- **25.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:504; refs: 87da5d29085543b88c85deb68d7885b0
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: f3dec24f773a446589eca3bf29de7dfb
- **25.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:508; refs: 9e4c6b876b6044e3b5c516d4698cf496
- **25.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:516; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 26.2s; refs: fbc613bb23c54eb09cf3f21d9159498d, 8356eb5db8b94005a250998fbb939f8b, 51c0675a724246949569f3e3dc1dfec5
- **25.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:512; refs: a82eb9d1c1aa4679ba928ff120daf95b
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 41965220c8bb488bb4ba0ad5dea27e48
- **26.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:516; refs: e868eb838ae740a085fa8f8a2f0ce6f4
- **26.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:520; refs: fc25a6bac5d84a8aa23202f3de2fc586
- **26.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:528; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 060039d78aec4f4c8b2e973f6af379ce
- **26.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:524; refs: cfecb16cb4ce466bb73afe7c99e46260
- **26.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:532; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 5e2025b2efa74e2297d8da741bff5308
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:532; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 9cd10e2c16d845999fa8c61b53e9647a
- **26.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:528; refs: 4527d1bc0f2b4e048e75602f329af903
- **26.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 48255996c8374655b89477cd7a7e763f
- **26.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:536; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 54e2a86658dd40e99e6b77c172f3ba35
- **26.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:536; expected_effect="produce the documented effect of ArrowUp"; repeated 28 times through 32.2s; refs: e68e0e3d969a466a8424a73b3b93b30d, fef74b1420bf48569af62bac811b99d0, 09158d183ad54284ac5d5177c6ead154, +25 trace refs
- **26.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:536; state="success"; refs: b8b61b4fffc64e419b60bf7f5b17e443
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:536; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: ed77cd4983864d5a96e47e2fa03c3ecf
- **26.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:532; refs: 914be8dc06394eb2abf76bf37d96277f
- **26.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:536; refs: 313ec87e91a54ab282dad6380f03dc71
- **26.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:536; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 1c8d6bd583264435a3cbe9075e79f6fd
- **27.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 16076319176f44f59d543683c6735c62
- **27.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:540; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: e009b2eeed5b412cbe426a494a5ea73f
- **27.00s | G2** Lifecycle success; obs=gga-1:blarglike:540; state="success"; refs: d8bec4bf6efb45ebacb465a1593216fc
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.8s; refs: 28c5789bd8ad464aa78a20443147870c, 810b2f1f58b74f649d0047a929217638, 8957a36a5d5b44969e22b521827e3e75, +2 trace refs
- **27.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:540; refs: 9e79a226fa4a481091a265558149943a
- **27.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:540; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 528709fd34f54608bbacb936e72810a9
- **27.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:544; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 6 times through 28.2s; refs: c9b2380593d14c479e0c7ca89577e837, 1939d1a24e504fa79727506143838eee, 85bd126870fa4f938e0014d1d66fa0bd, +3 trace refs
- **27.20s | G2** Lifecycle success; obs=gga-1:blarglike:544; state="success"; refs: 512d8c81a9184c1084f18f27dbf20289
- **27.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:544; refs: 0c410fe0933e498cba01a93f9f5a726e
- **27.40s | G2** Lifecycle success; obs=gga-1:blarglike:548; state="success"; refs: db73b5e6e70f40abb3be157e6192577c
- **27.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:548; refs: 8477b8708f844f2a96f2b4a814a54bf8
- **27.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: af599b9ff5864dc380435fa785d3e405
- **27.60s | G2** Lifecycle success; obs=gga-1:blarglike:552; state="success"; repeated 2 times through 27.8s; refs: 365b4006ad9d4474b15c9bdd169d6da0, 3289b25f026e474ea053e551b9674a75
- **27.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:552; refs: a43a58c29fbb44d48f6a69f2df6110ec
- **27.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:552; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 66fb6eb42b9241a6ae7baaae5918b5bd
- **27.76s | G2** Entity state changed: threat appeared; state="appeared"; refs: a9a405b94812467ab2024f1364246e3b
- **27.76s | G2** Entity state changed: threat appeared; state="appeared"; refs: fdbfda9be17c40f29c26240cf0af14fd
- **27.76s | G2** Entity state changed: threat appeared; state="appeared"; refs: 3805362a7bd4405992857a5553c154d0
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: 3e3745c00e834b9eb62ee3a932c6f9d8
- **27.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:556; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fe5a3ddda5124b4395a04480204c832d
- **28.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: 2e753d26c9f0453db42c7bc94e1b0ca2
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:560; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 32.0s; refs: d06df194509446c8a2486a75d262fe28, 20b47eb024324ee2874428ca092f1557, a74a542c7852465eb797d7c8459f2888, +18 trace refs
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: 423b07470cfc4f379436b945b3bc0b0c
- **28.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:560; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dfc790281d4747fe89fb4d6bcc19fd77
- **28.03s | G2** Entity state changed: resource appeared; state="appeared"; refs: 987595d8cb454f0985f3646e19db7c51
- **28.03s | G2** Entity state changed: resource appeared; state="appeared"; refs: de2e2ff4005045a3ac6d31495239bfd8
- **28.03s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3e6ad64b2a1744f38c745117fc575596
- **28.04s | G2** Entity state changed: threat moved; state="moved"; refs: 10578d763fe7498a89befec0ce50e6da
- **28.04s | G2** Entity state changed: threat moved; state="moved"; refs: c542ced826054b16a5697dd6aed3d402
- **28.04s | G2** Entity state changed: threat moved; state="moved"; refs: a42f65b1a11b4ad596957128aeed36c1
- **28.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 20b4d359fafc4563a052477bfcb25be7
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: 6a125e834f994f71b0370ded23a63557
- **28.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:564; refs: 8fe6de3da252497388d5761ceb91e6ce
- **28.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 482341b21e07431887a93662dbc48119
- **28.31s | G2** Entity state changed: resource moved; state="moved"; refs: ceebe5af5613423da26183cbc6903be1
- **28.31s | G2** Entity state changed: resource missing; state="missing"; refs: 2f66115a422240f282e3c4328999b784
- **28.31s | G2** Entity state changed: threat moved; state="moved"; refs: 1e748a2a29324ae4a6beb16abb7b9fd9
- **28.31s | G2** Entity state changed: threat moved; state="moved"; refs: 918cf3013f834a5b930c6b888fa3a61f
- **28.31s | G2** Entity state changed: threat missing; state="missing"; refs: dc93a780992449a1a9f7e46876338ffa
- **28.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:568; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 8a9678a0884c4f9ab7d27e53c63ca7ab
- **28.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:568; state="uncertain"; refs: e6f0febd68264e88830f87212655562d
- **28.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:568; refs: e566b472a09b4d93b0713bc6ba1be4c1
- **28.40s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.79, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:568; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.79; entities=[]; refs: a94536636aef4a57854c69be17ba57b9
- **28.59s | G2** Entity state changed: resource moved; state="moved"; refs: b25d4e9671b64eb3a8d392c78ef4c1ef
- **28.59s | G2** Entity state changed: resource moved; state="moved"; refs: 9cd6937d974641a3936c999f62c582fe
- **28.59s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0837ce8d80944ca4854b9474701ec3cb
- **28.60s | G2** Entity state changed: threat moved; state="moved"; refs: 2e181b6f22a043fd9268d6af78eb4890
- **28.60s | G2** Entity state changed: threat moved; state="moved"; refs: d89c4818d5ea46cdac4b65355e51e997
- **28.60s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 9a4e3126feb34724916f6b61137d64a8
- **28.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:572; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 3 times through 29.0s; refs: 9c249eaf17b244e79cb091ca8de5ed18, 2879d7c2aa9544dca2c62ec0c38a862f, 84e4889d6f99441d8f0ca2a1a0028c9c
- **28.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:572; state="uncertain"; refs: 55cb6c1705194951ab3c631703bbcf06
- **28.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:572; refs: 05dcd235b5e64181895d5046b54ced3a
- **28.60s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.79, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:572; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.79; entities=[]; refs: d8887067aa60424a8f067fd32b3718cb
- **28.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:576; state="uncertain"; refs: 1e10f8f1a9734465892f847097aa2ac5
- **28.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:576; refs: d57ac4ec6a264fdfab073e8e2e26fb0a
- **28.80s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.79, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:576; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.79; entities=[]; refs: f0c4d7287e6a4bc486d5a78948bdf932
- **28.87s | G2** Entity state changed: threat moved; state="moved"; refs: f2bf65a8c6fd4173bc89744662a389c4
- **28.87s | G2** Entity state changed: threat moved; state="moved"; refs: b40b5e65816e44f48d357579d1421f1c
- **28.87s | G2** Entity state changed: threat moved; state="moved"; refs: 3ee19dd0f44c4d7fabe183f61eca759c
- **29.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:580; state="uncertain"; refs: dc071d93c8eb4e50943aaf49558130cd
- **29.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:580; refs: aa727990fd034f7e8dfcd7df0e1c6263
- **29.00s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.79, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.79; entities=[]; refs: 48cc1557a5b1478ba72d8fda4efbb4a5
- **29.13s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:444; repeated 17 times through 35.856452086009085s; refs: 7b4325583c4842a2b1b7abc8abea76d0, a0c3daceee4e4cf688862afa6bb70f55, 1ba3bd8aa3fe495ea0444f9afe3668b9, +14 trace refs
- **29.14s | G2** Entity state changed: resource moved; state="moved"; refs: 0f5e8032c84344318bb5d737d432f2ef
- **29.14s | G2** Entity state changed: resource moved; state="moved"; refs: e893518bc22d4ce18b8208fc67c9f101
- **29.14s | G2** Entity state changed: resource moved; state="moved"; refs: b6989075236d4f45bf9258e5873ceab9
- **29.15s | G2** Entity state changed: threat moved; state="moved"; refs: 0f09dea30fc7438fbe9620d07f901726
- **29.15s | G2** Entity state changed: threat moved; state="moved"; refs: 757ff95b36a340f4aaf8cef714aa7d79
- **29.15s | G2** Entity state changed: threat moved; state="moved"; refs: 97366295287a40bab32429b6f0f9b6c4
- **29.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:584; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 7bd1cec8637f4b179222dfdd9c9c0d4c
- **29.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:584; state="uncertain"; refs: 72f561a19b3c4f0a9129207346aee9e4
- **29.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:584; refs: c6f49ac0d0de4d41a4d5e6b9582b8673
- **29.20s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.79, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:584; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.79; entities=[]; refs: 8b5f16520cd9457592081490cb9984be
- **29.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:588; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 14 times through 32.0s; refs: 96da4f7e66c342dfac05957b458ad48f, 1ed6d1bbbc8649878152472f937ff7af, 0adaf48ff5b6437d80ccb17f7f0b438a, +11 trace refs
- **29.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:588; state="uncertain"; repeated 16 times through 32.4s; refs: 021ced1fc9e742e5b08d9b50bc80d9a6, 06b9b8a0cb0c4e539838e86a73189834, 8ae6ab91da294cceb60bbab118aaf57b, +13 trace refs
- **29.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:588; refs: 407b80d5c1794637896bdedf8967096e
- **29.40s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.79, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:588; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.79; entities=[]; refs: 3e21d23869e643a4bd14b78eb4b249e2
- **29.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5505aea6727142ecb6ac71c63642cba6
- **29.43s | G2** Entity state changed: resource moved; state="moved"; refs: b35df858212a4a5f91494549bfa496a8
- **29.43s | G2** Entity state changed: resource moved; state="moved"; refs: b7508cf235ba46519aab86e6c46a791c
- **29.43s | G2** Entity state changed: resource missing; state="missing"; refs: 174ac9df373a455c824878145f33c472
- **29.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:592; refs: c09ac3723afe4a878ac662f6626d10fc
- **29.60s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.79, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.79; entities=[]; refs: fed0dfee1d8c4f3ca3e0ea2991e48e44
- **29.71s | G2** Entity state changed: threat moved; state="moved"; refs: 7ccfbac80b5646fc8eb9ea4c9ff9b8f3
- **29.71s | G2** Entity state changed: threat moved; state="moved"; refs: 9bfc58f4dae245a2985b9ea83d69e339
- **29.71s | G2** Entity state changed: threat moved; state="moved"; refs: 90852938ed7e440d862f8daf1de976f6
- **29.71s | G2** Entity state changed: resource moved; state="moved"; refs: 6c8e239a3500480d8a52bdd047d7c949
- **29.71s | G2** Entity state changed: resource moved; state="moved"; refs: c79578c93a63492e9655e2aec44873c1
- **29.71s | G2** Entity state changed: resource moved; state="moved"; refs: 91f21a4b4ae64e18a1797271e9721468
- **29.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:596; refs: d13d239e48814eb391e4c38cd2da316d
- **29.80s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.79, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.79; entities=[]; refs: 0c198f6259814ae7965c342f3f2e3ef6
- **30.00s | G2** Entity state changed: resource moved; state="moved"; refs: c54ba2001b83493a930d00a6b36468e3
- **30.00s | G2** Entity state changed: resource moved; state="moved"; refs: 38c56f3d751f43048f96a60be7064eca
- **30.00s | G2** Entity state changed: resource moved; state="moved"; refs: 4137253f739c4beeac44cd4516b1e426
- **30.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:600; refs: ab41969ed8724b88a41014cfea5f549d
- **30.00s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.79, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:600; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.79; entities=[]; refs: e31a5438500e40369ee59b790cec93f5
- **30.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:604; refs: 077e810174f444f4928b3b7ec5c6ad8c
- **30.20s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.79, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.79; entities=[]; refs: 2b9a71e691a54cdd96c4169a407f0974
- **30.26s | G6** Learning update: action_sequence; obs=gga-1:blarglike:460; outcome="repeated_stagnation"; refs: 7407b7aeaf46400ab339a650985572ec
- **30.27s | G2** Entity state changed: threat moved; state="moved"; refs: 14f6e695f67d47618c04af34b371c592
- **30.27s | G2** Entity state changed: threat moved; state="moved"; refs: 55613d765ba04d0cb2cb8d14c2d814fb
- **30.27s | G2** Entity state changed: threat moved; state="moved"; refs: a5e558f0691b4b158d3465275f2e8d16
- **30.27s | G2** Entity state changed: resource moved; state="moved"; refs: 0ee0a5fbc7364b6583a6f6690973cbdd
- **30.27s | G2** Entity state changed: resource moved; state="moved"; refs: 921061920606426aaee456e38a5bd1f3
- **30.27s | G2** Entity state changed: resource moved; state="moved"; refs: d9528c26735d470e82a5270139fea64d
- **30.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:608; refs: 8090472f417e48e59ed3c48904b03d1e
- **30.40s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.79, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.79; entities=[]; refs: 37031c1ae20d480ead82e3620017c83c
- **30.54s | G2** Entity state changed: threat moved; state="moved"; refs: ca7705b4785e4efb851a86b117846c3d
- **30.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:612; refs: 7d9b534d4d184a14b14ab80aa9a9687b
- **30.60s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.88; entities=[]; refs: 0706a507e7d14945ba39a69ef50cc071
- **30.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:616; refs: 0662a372e0af418a816133c904463ad3
- **30.80s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.88; entities=[]; refs: 063074602fd54344a719ba2e54c6da99
- **30.82s | G2** Entity state changed: resource moved; state="moved"; refs: 5d8e4d80dbe7407da49c4f0540ceb628
- **30.82s | G2** Entity state changed: resource moved; state="moved"; refs: 4029fad9ec5f44acba9d28ecfae83d0f
- **30.82s | G2** Entity state changed: resource moved; state="moved"; refs: ad262414a9fe474bae01ddaeb53720f4
- **30.83s | G2** Entity state changed: threat moved; state="moved"; refs: caf3933cc2d44dcbab972d9b6ddc9c35
- **30.83s | G2** Entity state changed: threat moved; state="moved"; refs: facb698f3090457d8f1f4fff1a93396f
- **30.83s | G2** Entity state changed: threat moved; state="moved"; refs: d8a6dd52a3ad4ca6907ff83e8a7a334f
- **31.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:620; refs: d74ba2dc7a1a4dba984ab3d3468f36c4
- **31.00s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.88; entities=[]; refs: 6792137f8d2b4d09ab7d7ac0aef23c53
- **31.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:624; refs: b953b387e62642e2a943848360ec6a99
- **31.20s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.94, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: 2d8e14a3f7d5446abaab5e1e4a427dca
- **31.38s | G2** Entity state changed: threat moved; state="moved"; refs: 8b7701e861f1456bb3df014058b7ae82
- **31.38s | G2** Entity state changed: threat moved; state="moved"; refs: 5c1058e1fb584d3084d335a83a40868e
- **31.38s | G2** Entity state changed: threat moved; state="moved"; refs: 6035e96084524de298581eac208a4915
- **31.38s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 656a035c9be64b5984d378a8cc86df9b
- **31.38s | G2** Entity state changed: resource moved; state="moved"; refs: 92beede4e83c41a3b3f4b2c779209c73
- **31.38s | G2** Entity state changed: resource moved; state="moved"; refs: 076ccc087e9c45b2b0dc129ab8a98460
- **31.38s | G2** Entity state changed: resource missing; state="missing"; refs: 3cee8ff840e742faa9abf3f22e720a30
- **31.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:628; refs: 9a26039f30064541b92d47e65cac4298
- **31.40s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.94, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:628; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: fdc99d9799de47ada1b3fa1cd8773edd
- **31.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:632; refs: aac7e8b9584b4a20849de066c251777b
- **31.60s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:632; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.91; entities=[]; refs: e95c02693346491d859bac5f84013850
- **31.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:636; refs: 1e905da2477a4460ac6cf6ea8945fdec
- **31.80s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:636; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.91; entities=[]; refs: 3974c1709a9f49258dc8a46a19acb2d5
- **31.93s | G2** Entity state changed: threat moved; state="moved"; refs: 76b25197487746f698129e1cba7e6ee3
- **31.93s | G2** Entity state changed: threat moved; state="moved"; refs: 39be1af74eba451db23e4b4b0b9efc22
- **31.93s | G2** Entity state changed: threat moved; state="moved"; refs: 5fb9baa8723745ad9e77447174b8b7cd
- **31.93s | G2** Entity state changed: resource moved; state="moved"; refs: ca2c83fd0ff84074b68850bf7fb05d0b
- **31.93s | G2** Entity state changed: resource moved; state="moved"; refs: e7fef8017bb54f1abad0a2bbb06d26f2
- **31.93s | G2** Entity state changed: resource moved; state="moved"; refs: 4cb4ec23672541939d3cd097aa36de6b
- **32.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:640; refs: f21905c3f1424db7971d2448a6f780e2
- **32.00s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.92, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:640; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.92; entities=[]; refs: 5edbbe4eed3f46c78924cbb2d1466322
- **32.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:644; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 49 times through 41.8s; refs: 8f23b4762ea1466895b0b52cc95e9baa, a7ad4ba92a3d4f97928739d7a14b63d0, cd0cf803c3d04ffba03d9bc7636f677b, +46 trace refs
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:644; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 41 times through 40.2s; refs: 01bce5671c4d4b4b95f7de08a6e4aa5c, e8919dd8d17142638f3d858eab8e5313, bad1f4687171481998b4bbe50dca31c3, +38 trace refs
- **32.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:644; refs: 2118a2ea621c49fa9faeaca7210e5ef7
- **32.20s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.93, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:644; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.93; entities=[]; refs: 4bd8536c4b01458f9751552a9b94209b
- **32.22s | G2** Entity state changed: threat moved; state="moved"; refs: aa65fcff92b043b9a3cb99124bc4d972
- **32.22s | G2** Entity state changed: threat moved; state="moved"; refs: 3f1981d3a0964e698e8734a52f6d0c6c
- **32.22s | G2** Entity state changed: threat moved; state="moved"; refs: f0dd85a495654ddfb6394d60c1cfa356
- **32.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 4439f3260cd243ff9b43e188c21b1512
- **32.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:648; refs: 174302909bba4b86bc0db45ba804cf6a
- **32.40s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.93, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:648; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.93; entities=[]; refs: 4cdcfc0750104bb9bb3bd933d787c6c4
- **32.49s | G2** Entity state changed: resource moved; state="moved"; refs: be5148de3c7245618bd73933c0ed5278
- **32.49s | G2** Entity state changed: resource moved; state="moved"; refs: ade8cc5b901044f080ca4bf59d709f51
- **32.49s | G2** Entity state changed: resource moved; state="moved"; refs: 498c952ce2274f9f854efbff6ce0a613
- **32.50s | G2** Entity state changed: threat moved; state="moved"; refs: 4a05c40197e745fd89dee6b55ef3f3fb
- **32.50s | G2** Entity state changed: threat moved; state="moved"; refs: c76a829fccf246d99c5c3b6d694d17c0
- **32.50s | G2** Entity state changed: threat moved; state="moved"; refs: 4775d0a8e1e14e5e91e2177e46ccbf01
- **32.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:652; expected_effect="produce the documented effect of ArrowDown"; repeated 15 times through 38.2s; refs: fb6ecd05c7ed4150b261a2e81e6c389a, 3c50949d9d7c47a7a7ab95b6f2872b70, a5cb7a7d40da417790a703863ca6452a, +12 trace refs
- **32.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:652; state="active"; refs: 8a2ea161dbac42b6a4c6661c0b45e1aa
- **32.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:652; refs: d2a2ccd6a7a24d81a83ab1723f9c74fe
- **32.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:652; refs: 403325f42bd1474bb7d30b02cec5ef5a
- **32.60s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.93, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:652; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.93; entities=[]; refs: dedcd35d073b48b9ab1b40b5139168fc
- **32.78s | G2** Entity state changed: resource moved; state="moved"; refs: 85c973c7b2e74346972c6f3a34af4e1c
- **32.78s | G2** Entity state changed: resource moved; state="moved"; refs: 359fbe8e59934a43913c13765213ac48
- **32.78s | G2** Entity state changed: resource moved; state="moved"; refs: 749d3a038ec54211afe164a82ff2535e
- **32.78s | G2** Entity state changed: threat moved; state="moved"; refs: f6a4bca1f90746e29775a80a02e3e964
- **32.78s | G2** Entity state changed: threat moved; state="moved"; refs: 01278baa63424e9ca166031a885254a4
- **32.78s | G2** Entity state changed: threat moved; state="moved"; refs: 330198ad111a470da86d69a3d7a182cb
- **32.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:656; refs: d44934ef8572426f956e1e13c3038f13
- **32.80s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:656; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.95; entities=[]; refs: 65f88b2c103a4aa982128233faf6f494
- **33.00s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.95, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:660; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.95; entities=[]; refs: 311296c06b454cc4a258efeae7dee70e
- **33.07s | G2** Entity state changed: resource moved; state="moved"; refs: 296fe51458364cf4b894f0f24bc4bad9
- **33.07s | G2** Entity state changed: resource moved; state="moved"; refs: af874317677a4b7891ec5e94c5ffa012
- **33.07s | G2** Entity state changed: resource moved; state="moved"; refs: a57d82ab12964727843e3564778a1715
- **33.07s | G2** Entity state changed: threat moved; state="moved"; refs: 5137ed3e86844b509fb161995d265715
- **33.07s | G2** Entity state changed: threat moved; state="moved"; refs: 4324ac77f5ae4957a4749ab0aeb7c15a
- **33.07s | G2** Entity state changed: threat moved; state="moved"; refs: e5b0d34043b94a6ebe5a3971ac6b76af
- **33.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:660; refs: 5997bedf38024447a838d87377970c52
- **33.20s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.95, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:664; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.95; entities=[]; refs: 31967311f6564a9ab87ec074b54c3265
- **33.35s | G2** Entity state changed: resource moved; state="moved"; refs: 5395124b97e04bfc87e7fb04ac8e881d
- **33.35s | G2** Entity state changed: resource moved; state="moved"; refs: 6a8c3961945440d0907c795e69a90e42
- **33.35s | G2** Entity state changed: resource moved; state="moved"; refs: 297d7f1a03f248ea9f57636ab413f71f
- **33.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:664; refs: fc66ff3a7961446aa3ed60dc7cb4d5a5
- **33.40s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.95, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:668; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.95; entities=[]; refs: 8ecc024435e44e27a35105fe351cb0ac
- **33.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:668; refs: 59de777bde8443c0827fc4eb91b28b0b
- **33.60s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.95, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:672; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.95; entities=[]; refs: 3d790f2c47564b90a9d3c4e4bd8f144b
- **33.63s | G2** Entity state changed: threat moved; state="moved"; refs: df97f60f2ac54258b640ba0e21dd9c8e
- **33.63s | G2** Entity state changed: threat moved; state="moved"; refs: 01709d4ad53e4fe0a9e8e42aa751145d
- **33.63s | G2** Entity state changed: threat moved; state="moved"; refs: 8ff635218cad4ae885dcacf98819fba9
- **33.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:672; refs: cf121fb57b2443528f7e241cac67c747
- **33.80s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.95, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:676; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.95; entities=[]; refs: 03df9f1206d04d5db3bb728ab6fa0b2d
- **34.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:676; refs: db5a261c2e434e309ad4fe32764637a5
- **34.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:680; refs: 4805dba279644fbda917dcf94abc0c11
- **34.20s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.95, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:684; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.95; entities=[]; refs: d55ed6c6962543d6848904aa532c7864
- **34.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:684; refs: 3fb265162a7f408da518d3a6cae3736c
- **34.40s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.95, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:688; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.95; entities=[]; refs: d16b992c07dc444cb9fe7af401287ae0
- **34.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:688; refs: fcd44b1a21d74e63a9a8d9f5e3942310
- **34.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:692; refs: 5872003802ca4d3099f079c097e73842
- **34.80s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.95, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:696; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.95; entities=[]; refs: 02503de61ed64893985136396da296c0
- **35.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:696; refs: 16df39351176496f83617ca0da3c5112
- **35.00s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:700; refs: 1152ddb40554469eae7928498438e785
- **35.00s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:2, identity=0.95, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:700; player_track_id="entity:98a309c64c:yellow_robot:2"; player_identity_confidence=0.95; entities=[]; refs: 7177b3238e8e43adbfdd61d7eb6d5f14
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: bbef09835efc4e41a67eb69bd8d10dcb
- **35.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:704; refs: d9ad4e830df946b7961c61071f40f5d8
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: f041b92c3e4949bbb021c14be1f71cac
- **35.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:708; refs: c417b002a8184216a41d455d0ef3b629
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: b77d341f15124d998f38586a56529862
- **35.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:712; refs: 5e98344d16e744e0991696ed4abf03bb
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 400285d5e9f94238abdfff280e4faa0c
- **36.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:716; refs: c69ad75790154d78ab4c262dfd6462cf
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: ad8e4f94359241e9ae4e4b10c8463189
- **36.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:720; refs: 1056362fc664469d9c9ca078b69224f3
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: e5b1517ca90d4bb9a00479de8c80e483
- **36.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:724; refs: 1fe81632585b4a0a920a4e58f74ab97b
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: cab43730788946c9bd020d43e88e3478
- **36.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:728; refs: 1a7dea54c07a4419ae5539c8992e9dcf
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 8352970952064321b5bd4264f3de8f28
- **36.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:732; refs: d1bb469736b44772aa4502bfa3c18a22
- **37.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:736; refs: 6572d96aabaa4a248a2dd14116362059
- **37.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:740; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 5a39fafec9254f3991114b6c3c484733
- **37.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:740; refs: 623751df850343c194a06693df700fdc
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 764398d27172403eb0b9d805432f4897
- **37.40s | G2** Entity state changed: player appeared; state="appeared"; refs: 0d18d547271d4581a506de48113f4419
- **37.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:744; refs: 2a3a9e96e7dd444dbbdc3cf0f8b277f0
- **37.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:748; refs: 3c5378aa17054c188276e76e5cf3b5e5
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 6c72cd8b72be44c7ad7e0c24895e345c
- **37.60s | G2** Entity state changed: player missing; state="missing"; refs: e804b04aacdd43299dc20157a91e2276
- **37.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:752; refs: 62ce8fe164244123a86a1c6755bbd696
- **37.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:756; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 7fd5c70d31384ade8408b3b4b22d67e0
- **38.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:756; refs: 0085898768324041aac3b35190688f77
- **38.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:760; player_identity_confidence=0.0; entities=[]; entity_count=71; refs: 9398d83bcbc74725b6e5d908f09d3c27
- **38.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:764; repeated 3 times through 45.2s; refs: f8182a9cf695403b9bb8c14b962bd597, b242bc70e03a4f1cb9c9444ce087de55, d98ad59580774246a2e155043dd88e5e
- **38.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:760; refs: 38a83ce3cb2a4f9ba91153a295e24bf1
- **38.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:764; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: d67bf57ef1c04c11b9637b77ed157b8d
- **38.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:768; expected_effect="produce the documented effect of ArrowDown"; repeated 26 times through 43.4s; refs: 77cb4ece2f9c4abe8e02396456a80d6c, 2c43718608644cd88b83c8d51b725bf3, aebcab6f5f5342c78a9e005985c59fe5, +23 trace refs
- **38.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:764; refs: 84e2320aef5148d1ad411b3255ea115f
- **38.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:768; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: c5b74a30b01d449f93e8810ef8b4732b
- **38.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:768; refs: 2113b62df81b4d63baa7a5953d361814
- **38.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:772; refs: af6e8774e13e4681940c044ed63b7318
- **39.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:776; refs: 51893f4dc94f425eb2b6247b70cc597f
- **39.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:780; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 6f89f6df5e0749899b47592454a4413e
- **39.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:780; refs: 378133c98f9e435684fb8d16bc851173
- **39.30s | G2** Entity state changed: player appeared; state="appeared"; refs: 585f987366d74854a5984b6bc9b00d94
- **39.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:784; refs: 5b6ec095f17747d5afc8ec0d76a93d98
- **39.57s | G2** Entity state changed: player moved; state="moved"; refs: 51ac8f54e2d34bf7aa76988a20af0191
- **39.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:788; refs: 2cb1261a720c44c297d732489e4df48d
- **39.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:792; refs: 629c3b246c6b415f93963e4691632317
- **39.83s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 3d0924745efd4fa2b4ce5e79e2721762
- **39.83s | G2** Entity state changed: player missing; state="missing"; refs: f928461e4c7342e5af1cfbb93be93362
- **40.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:796; refs: 39005577d7724351bdca3c6d2711e7e0
- **40.10s | G2** Entity state changed: player reacquired; state="reacquired"; refs: ed4f78dba4a84adaa8079bc3d2fef206
- **40.10s | G2** Entity state changed: player missing; state="missing"; refs: bdf4ad03360c470fafa136f30acb0435
- **40.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:800; refs: 553348d6e3d74ebc880e852adf09d46c
- **40.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:808; state="success"; refs: f797d181fd194dcc9fdcf8f47213dcd8
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:808; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 2eb2d2af95354d8e93d3df9f321d9689
- **40.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:804; refs: bf87c85328854a77bbb223262db3c6ca
- **40.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:808; refs: 38224a3123ab47d29c480b7a878e7a0f
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 436fd17d78c64405ad083014c3f4c07c
- **40.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 42924729c49148eab7ff8cfe78750dc5
- **40.60s | G2** Lifecycle success; obs=gga-1:blarglike:812; state="success"; refs: 39fe49a71c024bf8a192d43f134167df
- **40.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:812; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 41.4s; refs: af4f3dcdb1c94719aac4a936c28a0e7d, 7bee012c5bfa49a3adea0a91983c2369, 203d3dce195b47a5a8474ace808778bf, +2 trace refs
- **40.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:812; refs: 8deb91b6bf7f4ce391d090eb180d6da5
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e313ae95ccb346eea70afec1d3bbd840
- **40.65s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 63dd6f169dae4d589650e82561265ddd
- **40.65s | G2** Entity state changed: player missing; state="missing"; refs: bf1b64e43b934ef89f336a640cd1f054
- **40.80s | G2** Lifecycle success; obs=gga-1:blarglike:816; state="success"; refs: 611ff166523e4869b4cf2e7b2d3b4336
- **40.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:816; refs: edcd8b3d393f4d7c9792e2fed858b8dc
- **40.92s | G2** Entity state changed: player reacquired; state="reacquired"; refs: d1ed647a27164a468bf140346fb75816
- **40.92s | G2** Entity state changed: player missing; state="missing"; refs: e2de3d89d5c6487b92794f8afc106aec
- **41.00s | G2** Lifecycle success; obs=gga-1:blarglike:820; state="success"; refs: aba8051cdd144e1fb091c87e3bdd404d
- **41.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:820; refs: 8ca01421b04d43ba8ea9f32a04f07e77
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1f31911ab3fd488998204fff4b3c6274
- **41.20s | G2** Lifecycle success; obs=gga-1:blarglike:824; state="success"; repeated 2 times through 41.4s; refs: 9170f503e13c45f3baab46695f03665f, 17f5e52f31654b408ceae048bfd000d1
- **41.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:824; refs: a2d95c8645b440bbb64f97f9da76dafc
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2e20584a89a74c568dd949700bb47ec9
- **41.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:828; refs: fe09c2ec59f049df8617793b5350d4a1
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f77705719a8a460f939739ce96ae6339
- **41.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:832; state="uncertain"; refs: a8678db47fea41e292159b3bdde273b2
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:832; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 43.2s; refs: 2a04606460bc48f7bfbf6133eac6720b, 67737cb723504d5eadd7ba2aa7a81bf3, c43dc15e82114debb6af5f3bb7369573, +6 trace refs
- **41.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:832; refs: eced6e64013a4ccfa04ac455d7a0a2a1
- **41.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:832; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 14556fe341084e0d8fcef11df01de6de
- **41.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 5536dd34634d4e0e8a001bb6722cfe69
- **41.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:836; state="uncertain"; refs: 1876a7ad3df24076a2003be245043e82
- **41.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:836; refs: c2b1a5d441474e4b94640f59c7647d1c
- **41.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:836; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eb2e0e21ca7043e4b4d542e37933d8da
- **42.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:840; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 3f71b40b7b2947b9b05c965f94be501d
- **42.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:840; state="uncertain"; refs: 639dbd78ddd341a8b57e0727fe978d76
- **42.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:840; refs: dc514c013a8f4584881b33e28b9a5d29
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 7aeaff43f3e34b819087418b80f58117
- **42.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:844; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 9043b0a975c74b0aba9a72d3a2f9d6c7
- **42.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:844; state="uncertain"; refs: eaf9e98457874611a5cf8d170bb9fc60
- **42.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:844; refs: 548b92c448c84bb0a04ad4c35eceb177
- **42.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:844; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 5493eeac05fe434b9a286414e25d85c6
- **42.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:848; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 42.6s; refs: 48fbbeadeab94995aec74b293fde5195, b3a13eb772004cf5b90df408aa7aaafd
- **42.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:848; state="uncertain"; refs: eb00e1eece884df091f31df80d45c7fd
- **42.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:848; refs: 9eb11ed477b94a60978bc003af7f9543
- **42.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:848; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 1b66e33b5baf49a68d0ab7d242fc4f3d
- **42.52s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 0ebb475dd373466ba6fd802c9595e0d0
- **42.52s | G2** Entity state changed: player missing; state="missing"; refs: c1f96c2037a241bd8cec7e0d2d833320
- **42.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:852; state="uncertain"; refs: 6693a4186b704f3a86f187adc54a1d98
- **42.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:852; refs: 6f779d9b78474c668411503d39d4501d
- **42.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 62c19d61125f4465be0b24e04749d559
- **42.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:856; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 3 times through 43.2s; refs: b7654c8e699e49ea864016f1e271d4a8, 9506975fb1cd4c97aa8f90e32b755652, c98e08c8a8824b11b803ed82577342ba
- **42.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:856; state="uncertain"; repeated 12 times through 45.0s; refs: f4ab4376109d4590a7e661c85d380b21, 5a66d936cc3e4ebd892a140c87d440e8, 5572864d2f634ca786fd25e8c71a7643, +9 trace refs
- **42.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:856; refs: 9f8a6f9e448f48bf9ff001ab7487a41a
- **42.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:856; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 503c91d8e12945f8964abb3e2df30946
- **43.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:860; refs: daf331098bbd4e8eb7d1df2ad9eba43b
- **43.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:860; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 2363ca024867498bb0458e1c7b2b16b1
- **43.06s | G2** Entity state changed: player reacquired; state="reacquired"; refs: c62cafd8ebbe4334a91228ba88d52231
- **43.06s | G2** Entity state changed: player missing; state="missing"; refs: d15b61d96ac64d9da279e8692a4e8903
- **43.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:864; refs: c24f03047f5c4b8cb6500acbe1f97986
- **43.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:864; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: e4ce03bc1a274353bbc71454b9bec36e
- **43.33s | G2** Entity state changed: threat moved; state="moved"; refs: ce117a6bce064d44ba1d770411728503
- **43.33s | G2** Entity state changed: threat appeared; state="appeared"; refs: 52e1435eb90649b2a7f6209917cc02b9
- **43.33s | G2** Entity state changed: threat moved; state="moved"; refs: c9de6337a5a34f21b9a1dfcdb8faa506
- **43.33s | G2** Entity state changed: threat missing; state="missing"; refs: e14853b49e21483daf58d67fe9a2cb80
- **43.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:868; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 12 times through 45.6s; refs: 9692cb868b7b4ed98e3494f6543fb3e9, e2eab3dc7d654812bc9ec9a1d1b72f98, 47ff58c9207d4b7493775729c4a4032a, +9 trace refs
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:868; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 45.6s; refs: b247aba087094ce9a91e43cd618c90e2, bbd0de31617148cba8716de16de4af63, 72996b7cfb834434a729083618c70288, +9 trace refs
- **43.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:868; refs: 65819e0a4f9c44d0a3dd31a0ba346681
- **43.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:868; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: e3464d3bce2c45b1909aab64996f2375
- **43.59s | G2** Entity state changed: resource moved; state="moved"; refs: 593d36a8cc85467e99c8bb0a77424c28
- **43.59s | G2** Entity state changed: resource appeared; state="appeared"; refs: 813a452dcce143cbbf42ff0516c02f9b
- **43.59s | G2** Entity state changed: resource moved; state="moved"; refs: 3f1d33ec5f9d44fa87fd148845211b40
- **43.59s | G2** Entity state changed: resource missing; state="missing"; refs: d2ba1722ccc3425e9e9570e78b0bb44f
- **43.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 4ce72db0b29f42cda40fca894a3c830b
- **43.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:872; refs: 1bb729cc8f12462fb7d63068fa5dc08c
- **43.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:872; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 3add0da24d4b476e9569f5691ccc9e15
- **43.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:876; expected_effect="produce the documented effect of ArrowLeft"; repeated 6 times through 46.0s; refs: 57daf289bd5945b2bac6c7902d4fa45f, 6c75de6b79de42f8a4773b69758c3cd8, 2d6d3ce7e76d488da7cbe2500ca2fd8f, +3 trace refs
- **43.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:876; refs: 437ce4b402ae4aa88fc8438eed9f2363
- **43.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:876; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 560128932abd4068924adbb1b4263a5b
- **43.87s | G2** Entity state changed: threat moved; state="moved"; refs: 566684c1edfd466b93f4d7b79ab7f424
- **43.87s | G2** Entity state changed: threat moved; state="moved"; refs: 6b63412a32a84608aad93a7e20e89760
- **43.87s | G2** Entity state changed: threat moved; state="moved"; refs: 855109000a044c598bc77cff551762d8
- **43.87s | G2** Entity state changed: resource moved; state="moved"; refs: 15770b75bd5e41e799ab03e73590f633
- **43.87s | G2** Entity state changed: resource moved; state="moved"; refs: e89452d8fc764f1798f39b68e3261ee4
- **44.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:880; refs: f64bb3a987534667afcea207560c3583
- **44.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:880; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 805de385ec2a48848cf176241fce1d25
- **44.15s | G2** Entity state changed: threat moved; state="moved"; refs: 2c41bdc32c4e446ea232a2cfbd0da093
- **44.15s | G2** Entity state changed: resource moved; state="moved"; refs: a744aed8da98415ca93bfae9f5ad0ed3
- **44.15s | G2** Entity state changed: resource moved; state="moved"; refs: 72a1a08ee54e4dd4a8bb0f9f8b294671
- **44.15s | G2** Entity state changed: resource moved; state="moved"; refs: 7f265f2eedce486cbc43c48cc8b3acb2
- **44.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:884; refs: b10b81a943c34ff0af993165bb3db70b
- **44.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:884; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 426c8e33e7414e229984a14a117a8b31
- **44.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:888; refs: a634f21c47964eab9643f308ad1c7372
- **44.40s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:888; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 7ba2fd562666423e834eec82959f69c8
- **44.42s | G2** Entity state changed: threat moved; state="moved"; refs: a1f352bbaafd46babc9d3a4f9ae95d17
- **44.42s | G2** Entity state changed: threat moved; state="moved"; refs: d263a0da2bc8486695b54b0ddc97c4ee
- **44.42s | G2** Entity state changed: threat moved; state="moved"; refs: 67f7040e6e194dfcae9ecb642c0a10e2
- **44.43s | G2** Entity state changed: resource moved; state="moved"; refs: abb8fe6d985841aa94ac475e0bba6565
- **44.43s | G2** Entity state changed: resource moved; state="moved"; refs: fdb7621142034315b52cf25a6e729a59
- **44.43s | G2** Entity state changed: resource moved; state="moved"; refs: a0c04c8c121c499b8767ab75ae199918
- **44.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:892; refs: 2acf20fbb01e4c8ebc47d316c78ee502
- **44.60s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:892; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 07637cbf0c314dccbdeb2899f25f6999
- **44.69s | G2** Entity state changed: threat moved; state="moved"; refs: e33087e5bfdd4138a981012edbd69610
- **44.69s | G2** Entity state changed: threat moved; state="moved"; refs: 2778f8867ac54b3796fe1ad8ed35adf0
- **44.69s | G2** Entity state changed: threat moved; state="moved"; refs: 12fcaed6e1314e35a4b15280e70ef731
- **44.70s | G2** Entity state changed: resource moved; state="moved"; refs: aaac39aa21274734b42b7cffb8005ddb
- **44.70s | G2** Entity state changed: resource moved; state="moved"; refs: 7d31786e80ed47d8a984e4db878577f7
- **44.70s | G2** Entity state changed: resource moved; state="moved"; refs: 1701bfbccf324a7bbb47ffb08663f7ab
- **44.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:896; refs: f56872144f464fcf9b4af1c01ae90bbb
- **44.80s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:896; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 2aeaf57da5044a638ef40bbe250eacc1
- **44.98s | G2** Entity state changed: threat moved; state="moved"; refs: a8d9de149bda48cf849a16e6c4a20cd7
- **44.98s | G2** Entity state changed: threat moved; state="moved"; refs: f66b0ea972704fc1a4f732cea95fc0e1
- **44.98s | G2** Entity state changed: threat moved; state="moved"; refs: cafd42bc7c5d44c9be1e427821864762
- **44.99s | G2** Entity state changed: resource moved; state="moved"; refs: 6d9c799852144becb5361c1c65880e6b
- **44.99s | G2** Entity state changed: resource moved; state="moved"; refs: 8ad09e06d04349df8e8b664e5ab9478e
- **44.99s | G2** Entity state changed: resource moved; state="moved"; refs: fd5f07762cfc45ab88d9f340c10c00bc
- **45.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:900; refs: 48eb1ca40aaa4e9c83d89b4d6c31de37
- **45.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:904; state="active"; refs: ff3cccd4ff5c4921a8df0ec3f9e3e57d
- **45.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:904; refs: c680b81b81a545058b6a931f951ac479
- **45.20s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:904; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 94f82985fa1146a0bdad150af3f8e679
- **45.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:908; refs: 009c843f398a46039a916cd54ed960b0
- **45.40s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:908; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 44f1979dd08940bd891cb0aa6c862ac5
- **45.54s | G2** Entity state changed: threat moved; state="moved"; refs: 7caab7fb6ef04631855a833523fb7f03
- **45.54s | G2** Entity state changed: threat moved; state="moved"; refs: 4b25da5be3fe463e97657a0edbcdc44c
- **45.54s | G2** Entity state changed: threat moved; state="moved"; refs: 0f68b6e52a774634af3c69e9f63a29dd
- **45.54s | G2** Entity state changed: resource moved; state="moved"; refs: 5b8e03bf74f94f308db9b5d610afd6b2
- **45.54s | G2** Entity state changed: resource moved; state="moved"; refs: 4d85b2a3e6de4fddb68eda21cbf6f6d0
- **45.54s | G2** Entity state changed: resource moved; state="moved"; refs: da41e11019514e85a779e92889da8b65
- **45.60s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:912; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 348132c009cd48bca01c4ee8cc1c6f18
- **45.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:916; behavior="follow target:pink flower:begin run:entity:ef73ca9b96:pink flower:10"; action={"_behavior_expected_effect": "complete The current screen is the title prompt; press any key to begin before traversing; target_id="entity:ef73ca9b96:pink_flower:10"; visual=unclear; refs: 28edc4c4b18c4cf497d0eb404119f5af
- **45.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:912; refs: fc000b6b7cfe4c91987dfbf5f6e4532c
- **45.80s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:916; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 55b9e1e0098d4e3aaaf81c96e9090453
- **45.83s | G2** Entity state changed: threat moved; state="moved"; refs: 68fc9b6f958b425a812321e7592599c1
- **45.83s | G2** Entity state changed: threat moved; state="moved"; refs: b9f14742b4304bcaa21cb71b17a8f10d
- **45.83s | G2** Entity state changed: resource moved; state="moved"; refs: 86e19f77c59b48c59fc56f7a288ca426
- **45.83s | G2** Entity state changed: resource moved; state="moved"; refs: f070db98ca5b44f382aa0678396efc55
- **46.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:920; behavior="navigate right"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 47fee1cb552f42718d514865899f011a
- **46.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:920; expected_effect="follow target:pink flower:begin run:entity:ef73ca9b96:pink flower:10"; refs: 8efaa4a94a6c494fa01aacafb86e07ad
- **46.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:920; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 02e963c6eeb1470ea14fd8716d68ce17
- **46.00s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:920; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 9c15f8072f694debba03d3d3c4a71ec8
- **46.14s | G2** Entity state changed: resource moved; state="moved"; refs: e3390fce40574a3086d39d1c6443be2d
- **46.14s | G2** Entity state changed: resource moved; state="moved"; refs: d047ab50966b42939a837ba16b32c1eb
- **46.14s | G2** Entity state changed: resource moved; state="moved"; refs: b8eab8893f9c4a27b3a61f21f0f83581
- **46.20s | G4** Physical input dispatched: ArrowRight; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; refs: e03ca3699db34f629ec429ff344178d8
- **46.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:924; reason="alternative_visual_anchor_missing"; refs: a36adfc9933e4df386ba5d1cfd0f6693
- **46.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:924; reason="alternative_visual_anchor_missing"; refs: 6f32b7f780434f11a855fa169921aea0
- **46.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:924; reason="alternative_visual_anchor_missing"; refs: 3f33fa6a6b5543578d2be8e250e0e758
- **46.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:924; reason="alternative_visual_anchor_missing"; refs: 06722be0593d48f7937794fe7aa86662
- **46.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:924; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 6 times through 47.2s; refs: b223635aa49e4065b4e64fd474d69fcc, 765d4ddce6e84effb539b2270f31cb7c, 90c5a9e346264bdca6670c367fab9f74, +3 trace refs
- **46.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:924; expected_effect="produce the documented effect of ArrowRight"; refs: dce27724da6649ce9e41805f110bb240
- **46.20s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:920; refs: 89626351606b454cab31c7c543d10f4f
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:924; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 51.0s; refs: 9a7cd48b86dc4f84a5c28a3d5c07cda1, f2b9727a3edd46c7a029322ed9247cbc, 5310d3499a9c4e39a94d9446fc346f9f, +18 trace refs
- **46.20s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:924; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: f071d9a8383845b5a0be39efc6349282
- **46.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; repeated 2 times through 48.4s; refs: 0e3512b1051046caba36fc2dac85ef61, 70962c15151947ef9455be11d441422c
- **46.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:924; refs: 921387611e1443999f334fd76f075b43
- **46.40s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:928; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 66ed50f3b3ae4e549b38376b47563a59
- **46.42s | G2** Entity state changed: threat moved; state="moved"; refs: c3a6dcdf7b5a42229b32c93aef3ab84e
- **46.42s | G2** Entity state changed: threat moved; state="moved"; refs: eedf1b70ad6547d4860b97568c922d65
- **46.42s | G2** Entity state changed: threat moved; state="moved"; refs: 3cc7c11557e347139c26004b21ade237
- **46.42s | G2** Entity state changed: resource moved; state="moved"; refs: 4ebc14581d434296b7364e8fa50200cc
- **46.42s | G2** Entity state changed: resource moved; state="moved"; refs: f94fb429438c4c15b3e20acedd9e70fc
- **46.42s | G2** Entity state changed: resource moved; state="moved"; refs: faef5c82b7224350bfd6fd7475974df9
- **46.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:932; expected_effect="produce the documented effect of ArrowLeft"; repeated 3 times through 48.2s; refs: d35b3d9b8bfb4e109da4c79784e54c41, d8475f887ecb422db22208531d12ae48, f6cfdbb442d4426b8cf0da353510de88
- **46.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:928; refs: ac3e52091c1f4455a38df000bef5ab7a
- **46.60s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:932; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: ed2d0eb7ce5449489db68def7afcfdd6
- **46.69s | G2** Entity state changed: threat moved; state="moved"; refs: 34277eb637954554a4a522d55f6842d6
- **46.69s | G2** Entity state changed: threat moved; state="moved"; refs: d6172edce7ef48a1a654aa643d22891b
- **46.69s | G2** Entity state changed: threat moved; state="moved"; refs: efdca2bf1b6a44799896bafd317da403
- **46.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:932; refs: 61b6accee6714e459f348af4c72e30c1
- **46.95s | G2** Entity state changed: resource moved; state="moved"; refs: e0e720069cf540d78a9fb6fbab37c2fa
- **46.95s | G2** Entity state changed: resource moved; state="moved"; refs: 43a1a00816bb43a3a4ea902a7aa09879
- **46.95s | G2** Entity state changed: resource moved; state="moved"; refs: 59bfde9faa304ca29f8160e80be7749c
- **46.95s | G2** Entity state changed: threat moved; state="moved"; refs: 37693a8c184640758c55872a0e8672dc
- **46.95s | G2** Entity state changed: threat moved; state="moved"; refs: 5090e50c6d884a6094cd81c48e5d8aa7
- **46.95s | G2** Entity state changed: threat moved; state="moved"; refs: 9894a8c3bc3a4accbcf8a99362f15c15
- **47.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:936; refs: f210bf94328f4af58fa31e2208ee7f49
- **47.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:940; refs: 7c4ef1184c554d1eb426cf4f5f971aa1
- **47.00s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:940; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 0cafdda41b12436fb1fe888dd0f96eb1
- **47.20s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:944; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 7b2593e8787e4798b144e559dda05f30
- **47.40s | G3** CPU selected press_keys; obs=gga-1:blarglike:948; behavior="follow target:pink flower:begin run:entity:ef73ca9b96:pink flower:10"; action={"_behavior_expected_effect": "complete The current screen is the title prompt; press any key to begin before traversing; target_id="entity:ef73ca9b96:pink_flower:10"; visual=unclear; refs: ac00f6a2db9e451c8d09b08fae481219
- **47.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:944; refs: 6a4fff551e7048e99580df3295ab05e8
- **47.40s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:948; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 2a69ace616cc44cf8789ab4aaf620ca6
- **47.51s | G2** Entity state changed: resource appeared; state="appeared"; refs: fe129309f3634294bbd7aedf14b94424
- **47.51s | G2** Entity state changed: resource moved; state="moved"; refs: 04d2b88a09b0487fa8029e77479dc348
- **47.51s | G2** Entity state changed: resource moved; state="moved"; refs: 33bf4e9d557149639ffe8c5fe762b471
- **47.51s | G2** Entity state changed: resource missing; state="missing"; refs: 14c2c50bd4d44fa59920daaaf0ae70cf
- **47.51s | G2** Entity state changed: threat moved; state="moved"; refs: d31ef6e570644ea1821e8cbcd1d780c4
- **47.60s | G3** CPU selected press_keys; obs=gga-1:blarglike:952; behavior="avoid threat:pink enemy:begin run:entity:fb6a92da6d:pink enemy:7"; action={"_behavior_expected_effect": "complete The current screen is the title prompt; press any key to begin before traversing; target_id="entity:fb6a92da6d:pink_enemy:7"; visual=unclear; repeated 3 times through 48.0s; refs: c1605f9faff8412a9d428073894ed53b, b8bf7a39902449fab0ee9a59d2d1f297, 5da6637b8fe34c369cf25bd1465be56c
- **47.60s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:952; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 1cc5d29b988743318cf9b5428538f60b
- **47.78s | G2** Entity state changed: resource moved; state="moved"; refs: 87aa3186f0054e6287305c6c022a1620
- **47.78s | G2** Entity state changed: resource missing; state="missing"; refs: ac38fc484afc448d836e812471f2ec03
- **48.06s | G2** Entity state changed: threat moved; state="moved"; refs: 6d7091cb40b24e40afb8f3d8989d1af2
- **48.06s | G2** Entity state changed: threat moved; state="moved"; refs: 727cffc5335c4a8995ed081bca05eab9
- **48.06s | G2** Entity state changed: threat missing; state="missing"; refs: 278b1ffc345c418e999ce97f8bca5305
- **48.06s | G2** Entity state changed: resource moved; state="moved"; refs: 9fd1884c336a4e88a3e5d51d7d46a957
- **48.06s | G2** Entity state changed: resource moved; state="moved"; refs: a2a610b3e0204bfd8da8e63077341582
- **48.06s | G2** Entity state changed: resource appeared; state="appeared"; refs: 51b04a3b3bfd4281b7bbaabc377ddc2e
- **48.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:964; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 04b095778096444cb0f50cbbde80714c
- **48.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:964; expected_effect="follow target:pink flower:begin run:entity:ef73ca9b96:pink flower:10"; refs: 82ed0fe5c46b42fb8d09a635869d0364
- **48.20s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:964; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 13be0812c89a433d8571f5521c04598d
- **48.33s | G2** Entity state changed: threat moved; state="moved"; refs: 801d24d7a4bf415fbca03877a3caea0a
- **48.33s | G2** Entity state changed: threat moved; state="moved"; refs: c39ed14843814de1ba07528555599578
- **48.33s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 2d94cca693be46cdac6b7e04d2b87936
- **48.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:968; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: fc1a92a50bf8478ab7a6c742dad397f0
- **48.40s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:964; refs: b2ef1113c66749749eedc3586c59787f
- **48.59s | G2** Entity state changed: resource moved; state="moved"; refs: 06dd0ec3a4254d5e92854d0529ef279f
- **48.59s | G2** Entity state changed: resource moved; state="moved"; refs: e170c9f316dc4b73bceb03b2cf5e1041
- **48.59s | G2** Entity state changed: resource moved; state="moved"; refs: 316d8729d9d64a3187abb70baafb951f
- **48.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:972; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 13 times through 51.0s; refs: 58c561876eb741739d893537f034ef40, 105cad2a21104e5db98c3271e8c9c758, 4e24a9d6f1d940d7a5fdd5211b1c2503, +10 trace refs
- **48.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:972; expected_effect="produce the documented effect of ArrowLeft"; repeated 7 times through 51.0s; refs: c34f7991de944609a463489ee1523e91, 27892327a276416a846ce3aceb0e9a9e, a48c54bfee40416f910fd87ed3ae57a3, +4 trace refs
- **48.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:968; refs: 5ab079a01e7a4e09a20b4d741dac5328
- **48.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:972; refs: 86a24faa9cc647449300270147eae5d6
- **48.87s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 6cdd0bb4a5ca4e24b09d8ad0966d01b6
- **48.87s | G2** Entity state changed: player missing; state="missing"; refs: b64b4abf388b4993aff8af1387aa7d7d
- **48.87s | G2** Entity state changed: threat moved; state="moved"; refs: 1af09c2e95904d2cafec49f219860bc3
- **48.87s | G2** Entity state changed: resource moved; state="moved"; refs: ef35505231c742d3aaed178da20f9b40
- **49.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:976; refs: 3050acbb338a47bdb15ef627da5cf77c
- **49.00s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:980; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: bc242ddc11674924ad39496125123adc
- **49.15s | G2** Entity state changed: threat moved; state="moved"; refs: e8333658b06c4bcd8ba4cf44838a5fa0
- **49.15s | G2** Entity state changed: threat moved; state="moved"; refs: 76aaa8afb72541d387de39a21c9ae191
- **49.15s | G2** Entity state changed: threat moved; state="moved"; refs: fee285d6240141dab78709eec55b69af
- **49.15s | G2** Entity state changed: resource moved; state="moved"; refs: 47e94328f9bd43dbbea9d0e0b3685ebf
- **49.15s | G2** Entity state changed: resource moved; state="moved"; refs: ce2acd5feb3646278cf44fed49d4eb17
- **49.15s | G2** Entity state changed: resource moved; state="moved"; refs: 2e0400ac3fc244bc851085b7df82ed35
- **49.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:980; refs: 9eb59acb076e4da989ae682835e13128
- **49.20s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:984; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: cd1e2f02342c401ead3fd3d1ab9326d4
- **49.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:984; refs: 0aa99a462ae84795a447293e912dca95
- **49.40s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:988; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 2e0cad826c1d4b3ca8c42f8e2102bb7f
- **49.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:988; refs: 957f8355947a4ab6b5c940d7a7012eb1
- **49.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:992; refs: aefc711cf3cb45cca090ab300a7ceb15
- **49.60s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:992; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 16e40726ebc748bb99a97fa077856f7c
- **49.80s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:996; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: d0d7cac0d92e48089697da746173c409
- **50.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:996; refs: 48dfa3ff1b264eb8b8a17efb0f7612d4
- **50.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1000; refs: 521da13be1674e359f54d71eece8f333
- **50.00s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1000; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 12feee0b0a094bf2851afaa7666683f9
- **50.20s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1004; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 68fa4e3201fc445f8da0fa578f737d7d
- **50.22s | G2** Entity state changed: threat moved; state="moved"; refs: fddbd25bd574471290bdb24fa1390f56
- **50.22s | G2** Entity state changed: threat moved; state="moved"; refs: 2c0ce4841df84396b99a0a5ecffc44bf
- **50.22s | G2** Entity state changed: threat moved; state="moved"; refs: b397a10d1954437585b71022296c291d
- **50.23s | G2** Entity state changed: resource moved; state="moved"; refs: 1ee3593235294f8db5c2f19932c53edc
- **50.23s | G2** Entity state changed: resource moved; state="moved"; refs: da8e1ea7800c42b28cd444284425d775
- **50.23s | G2** Entity state changed: resource moved; state="moved"; refs: 52fbf61c7b5a4a28bd812b07a6a1caa5
- **50.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1004; refs: eb72627e5c14409182b3ec28874eb8b8
- **50.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1008; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: a4a7527b30044e258350966f44ff13fb
- **50.50s | G2** Entity state changed: threat moved; state="moved"; refs: a13a6debd5bc4060b9504d9ae9d2ac42
- **50.50s | G2** Entity state changed: threat moved; state="moved"; refs: 875a4127fdfb4913bf19d5bb0d031a50
- **50.50s | G2** Entity state changed: threat moved; state="moved"; refs: da03c64d2f6a4848b7a0e723476fde54
- **50.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1008; refs: 3007717c89d14d308ece1b4a25b27f47
- **50.76s | G2** Entity state changed: resource moved; state="moved"; refs: 493a6669229c4cd691517db37e08827f
- **50.76s | G2** Entity state changed: resource moved; state="moved"; refs: 854b53c7d24b4da09adfe37e6b6e2c4f
- **50.76s | G2** Entity state changed: resource moved; state="moved"; refs: 5eec2ef82b5a43248587766c165e9199
- **50.76s | G2** Entity state changed: threat moved; state="moved"; refs: 280a7599fb2e44b49bc33b932baf9a32
- **50.76s | G2** Entity state changed: threat moved; state="moved"; refs: 019b72e1380b4ab3af92375265525d58
- **50.76s | G2** Entity state changed: threat moved; state="moved"; refs: dc4ac50e12bb4b278ac05ed6ce60433c
- **50.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1012; refs: 8399b272a80946769468639feff6149d
- **50.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1016; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 805f7b2cb6d14a57ab1f54c17904d2e0
- **51.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1020; repeated 2 times through 52.8s; refs: a8f333d02cc94c179a6f2286f1ae3b08, 4e63d890006644589d9ffeff3b7b626d
- **51.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1016; refs: ae62641542d3496c913f7a6dead12913
- **51.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1020; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: abd37fe840c343c48f8131e71c9543e6
- **51.03s | G2** Entity state changed: resource moved; state="moved"; refs: f7d7f0c22e9a4785baa494e41d34bb96
- **51.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1024; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 52.6s; refs: 127522e826d64392ac91ca8ead98f987, bb1f2d2404454569874790a8220cd96c, f676df2e437640d5a0d28b418c5b56e8, +5 trace refs
- **51.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1024; expected_effect="produce the documented effect of ArrowLeft"; refs: d43d597fa5984b86a176d449fa9f0eeb
- **51.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1024; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 55.0s; refs: f6cb007db8aa4c3198aceef9017adaef, c950e7d2529447d398cfc5572e8a23b4, 3bac7c00c74d4c2aac314d9fd26f2047, +17 trace refs
- **51.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1020; refs: 87c455653be149c39a3b51886b1dfaea
- **51.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1024; refs: 469ce4df685d40ae8900f06f13b33312
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f9f31d17021b4019a39dde402c402e91
- **51.29s | G2** Entity state changed: threat moved; state="moved"; refs: 479d0660da75453a9a85b255077ecfeb
- **51.29s | G2** Entity state changed: threat moved; state="moved"; refs: 2fb7bba7ad8047b991ab02da913efddf
- **51.29s | G2** Entity state changed: threat moved; state="moved"; refs: c9f63b65bf584796ab90f9d26e760848
- **51.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: a50999c6c5b6421aaf3ce8f0de942598
- **51.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1028; refs: dd0f0e0f5dc249f690de98f617c88e44
- **51.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1032; expected_effect="produce the documented effect of ArrowRight"; repeated 3 times through 52.4s; refs: 667f8a6a5cbf46548daa3384f77e2f15, 8064787d9bc6461bb0905d5aadd86950, 3484f7273bf24befbae705b57b3972bb
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 411e0dee4a1646ad85729b599472be01
- **51.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1032; refs: 254d0fd51ecd499db556420407260632
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e9f163d70f7440f986879ae82f1e1817
- **52.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1036; refs: db5205514cd0412f82a9fbc3203b6262
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 36c582303d6b40c28d0d356057fb3cc0
- **52.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1040; refs: 64ffdb4d4c224814ba2034705d71b1ec
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: f4137696ece84df1a2ca4a3bec68191b
- **52.40s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1044; refs: 3d302249405d439da125b7e40ef647d1
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 2433cc126b7e47c397bbdb612bb8a19e
- **52.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1048; refs: e0ff094c9b3d43419f3c0a40b546d43b
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: b3f5bf7a54d743eaaee431335ab9f4db
- **52.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1056; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 53.4s; refs: 08a61323f6674e19abff70bbe5c4b273, dff604dc159841a697f0608a1d59f7f8, 9786a54f4bde4a5a8320de49a27df39c, +1 trace refs
- **52.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1056; expected_effect="produce the documented effect of ArrowRight"; refs: ba8be6a641bd4e62b56120df338ecd0d
- **52.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1052; refs: 016cb332f7aa4fcfacafbd61b4a1b6ee
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 5a2bcb7ea5d7412a8e393969444fb212
- **53.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1056; refs: 96f164ac13864737adb9f8f4b29dc64f
- **53.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1060; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 28168fc4268742408d0da6a6526ddfbf
- **53.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1064; expected_effect="produce the documented effect of ArrowRight"; repeated 6 times through 55.2s; refs: 884c14330dfb42d3a4cc18a2d5fbc874, fce3f2efe3e642b88584b1dc4cd6738e, eed88ac592c7472fbd91746c5910038d, +3 trace refs
- **53.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1060; refs: 00083144848243619e2057ae3f1dd31e
- **53.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1064; refs: ac90f27f53c44587a326c9fbf6b773eb
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 023f6099f9574bb294fce6d64b0dd6ed
- **53.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1072; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 54.6s; refs: d57d6ad0c3684b9ca7763c2473232ec8, 05384ece414d4dd2824497e0b5e9d05a, b6fb2a442e9e467593fb6ae0f4878002, +3 trace refs
- **53.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1068; refs: 77b69e5ba5f244d890c0749f19b32c33
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 29680b4b0ab649efa0c0fa8d732a60dc
- **53.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1072; refs: b4b7aca3ec924d7ea16e55d48f8cefa9
- **54.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1076; refs: 19956560415c40beb27dcfd3497c197b
- **54.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1080; refs: 0286ee1e648748448c5b67c2dccbc40d
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: f575715340324e0bb1ca57bff8b0d824
- **54.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1084; refs: 03c454a8fb9840deb917b5bcb9bf6b9b
- **54.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1088; refs: a507451fe39a4c65ab18b4fc6de09a2a
- **54.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1096; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 55.0s; refs: 63233e69ad74429b91ca0fee3d78b201, 20269d1a6ba84c2bac75481960bd2892
- **54.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1092; refs: f111ae54d43046c5a890e85263f56bc3
- **55.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1096; refs: 5a9ddcc255c9450baf57648e72ca0204
- **55.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1100; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: c1dff9820c6b46a48bacbb0b656648c2
- **55.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1104; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 24 times through 59.8s; refs: ad90369d94c94241b19fcdafe416afb2, efb119ce1f1a453386c954fdfe7f6c1a, d1fee31ff26642af9aecd8a8e34cbd30, +21 trace refs
- **55.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:1104; state="success"; refs: 7c4b75a04473429c8dbd5cd44a35b395
- **55.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1104; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 613a474c7b114395833f73c28fd1dc9d
- **55.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1100; refs: 5c0e0a9e57f245089968faa01db904d0
- **55.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 90fc1b179ab54e089b732095cfceb3c4
- **55.40s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1108; reason="lifecycle_state_not_applicable:success"; refs: d7384ccc9a034f5c9ab7386052f377ad
- **55.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1108; reason="lifecycle_state_not_applicable:success"; refs: 83f21edd563b4ea58118bea457da1599
- **55.40s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1108; reason="lifecycle_state_not_applicable:success"; refs: 2ae48e29782940e988762b10cad376e6
- **55.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1108; reason="lifecycle_state_not_applicable:success"; refs: a808758ff9834ac8accb98fffd6e12cc
- **55.40s | G2** Lifecycle success; obs=gga-1:blarglike:1108; state="success"; refs: 2a3c2b29f27c40208fe24fd3c4e05d4e
- **55.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1108; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 56.2s; refs: 70abe6ce4ebe4c24ae0138c027a972a9, 2b752a99f1b04cabaf5fd2eedea262b5, 2f64925b51a2406882c65a12f454d3ba, +2 trace refs
- **55.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1104; refs: ce23db3f4bae4177ac3500c21e89b6e9
- **55.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1108; refs: 6e07e393d09442ed84ec9a3800f32510
- **55.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1108; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bc4b813dca2347c095c079347ba42784
- **55.60s | G2** Lifecycle success; obs=gga-1:blarglike:1112; state="success"; refs: b18d76c2b0364dd29387e686e6c376cb
- **55.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1112; refs: 52f9f8990b7e493f8a93ae1bb2741b82
- **55.80s | G2** Lifecycle success; obs=gga-1:blarglike:1116; state="success"; refs: 5013817fadd74579b4c240d4a3c14ba6
- **55.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1116; refs: f8ca6250c85d48ea8e71e8c1ea3a85a8
- **55.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1116; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c8983b7bb4874335876aeaffedb11870
- **55.80s | G2** Entity state changed: player missing; state="missing"; refs: 449392537ecd47ef996b8cc58c2fa4e0
- **56.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1120; expected_effect="produce the documented effect of ArrowRight"; refs: 7746ad3c9d754ccebf60507fd19f3396
- **56.00s | G2** Lifecycle success; obs=gga-1:blarglike:1120; state="success"; refs: 177f3efc34a74d4dab9b3cd55966f619
- **56.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1120; refs: 75aa795d9ca04067b1982e01760459fb
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8d4e1405996c44998220af05d9dc2f63
- **56.20s | G2** Lifecycle success; obs=gga-1:blarglike:1124; state="success"; refs: e3411c6f9dc445a49e7908d866f49eeb
- **56.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1124; refs: cfccedd643f846a48e49c246934e8ccc
- **56.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1124; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 112388ad29194fc1996ddfe2e0f2d7fe
- **56.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1128; state="uncertain"; refs: e6ad8ed1f5c541afb0f02e7fb2fee505
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1128; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 59.8s; refs: 1861b54e521645e9bb40b1218ccec0ed, 271c93ae0b7c4df292a724e010e9bfb8, eea96b015e57478a976689cf8f940033, +15 trace refs
- **56.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1128; refs: 4efa381212a44971b15ae4516bf13df4
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2aebebc3718b4e7f8399b9cdd8208799
- **56.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: e7242c3880334951881f47f4c81cfeea
- **56.60s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1132; reason="lifecycle_state_not_applicable:uncertain"; refs: 26a6c3f8a4d44bb194fe13cf6e3893e4
- **56.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1132; reason="lifecycle_state_not_applicable:uncertain"; refs: 2f2659ac25524479949db5acd60d1e3d
- **56.60s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1132; reason="lifecycle_state_not_applicable:uncertain"; refs: 62691ad7086841579ca4f63e350a4a82
- **56.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1132; reason="lifecycle_state_not_applicable:uncertain"; refs: e31b9f88f8b34a8a8112ce55ef87b929
- **56.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1132; state="uncertain"; refs: 1929ba470600489397a84763079d7ad6
- **56.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1132; refs: 84b3c42b97b3484fa6b9d882cd4ff25a
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+54 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6d5122413a8b4952bd8fa557d5c2899a
- **56.70s | G2** Entity state changed: player reacquired; state="reacquired"; refs: c0eabd35e2a345c9acee3df81ade67ee
- **56.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1136; expected_effect="produce the documented effect of ArrowRight"; repeated 8 times through 59.6s; refs: 1a7f6d6358fd4b249de92acc4631c4fe, cfc50d1ce16449e195587dd26d355538, 05f858a4033648d3afdfeb52df51e37d, +5 trace refs
- **56.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1136; state="uncertain"; refs: af4704a1d222480dbee8900127cc821c
- **56.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1136; refs: f282fe3ac4074ad49fd8690883543619
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=55 (+3 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=55; refs: 5c70d7481d584090a809f6b5c86221ee
- **56.96s | G2** Entity state changed: player moved; state="moved"; refs: d34c7327ff3a40d194e75933c09c9e52
- **57.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1140; state="uncertain"; refs: 0df604f8f87b4f2d819364a1d9c9fd07
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: dcb6dbbbcb614c98ab95a872e112c5c7
- **57.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1140; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: f297d8c4677447f8b616090ed642104c
- **57.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1144; state="uncertain"; refs: 598dbd97fc5646d6a3444d27d5169c74
- **57.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1144; refs: ad2505107425499fb014b3078968a23d
- **57.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1144; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 749ee37840f54df88c59afd853eed128
- **57.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1148; state="uncertain"; repeated 11 times through 59.4s; refs: d7ad66ecb3f84c298bdadd30062afbff, c8f066cbf9d4488c849975d0274db277, 1081f19052a3491683377d71c77217f2, +8 trace refs
- **57.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1148; refs: 8de1f4beac3d462f997e564fc1ca9ea9
- **57.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 81259b522c234b5f8c83597f3edbd582
- **57.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1152; refs: f04811578ce0430cb3afe12a58647f2d
- **57.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1152; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 012c7d66eb6b4befbfc5954c8a7d0add
- **57.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1156; refs: a18be7f9f9024faa87670684e0ebb216
- **57.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8eaf48a287224016ab1328b982116236
- **58.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1160; refs: 69116a5192554d77bab42511032823c6
- **58.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1160; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: d1718d9910544b459c0e86138a1db5b5
- **58.06s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 58.331552447983995s; refs: 8155b0b747ee4f0fa5306fc78d22d32b, f1dd52e4a5504cf6b8e589544c2ebebd
- **58.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1164; refs: ed5c6ba4eb794b12ae9ffbde1a5b6723
- **58.20s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1164; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: e8cfb79f4ce14011aa8f99e4f5c93461
- **58.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1168; refs: b00f39518af648d984d2c157aed22b90
- **58.40s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1168; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 34833ac1b40f4040964f7d67095a38e4
- **58.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1172; refs: f6cacd7d9b9e4d71aa984fa82efd3093
- **58.60s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1172; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 7a9c71611e744dadbffb8437eef2dfe7
- **58.61s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 58.86809690494556s; refs: 3fb60de27f1c4f2abdfd1bde9000993f, cee7d808304540e194d1f034b010c752
- **58.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1176; refs: 3a06c2d01b804429816db70c24c18925
- **58.80s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1176; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: e2779c344d1a4c55aafe0bc29469126d
- **59.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1180; refs: f67c70657aa74958b9014b08821baf86
- **59.00s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1180; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: a59b4cabd1b94112a25c232aec6535f5
- **59.13s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 59.40274149691686s; refs: 99c3cbfda6d44288b07551d455ed37c9, cef8b7dd9efb4a78bc6e65bf6ce185c7
- **59.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1184; refs: 95423a8378af4aef8d99f1d4eb3c53f4
- **59.20s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1184; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 4a333c86da934229b6b71c7569d947a6
- **59.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1188; refs: 0a83e7dd3ebc47fc9448550a8de0854b
- **59.40s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1188; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: c325505e2d3b4e02a404fcabed5b34a3
- **59.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1192; state="active"; refs: 4d35574c81224062a1e049c7c0ca0a76
- **59.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1192; refs: 34790944086c43a3a8fddabb677fe5b1
- **59.60s | G2** Spatial snapshot changed: player=entity:98a309c64c:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1192; player_track_id="entity:98a309c64c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: a43b54cbfc744305963c80be64490e7c
- **59.67s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 59.93981017800979s; refs: c3144b3742564acb94cab992a6c736c3, 3ea4d7d648c3494b87f9a4fb87307814
- **59.80s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1196; reason="alternative_visual_anchor_missing"; refs: 38217bc632c34069a89b82cda1d5d858
- **59.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1196; reason="alternative_visual_anchor_missing"; refs: 14ec330acc74460fbc0d83e492a31fc3
- **59.80s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1196; reason="alternative_visual_anchor_missing"; refs: 4c28f8bad18f434fa2eab1a42eb1f60f
- **59.80s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1196; reason="alternative_visual_anchor_missing"; refs: 4a2645b7ad724edb8b56aa414d4d2c2f
- **59.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1196; refs: b291f18cae7c4645b15054c822a8c011
- **60.21s | G2** Entity state changed: threat appeared; state="appeared"; refs: 5bc9a949dbb143c9b5ac3a0b274edaad
- **60.21s | G2** Entity state changed: threat appeared; state="appeared"; refs: 04a92b443cb446ddbfbaa5597f575e23
- **60.21s | G2** Entity state changed: threat appeared; state="appeared"; refs: e0a45e3ef61f4217b17067b1241ec38c
- **60.21s | G2** Entity state changed: threat missing; state="missing"; refs: e1ce98b1d76e49a69ae7363b28a65388
- **60.21s | G2** Entity state changed: threat missing; state="missing"; refs: db389264763e4047909fb8929f9978f2
- **60.21s | G2** Entity state changed: threat missing; state="missing"; refs: 0d2f76de54b34939b32a7d691982c230
- **60.50s | G2** Entity state changed: player moved; state="moved"; refs: bd4608207f8440f481cdc90bfab55159
- **60.50s | G2** Entity state changed: resource appeared; state="appeared"; refs: bc1e348385e34a7fbf10c3567210c0a6
- **60.50s | G2** Entity state changed: resource appeared; state="appeared"; refs: c4c7d7f8d2d148fb8edcabd08389063a
- **60.50s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4e84cf528e4a4f2e89f998db7231049c
- **60.50s | G2** Entity state changed: resource missing; state="missing"; refs: c7cfb6ca604e4cf1bec070b0069d8eab
- **60.50s | G2** Entity state changed: resource missing; state="missing"; refs: 3f3f256fa90b471e81dd876235800ce9
- **60.50s | G2** Entity state changed: resource missing; state="missing"; refs: 803e5b37e00440168d96ea6f4b96f144
- **60.50s | G2** Entity state changed: threat moved; state="moved"; refs: 3c4c03e3c08b4516ac7db72a8f5f26be
- **60.50s | G2** Entity state changed: threat moved; state="moved"; refs: 90b7038b1d474cb1822987aa85fecc7c
- **60.50s | G2** Entity state changed: threat moved; state="moved"; refs: 4c9abdcea4b8408384761222080a12b0
- **60.76s | G2** Entity state changed: threat moved; state="moved"; refs: ab67f41f2b644a4da19dbe49251fc816
- **60.76s | G2** Entity state changed: threat moved; state="moved"; refs: d89327f6e162486196248cd3e27eead8
- **60.76s | G2** Entity state changed: threat moved; state="moved"; refs: 00e1c639cbd64f0fb02c9aab91db1cb7
- **61.00s | G2** Entity state changed: resource moved; state="moved"; refs: cfed250d45c843d6b791507797116d34
- **61.00s | G2** Entity state changed: resource moved; state="moved"; refs: cb724e38b4714d11816b87ac0e69fd46
- **61.00s | G2** Entity state changed: resource moved; state="moved"; refs: 7866442927494f9c96d40568df5b47b0
- **61.01s | G2** Entity state changed: threat moved; state="moved"; refs: 5530b5b1e3ca4390b190cc549db5ab2d
- **61.01s | G2** Entity state changed: threat moved; state="moved"; refs: e63dcb7365c94168872f3565fdcbbced
- **61.01s | G2** Entity state changed: threat moved; state="moved"; refs: 1a39e8e1fff54f03acddbca6999d3d04
- **61.29s | G2** Entity state changed: resource moved; state="moved"; refs: 225cae4e8e334915ad037c7132146c61
- **61.29s | G2** Entity state changed: resource moved; state="moved"; refs: 2e4435e574bf4699b355a1297c81bafd
- **61.29s | G2** Entity state changed: resource moved; state="moved"; refs: 0aac59588a7a43ef8f1ef34e2d3cdb37
- **61.84s | G2** Entity state changed: threat moved; state="moved"; refs: c8133479387547e7b7ff60f321b81509
- **61.84s | G2** Entity state changed: threat moved; state="moved"; refs: de2d6e84a7b24e93a0da3cf51b55d565
- **61.84s | G2** Entity state changed: threat moved; state="moved"; refs: 2d0d6c21c4864e87bb3659726f58a606
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 53bf1092334041018f19718b775d9896
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 53a496de270a41f5ada16f64597c880b
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: cedec84b14c549a9bd80ba9898a5567b
- **62.39s | G2** Entity state changed: resource moved; state="moved"; refs: 4f7bb60d30ca42e28de797abb3594926
- **62.39s | G2** Entity state changed: resource moved; state="moved"; refs: 48eba191f3974ea5bae8ef18f3b14c4f
- **62.39s | G2** Entity state changed: resource moved; state="moved"; refs: 74bf34b6a09244469e5a375df6ec35e7
- **62.66s | G2** Entity state changed: player moved; state="moved"; refs: bd2d49e342f0400a991d689797aac34c
- **62.66s | G2** Entity state changed: resource moved; state="moved"; refs: 4b58f09097684f7b8e68cd5a2558c7bc
- **62.66s | G2** Entity state changed: resource moved; state="moved"; refs: b2de97d51c8f464798b7db5ebcf3b585
- **62.66s | G2** Entity state changed: resource moved; state="moved"; refs: 086f31573dcb45b2a8beb87e19c9c358
- **62.94s | G2** Entity state changed: threat moved; state="moved"; refs: ed55564d4bc246b899289b1bcfd70eca
- **62.94s | G2** Entity state changed: threat moved; state="moved"; refs: 67855067a889461bbb283ac4cc9268d6
- **62.94s | G2** Entity state changed: resource moved; state="moved"; refs: 829735973f524d3a953cec51a06fcb69
- **62.94s | G2** Entity state changed: resource moved; state="moved"; refs: 7e204d7381c1457c810778c9b750a7b8
- **62.94s | G2** Entity state changed: resource moved; state="moved"; refs: 5ff15f1912404bdfb92960e8d5f39862
- **63.20s | G2** Entity state changed: threat moved; state="moved"; refs: 7fd8a96ae2e74675b418e8d05cf1b20f
- **63.20s | G2** Entity state changed: threat moved; state="moved"; refs: 3bfb9ad3c3834a1197555c5f39b43046
- **63.20s | G2** Entity state changed: resource moved; state="moved"; refs: 2e7c39a9024344c89f174e0cf9a74668
- **63.20s | G2** Entity state changed: resource moved; state="moved"; refs: ca808fb7be5b418ab4f0bd085422b639
- **63.20s | G2** Entity state changed: resource moved; state="moved"; refs: 28702dfa4e37429db93c793e224aa136
- **64.54s | G2** Entity state changed: resource moved; state="moved"; refs: 58eaaa08304e4edab44420dbb909d393
- **64.54s | G2** Entity state changed: resource moved; state="moved"; refs: a331d602d2974377a86d3bcea03bee86
- **64.54s | G2** Entity state changed: resource moved; state="moved"; refs: c1b4a99bd36044e8857ddd7e4be215e4
- **64.54s | G2** Entity state changed: threat moved; state="moved"; refs: e17fef2fc3054654a70766393c62d6b4
- **64.54s | G2** Entity state changed: threat moved; state="moved"; refs: 379aa8cb93c54fb29395f566e14ace05
- **64.54s | G2** Entity state changed: threat moved; state="moved"; refs: bf52a05d56ab4748adce62376c6d9367
- **64.80s | G2** Entity state changed: resource moved; state="moved"; refs: 336bc09440d7459ab3fba9d4c31d68cd
- **64.81s | G2** Entity state changed: resource moved; state="moved"; refs: b8f17b3b88e2485dac455fa5d64cf0e9
- **64.81s | G2** Entity state changed: resource moved; state="moved"; refs: 4282bddd3d58413f9be71ea4559b0e89
- **64.81s | G2** Entity state changed: threat moved; state="moved"; refs: 942f1b45ef4f4fa58240fccd1f24edae
- **64.81s | G2** Entity state changed: threat moved; state="moved"; refs: 378039568eba4e629278f33b96012a88
- **64.81s | G2** Entity state changed: threat moved; state="moved"; refs: 4e9e6d1d5ba94fdba9622d41436fc094
- **65.08s | G2** Entity state changed: resource moved; state="moved"; refs: 9703f206f5ae4e64acdc09cede9a6f46
- **65.08s | G2** Entity state changed: resource moved; state="moved"; refs: 4ac5be95bc9d4fb19f755d7e1348259a
- **65.08s | G2** Entity state changed: resource moved; state="moved"; refs: bb64c8c1d8104f0587e9615a39dfdf85
- **65.34s | G2** Entity state changed: threat moved; state="moved"; refs: 43e13a3dfa88440ba9576563bc3ee033
- **65.34s | G2** Entity state changed: threat moved; state="moved"; refs: de15f69e8d924f41ba6e0b06d4f878aa
- **65.34s | G2** Entity state changed: threat moved; state="moved"; refs: 16af35e516ef452986c1fa7c9e0bc16b
- **65.61s | G2** Entity state changed: resource moved; state="moved"; refs: d271017dbaba49b59f7d7c12fdbe283e
- **65.61s | G2** Entity state changed: resource moved; state="moved"; refs: ad56df7651ac423395c299b4be9c9090
- **65.61s | G2** Entity state changed: resource moved; state="moved"; refs: 823cae06816742209a7e0040140beed5
- **65.87s | G2** Entity state changed: threat moved; state="moved"; refs: 2a13659e50924978a57668514743ad13
- **65.87s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 66.16238390398212s; refs: 8fca9f91af6d482eab309c54097c1e87, 77af2a44793840dbbfa9d66d6a321138
- **65.87s | G2** Entity state changed: resource appeared; state="appeared"; refs: cc6c6c03d57943bb9c97ce71023615fc
- **65.87s | G2** Entity state changed: resource appeared; state="appeared"; refs: b1bdd0a4a6fa4a3ba54a8d80b24e3f09
- **65.87s | G2** Entity state changed: resource missing; state="missing"; refs: 7837c35d7da3455bb254c02729e60629
- **65.87s | G2** Entity state changed: resource missing; state="missing"; refs: 9921ff57e6ba4e02b79bbd938a6d75ef
- **66.16s | G2** Entity state changed: resource moved; state="moved"; refs: 13109527e90142f78ca18be1b2447f8b
- **66.16s | G2** Entity state changed: resource moved; state="moved"; refs: 3e5064b39d804986bfce56c48318b8f0
- **66.43s | G2** Entity state changed: threat moved; state="moved"; refs: 1c275911236644ed914bcbb08dfb19b5
- **66.43s | G2** Entity state changed: threat moved; state="moved"; refs: 6d129bcd992749bda859baed4d9eaef8
- **66.44s | G2** Entity state changed: resource moved; state="moved"; refs: 629dc26de8ce47ba88eb1ee296749b05
- **66.44s | G2** Entity state changed: resource moved; state="moved"; refs: c4af68918d34483cae5c4e9872ef2497
- **66.44s | G2** Entity state changed: resource moved; state="moved"; refs: d2a4e784de434d1c86d8b4aacd7edd30
- **66.70s | G2** Entity state changed: threat moved; state="moved"; refs: 77aa6c70d1194a4b92a434677f19648f
- **66.70s | G2** Entity state changed: threat moved; state="moved"; refs: 0d37c5f8b2c542f28256aa3d9d47b447
- **66.96s | G2** Entity state changed: resource moved; state="moved"; refs: d5fb7051bc7c4f1d9593dabd381bbd0f
- **66.96s | G2** Entity state changed: resource moved; state="moved"; refs: c89dd5956c4d46d8a0e3075194496948
- **66.96s | G2** Entity state changed: resource moved; state="moved"; refs: 7059f095ebe046508b591b09720264fe
- **66.97s | G2** Entity state changed: threat moved; state="moved"; refs: f1237ea7b1f44dae9e12d9adafa59788
- **66.97s | G2** Entity state changed: threat moved; state="moved"; refs: 1c0b0e3aee224297bdfba44e99a1763f
- **66.97s | G2** Entity state changed: threat moved; state="moved"; refs: f175501a0719495ba9a8b7a7c74dc685
- **67.27s | G2** Entity state changed: resource moved; state="moved"; refs: dc0cf33bd0904c05908a750386cd98e2
- **67.27s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0e743876135f4a0f95cfc49cf5af5669
- **67.27s | G2** Entity state changed: resource missing; state="missing"; refs: d058d982590849778dd7944d28a55cb6
- **67.28s | G2** Entity state changed: threat moved; state="moved"; refs: d7250426d48d47d4950b577e7f362594
- **67.28s | G2** Entity state changed: threat moved; state="moved"; refs: 2d16011c0bed4ff1b22f519161ed8d24
- **67.28s | G2** Entity state changed: threat moved; state="moved"; refs: 41dd294b56d04b89a4894adc1e7e86eb
- **67.53s | G2** Entity state changed: resource moved; state="moved"; refs: e7091ca548b44cde9856864966928d2c
- **67.53s | G2** Entity state changed: resource moved; state="moved"; refs: c1308728b01f4aa1bf0adbc8581cdfe8
- **67.53s | G2** Entity state changed: resource moved; state="moved"; refs: cd26e2974b494ef4844e9f601e17f5bb
- **67.53s | G2** Entity state changed: threat moved; state="moved"; refs: c7171b20595242179ff7d6065d7d37e8
- **67.53s | G2** Entity state changed: threat moved; state="moved"; refs: 873c119f7a954b9aaa87491d9b92837b
- **67.53s | G2** Entity state changed: threat moved; state="moved"; refs: 183b490ff989453889cbbda1011ebefe
- **68.36s | G2** Entity state changed: resource moved; state="moved"; refs: 8f403418ec2f42e097de1be2562d2fec
- **68.36s | G2** Entity state changed: resource moved; state="moved"; refs: 7ad30b97648844fd81220eedc4aeb50c
- **68.36s | G2** Entity state changed: resource moved; state="moved"; refs: 6ca069678c044b03aec4f67cf30227f1
- **68.37s | G2** Entity state changed: threat moved; state="moved"; refs: 0ea66af04e304416b10c9e96c6d19993
- **68.37s | G2** Entity state changed: threat moved; state="moved"; refs: 6fce5896c61842e5a0470e4bce46c217
- **68.37s | G2** Entity state changed: threat appeared; state="appeared"; refs: a116dee44de5463bbb209f600bb9fead
- **68.37s | G2** Entity state changed: threat missing; state="missing"; refs: c47ac3657a004ee9af268776932b447c
- **68.91s | G2** Entity state changed: threat moved; state="moved"; refs: 69a9da2acb2d4d629edadf32c969c012
- **68.91s | G2** Entity state changed: threat moved; state="moved"; refs: 50a960102b154e5a90763ed25e7e54d7
- **68.91s | G2** Entity state changed: threat moved; state="moved"; refs: 75f3a2354e864639985ccd63c607a490
- **68.91s | G2** Entity state changed: resource moved; state="moved"; refs: 2bfa1f75b77844d2aa356d2e5b7a325d
- **68.91s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e044dbfceae346c699fa7bb4db087ed6
- **68.91s | G2** Entity state changed: resource moved; state="moved"; refs: d2855e9cab72454a86a1aca618338a3e
- **68.91s | G2** Entity state changed: resource missing; state="missing"; refs: 70abc329e550417992383c67c2532bc1
- **69.19s | G2** Entity state changed: threat moved; state="moved"; refs: d8abfa5e7c934975ac8afd3dd78ca57b
- **69.19s | G2** Entity state changed: threat appeared; state="appeared"; refs: 48c3927187dd4d97aecfff9564f6272b
- **69.19s | G2** Entity state changed: threat missing; state="missing"; refs: 621f2c9b4d3645039150ca83c648b9ef
- **69.19s | G2** Entity state changed: threat missing; state="missing"; refs: 5fc5f4b3b5ee4f59a618f149f04567b9
- **69.46s | G2** Entity state changed: resource moved; state="moved"; refs: 2f9bf927e8454cd48d7b58d726e94591
- **69.46s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: af16fd14e65d43ab9f83b183217d5b5b
- **69.46s | G2** Entity state changed: resource missing; state="missing"; refs: c6a92c2ec088449f8ef7e2e1ddb77f5b
- **69.46s | G2** Entity state changed: resource missing; state="missing"; refs: 1218fc9ef63144f6be721aff239a3f19
- **69.46s | G2** Entity state changed: threat moved; state="moved"; refs: 8833f20612954464a9389670b42f6db7
- **69.46s | G2** Entity state changed: threat moved; state="moved"; refs: a5cb06328461471ba4436eb53f8126fb
- **69.46s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: b3b3176801b84d65aebbc5f16de59dc7
- **69.75s | G2** Entity state changed: resource moved; state="moved"; refs: 108e9fc84c194970b792ab0f32d1aabd
- **69.75s | G2** Entity state changed: resource moved; state="moved"; refs: 51bf13dffe5047d2a4b9018b696c81c2
- **69.75s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a515017462994982a0a41509c8424a61
- **69.75s | G2** Entity state changed: threat moved; state="moved"; refs: 5b8a7486fe174771a4f0853490b517f4
- **69.75s | G2** Entity state changed: threat moved; state="moved"; refs: 111607fdeae843359f2c7ff95b6372f7
- **69.75s | G2** Entity state changed: threat moved; state="moved"; refs: 040bc66282a74a728e8912d6cb77693b
- **70.02s | G2** Entity state changed: resource moved; state="moved"; refs: e96d67da41f14afaaa7139bcc9409a05
- **70.02s | G2** Entity state changed: resource moved; state="moved"; refs: 2dc2066526284633bd80d3b015763896
- **70.02s | G2** Entity state changed: resource moved; state="moved"; refs: 5ea20842446c41e09492713c8987f194
- **70.02s | G2** Entity state changed: threat moved; state="moved"; refs: 1a8f18f6c4634c4bae7f14205a440635
- **70.02s | G2** Entity state changed: threat moved; state="moved"; refs: 6e15d1e4a05e4e47a2d6d492ca875cc3
- **70.02s | G2** Entity state changed: threat moved; state="moved"; refs: dce3eebbff77403a8732de7fd8b1adef
- **70.57s | G2** Entity state changed: threat moved; state="moved"; refs: f1a0cea242374804b7e58e2ee2cc1ea8
- **70.57s | G2** Entity state changed: threat moved; state="moved"; refs: 73c4a32518ba4d17b52d2907bbf68f33
- **70.57s | G2** Entity state changed: threat moved; state="moved"; refs: 16fbcf27586547d0920c66f2069d1d26
- **70.57s | G2** Entity state changed: resource moved; state="moved"; refs: 22b7d2281eeb411587e6f217df497594
- **70.57s | G2** Entity state changed: resource moved; state="moved"; refs: 091e2bdf8afe4bf28c3bd22c757c01a5
- **70.57s | G2** Entity state changed: resource moved; state="moved"; refs: 1186bda51f52431284d8656c3c91331d
- **70.86s | G2** Entity state changed: threat appeared; state="appeared"; refs: fea38ae17db544f0b1f389fb72c56811
- **70.86s | G2** Entity state changed: threat moved; state="moved"; refs: 608563a65bf34e7aa76fae17152258d3
- **70.86s | G2** Entity state changed: threat moved; state="moved"; refs: bb2c90bab0fc47c0b6a46b09f94d7a70
- **70.86s | G2** Entity state changed: threat missing; state="missing"; refs: f56bb79042f44cb89967683b18edb673
- **71.14s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8c78f96a34f14d268ad1f7a3205a7795
- **71.14s | G2** Entity state changed: resource moved; state="moved"; refs: 78a380ab10de4c2299480e7a2295e9c4
- **71.14s | G2** Entity state changed: resource moved; state="moved"; refs: e1b3b78195bf4187b137de9509be5529
- **71.14s | G2** Entity state changed: resource missing; state="missing"; refs: 1f26d49099fb4c629bc46283cf9c46b8
- **75.36s | G2** Entity state changed: player appeared; state="appeared"; refs: 79ca2823da6e4dc885c133239d71f185
- **75.36s | G2** Entity state changed: player missing; state="missing"; refs: 3469bedf7f65452ab520fbfae1fb0ce5
- **75.57s | G2** Entity state changed: player missing; state="missing"; refs: 673f120645304e23bb65f801623b6bf4
- **76.77s | G2** Entity state changed: player appeared; state="appeared"; refs: 9e05d40b4dd744c287e5cbcbb9d4873d
- **77.03s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 0a5ddf689e1547b69fd93169ba9f44de
- **77.03s | G2** Entity state changed: player missing; state="missing"; refs: 6493f59d76814730b58ea2caf0abaabb
- **77.30s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 9d96c897830249f5a0c358eb462be791
- **77.30s | G2** Entity state changed: player missing; state="missing"; refs: f7ddffba26c545ca8ff358062701765c
- **77.57s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 422194c7bf7c48c690f944bd4c3a5206
- **77.57s | G2** Entity state changed: player missing; state="missing"; refs: d3d67aa54adf417198eda5455d4618aa
- **77.83s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 152bdec8eea2419a97978cdf145c9111
- **77.83s | G2** Entity state changed: player missing; state="missing"; refs: ff36d364a26b4995b2c39c225c7da5dd
- **78.10s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 33ba21f36fd04737b03bf79a10358891
- **78.10s | G2** Entity state changed: player missing; state="missing"; refs: d99df5251a2b468a89ce9a9f8c913aff
- **78.36s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 7c08c0d5fd9240c883e40f2437ff70d8
- **78.36s | G2** Entity state changed: player missing; state="missing"; refs: 50679521525744b780262505eb668542
- **79.49s | G2** Entity state changed: threat moved; state="moved"; refs: 26106fb395894705966649fa42b331c0
- **79.49s | G2** Entity state changed: threat appeared; state="appeared"; refs: 90355138c0014c9ba575045d5761eb0b
- **79.49s | G2** Entity state changed: threat appeared; state="appeared"; refs: 7bdc00131f2a4ecc95b1ab488cb99384
- **79.49s | G2** Entity state changed: threat missing; state="missing"; refs: 6e9a3b55f22a4a95b3af67a19fde9268
- **79.49s | G2** Entity state changed: threat missing; state="missing"; refs: 150db4f72ad74ea390aaf4015741d253
- **80.58s | G4** Inputs released during interruption; refs: 543f5f2e9c594240b6210a0515b4251a

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `87.855s`; investigation duration this resume: `137.219s`; cumulative investigation duration: `137.218s`; per-issue limit: `200s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `1342.995s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V889-03 | incomplete | incomplete | 68.609 | 200.0 |  |
| BLARG-REUSE-01 | incomplete | incomplete | 68.609 | 200.0 |  |

Codex reported 2 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


