# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.33", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 94.24371097702533, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8188e44b11384d56a096341b8e5f244f` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `faf7a6a6cb9d4979894fe11ee95d7a2d` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8c68e6ec6e78461fb3e462d3ef18b296` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8761aa65b4fb469f98d2aa52300b4780` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `466ad11019fc46b3917e873ddea76f78` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a163372a513f4eb48f2a55255046c929` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c0e8779479944f8fb25918f9f318bbec` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `23fb61d16e1b4d109ce5f981c295f080` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3e2428825eb7402a92631746a3e8efc8` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3d91eeb90b10436fa9216d7810ed0da4` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `389e26b4f2cf44f699dc5970f6a6cece` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `082fc63ef7f94838903e330e9cb85921` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 12, "motion_identity_observations": 12, "physical_input_events": 266, "semantic_identity_observations": 0, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2d711715dbb64c1892f9c68138ec2912` at `16.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `47d9ac27eae84ea18bde4a9f89868855` at `16.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ab7a0fe9a87441aaa8c9acb390de79e0` at `17.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6a6e6b014fa54ee285f98bf71329343d` at `17.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4f895d3e33244aac88a9d2e0d2560e94` at `17.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `915c6ec5f62c449894d2c013dc06836c` at `17.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `09f805590989403e94a8299cfd3491f3` at `17.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `91c6564be37741bdb288bc409c79f2e8` at `18.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8b638f8553fd40d9a5075f83291e66f3` at `18.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fce88dad261b44f59a3fbf557396c590` at `18.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dc83c87f815146bba56244c2ebb16813` at `18.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `71880d15138f4383abc73a86de828f97` at `18.8s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_2045_r01"}]}}`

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
Value: `{"event_count": 6321, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 5, "samples": [8.135909156058915, 17.141717420890927, 30.808621500968002, 5.819261524011381, 6.09305540798232]}, "macro_acceptance_attempts": 2, "macro_compilation_attempts": 2, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 2, "macro_typed_compilation_successes": 2, "macro_validation_attempts": 2, "macro_validation_successes": 2, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 2, "macros_interrupted": 0, "macros_rejected": 2, "model_calls": 6, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 2, "macro_scene_or_episode_invalid": 2}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3024, "prompt_tokens": 122862, "total_tokens": 125886}}, "bytes_written": 22181615, "dropped": 0, "dropped_essential": 0, "events": 6259, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00016761396545916796, "instrumentation_overhead_s": 1.2578940662788227, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 26, "saturation": 0, "serialization_s": 0.21603740251157433, "total_instrumentation_overhead_s": 1.2578940662788227, "trace_bytes": 22181615, "trace_writer": {"bytes_written": 22181615, "dropped": 0, "dropped_essential": 0, "events": 6259, "flush_complete": true, "flush_duration_s": 0.00016761396545916796, "instrumentation_overhead_s": 1.2578940662788227, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 26, "saturation": 0, "serialization_s": 0.21603740251157433, "total_instrumentation_overhead_s": 1.2578940662788227, "trace_bytes": 22181615, "write_errors": 0, "writer_busy_s": 1.231969123473391, "writer_terminated": true, "written": 6259}, "write_errors": 0, "writer_busy_s": 1.231969123473391, "writer_terminated": true, "written": 6259}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.075219, "p95_s": 0.0864, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.015158247417495305, "p95_s": 0.017284520901739597, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.110931, "p95_s": 0.1307, "threshold_s": 2.0}`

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
Value: `{"completed_requests": 5, "failed_requests": 1, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 6}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3d82eeb52c43490cb096b3a2e5ca5939` at `80.49315245798789s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.3150516679743305 s; successful requests 296/296; stage samples 1181.
Value: `{"recommendation_age_s": {"count": 293, "mean": 0.287805237800579, "p95": 0.3150516679743305}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 293, "mean": 0.287805237800579, "p95": 0.3150516679743305}, "inference_s": {"count": 296, "mean": 0.07983911245773433, "p95": 0.12042089609894902}, "preprocessing_s": {"count": 296, "mean": 0.03170533797182961, "p95": 0.08023992797825485}, "queue_s": {"count": 296, "mean": 0.03659861345265715, "p95": 0.08616660593543202}}, "submitted": 296, "successful": 296}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 293, "selected": 0, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 6, "responses": 6, "unmatched": 0}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 266, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 298, "cpu_suppressed_by_lifecycle": 37, "dispatched_actions": 266, "effective_actions": 267, "physical_inputs": 266, "selected_action_decisions": 267, "selected_decisions": 298}}`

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
Value: `{"deadline_comparisons": 5, "games": {"blarglike": {"count": 5, "median_s": 8.135909, "p95_s": 30.808622}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 8.578925423906185}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.31313131313131315, "lifecycle_s": 59.4, "observed_s": 18.6}}`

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
Value: `{"gga-1:blarglike": 8.578925423906185}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_2045_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 8.324056698009372, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.015214235987514257, "provisional_before_first_decision": true, "request_id": "a77d22106f7244d5a0b7ab09aa0425a8", "stage_timings_s": {"commit_s": 0.17026332905516028, "eligible_wait_s": 0.0013761000009253621, "inference_s": 8.135909, "request_preparation_s": 0.00032056099735200405, "route_to_request_created_s": 0.0014400100335478783, "scheduling_s": 0.013776149949990213, "validation_s": 0.0005234410054981709}, "validated_objective_delay_s": 8.322454193024896}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 137, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_2045_r01_01_blarglike_blarglike", "guidance_event_id": "d0b35de3eb7f40709e695bc852d22570", "guidance_request_id": "a77d22106f7244d5a0b7ab09aa0425a8", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2045_r01_01_blarglike_blarglike", "guidance_event_id": "0ac91ee5486b42afbdd006cd016c7040", "guidance_request_id": "a77d22106f7244d5a0b7ab09aa0425a8", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2045_r01_01_blarglike_blarglike", "guidance_event_id": "21a6277f992643588abdaad1eafcedfc", "guidance_request_id": "a77d22106f7244d5a0b7ab09aa0425a8", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2045_r01_01_blarglike_blarglike", "guidance_event_id": "11714d1b9bbc4d4aaec3e5adea4c434b", "guidance_request_id": "a77d22106f7244d5a0b7ab09aa0425a8", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2045_r01_01_blarglike_blarglike", "guidance_event_id": "a2cb30f886354038bb1bea2640a5fd93", "guidance_request_id": "a77d22106f7244d5a0b7ab09aa0425a8", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d0b35de3eb7f40709e695bc852d22570` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0ac91ee5486b42afbdd006cd016c7040` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `21a6277f992643588abdaad1eafcedfc` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `11714d1b9bbc4d4aaec3e5adea4c434b` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a2cb30f886354038bb1bea2640a5fd93` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bfd3341d63334166af3082514966f0e4` at `7.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `06dbca2985a645899bcfbd728ef27b22` at `8.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6caabb80caf94765a75049bf8a085e38` at `8.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `08c4dd49d9254b6784782b33d54326e7` at `8.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ceeb60028682407799137890edb0d216` at `8.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9e080ae2874f4ef0bfaf3c1d7acf3be0` at `8.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `13a003907bd743ddb672e9ce0721a392` at `9.0s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 156}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 133}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 133, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 290}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 133, "pairs": 0, "reward_events": 1, "score_samples": 61, "uncertain_measurements": 96}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 345, "malformed": 0, "scene_transitions": 0, "trial_events": 345}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 222.13 | 0.009245851638901903 / 0.01195316098164767 | 298 / 0 | 261 / 37 | 0 | 0 | 261 / 0 | 266 | 0.23498929392667206 / 0.25666805694345385 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 296 | 220.639 | 0.11279202373446645 / 0.19237406901083887 | 296 / 0 | 0 / 293 | 17 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 293 (100.0%) |
| Strategic LLM | 6 | 4.472 | 13.599713 / 30.808622 | 5 / 0 | 2 / 0 | 0 | 0 | 1 / 1 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 6 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 266}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.009245851638901903 / 0.01195316098164767 | 298 / 0 | 261 / 37 | 261 / 0 | 266 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 296 | 0.11279202373446645 / 0.19237406901083887 | 296 / 0 | 0 / 293 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 293 (100.0%) |
| Strategic LLM | 6 | 13.599713 / 30.808622 | 5 / 0 | 2 / 0 | 1 / 1 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 6 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/293 | 0.0% | no attributable action-effect or objective-progress evidence (276); recommendation rejected without an execution outcome (17) |
| Strategic LLM | 0/6 | 0.0% | no accepted, applicable guidance influence record (4); valid guidance was accepted/influential but no attributed action outcome is available (2) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 146 / 2 | 131 | 131 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 1 | 135 | 135 | 1.0 | 0 |
| 60.0–80.49340044299606 | 0 | 0 / 2 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `b43187fad2c34ffab4d72a9f978146a1` |
| 1.2 | 0 | 0 | 0.0 | 0 | `12f3858b466b45d8909f251d4f47c10a` |
| 2.2 | 1 | 1 | 0.0 | 1 | `3484a79900834c789036a3421eb0efe4` |
| 3.2 | 1 | 1 | 0.0 | 0 | `b49aec982bbc4eb28204db3f0fca3289` |
| 4.2 | 1 | 1 | 0.0 | 0 | `bcd7cbc182044bdc975f64ba61502178` |
| 5.2 | 1 | 1 | 0.0 | 0 | `7968c1ac8cb7414fa8609c41ad52e879` |
| 6.2 | 1 | 1 | 0.0 | 0 | `177aa65503fc455e9d8d49110340a665` |
| 7.2 | 1 | 1 | 0.0 | 0 | `108a3b6d86974101a62ca89c74125d8d` |
| 8.2 | 1 | 1 | 0.0 | 0 | `acb88a6660fa477092db2998c5780039` |
| 9.2 | 1 | 1 | 0.0 | 0 | `b93998c2bff748ab998f89dbd085b503` |
| 10.2 | 1 | 1 | 0.0 | 0 | `3022317613864051a387d5ad00a7b8ab` |
| 11.2 | 1 | 1 | 0.0 | 0 | `596c6ab32da2493bb4b14e40f0d6b448` |
| 12.2 | 1 | 1 | 0.0 | 0 | `7c1f91c73c8641c69d535db0a5ca9224` |
| 13.2 | 1 | 1 | 0.0 | 0 | `6847144beb6e4004802e03c9d64bd907` |
| 14.2 | 0 | 1 | 0.0 | -1 | `a23218493ec44670944ed1ff6c22415f` |
| 15.2 | 0 | 1 | 0.0 | 0 | `8fedf3b6d2fd40be82a44df6490fd817` |
| 16.2 | 1 | 1 | 0.0 | 1 | `c02008b887544c47a5422636ba51f044` |
| 17.2 | 1 | 1 | 0.0 | 0 | `fb2f508b9fb2490fb776dc4b0a616657` |
| 18.2 | 1 | 1 | 0.0 | 0 | `9f4612d8d2b74531810d7a97d1aeda60` |
| 19.2 | 1 | 1 | 0.0 | 0 | `65edfab481014c099c272f6f3ac1c431` |
| 20.2 | 1 | 1 | 0.0 | 0 | `fbf7c4479d5c47bca3ad346d5da2ddcb` |
| 21.2 | 1 | 1 | 0.0 | 0 | `b8c94774877041b6804c40d30b84176b` |
| 22.2 | 1 | 1 | 0.0 | 0 | `43e2659162d6434e8dce20cef7c7d8c4` |
| 23.2 | 1 | 1 | 0.0 | 0 | `5e827a3290ab4e8191098ae02ff6cde2` |
| 24.2 | 1 | 1 | 0.0 | 0 | `3552e0d9513b44c6ae6822184737076d` |
| 25.2 | 1 | 1 | 0.0 | 0 | `d5b08ab0f46a4400abf597131a7511c4` |
| 26.2 | 1 | 1 | 0.0 | 0 | `4ac1a260addd4b1f904e1a31a3fb9608` |
| 27.2 | 1 | 1 | 0.0 | 0 | `655df7c73a05477caa7555b3213a68fa` |
| 28.2 | 0 | 1 | 0.0 | -1 | `5d14a21460ca44b2a3daefe0766a8876` |
| 29.2 | 1 | 1 | 0.0 | 1 | `beb32230f87a407da5195f9e8975878b` |
| 30.2 | 1 | 1 | 0.0 | 0 | `00952eccdf5c4e329726c3bcef40fca1` |
| 31.2 | 1 | 1 | 0.0 | 0 | `0b99a9e84c5d45bfa150bad3eb38610a` |
| 32.2 | 1 | 1 | 0.0 | 0 | `b7d3496cc4fd4373b6c2cc97377178ef` |
| 33.2 | 1 | 1 | 0.0 | 0 | `b8d11d434ae3419a8080d93376e16152` |
| 34.2 | 1 | 1 | 0.0 | 0 | `de55e968849f4c6f900b8e42b77af597` |
| 35.2 | 1 | 1 | 0.0 | 0 | `9f58a104b9f5429593f9ccba9db3fc33` |
| 36.2 | 1 | 1 | 0.0 | 0 | `f40f3223158e435b9d18a42375ca21f3` |
| 37.2 | 1 | 1 | 0.0 | 0 | `a0b99dd0a0cc48e1ad80b4256918367b` |
| 38.2 | 1 | 1 | 0.0 | 0 | `c42f116dd62c4034802606b98b8a7224` |
| 39.2 | 1 | 1 | 0.0 | 0 | `8dc689968dd24e45888c4eba792b1fc9` |
| 40.2 | 0 | 1 | 0.0 | -1 | `a3f0a6c60a3e4fdca5635cc2f31f5e7a` |
| 41.2 | 0 | 1 | 0.0 | 0 | `3d59cae0e85a4683b1ca6b20d9861f1b` |
| 42.2 | 1 | 1 | 0.0 | 1 | `8bdc607c36024fa6b4e8c22e96f4160f` |
| 43.2 | 1 | 1 | 0.0 | 0 | `f1edbf488e624604a8da3a7aa20b6f26` |
| 44.2 | 1 | 1 | 0.0 | 0 | `f450785fce5b4c5e9fca3bad72c33b95` |
| 45.2 | 1 | 1 | 0.0 | 0 | `05d09e193d41441cb3a6cccd4d8e09b9` |
| 46.2 | 1 | 1 | 0.0 | 0 | `5e0881ecac744f9a933f7516358dfa92` |
| 47.2 | 1 | 1 | 0.0 | 0 | `abdeead4f53a4ce7b3d230e8af11b8e4` |
| 48.2 | 1 | 1 | 0.0 | 0 | `a7bf1ce3736f410586f9cd5e6e4b0f49` |
| 49.2 | 1 | 1 | 0.0 | 0 | `b2f8e58e05d6454c8c4e138cd1337ca1` |
| 50.2 | 1 | 1 | 0.0 | 0 | `caf874245a474071a71f5d4e40340693` |
| 51.2 | 1 | 1 | 0.0 | 0 | `ee57e5366cee4c81b760336d0d42b47f` |
| 52.2 | 0 | 1 | 0.0 | -1 | `b3bfc9d6682c4585ab7cd964f35412e5` |
| 53.2 | 0 | 1 | 0.0 | 0 | `d25ea8a062ee433dbde6792bc208b177` |
| 54.2 | 0 | 1 | 0.0 | 0 | `ecd61a0fba5d4f2cb7ae9cf0fd290cb8` |
| 55.2 | 1 | 1 | 0.0 | 1 | `29d66325fe974fce8952d0fcc65e4b85` |
| 56.2 | 1 | 1 | 0.0 | 0 | `ab05fcb4db6e42b599a843726b0df2f8` |
| 57.2 | 1 | 1 | 0.0 | 0 | `47c6dbed513345068f1b8660202881dc` |
| 58.2 | 2 | 2 | 0.0011098779134295228 | 1 | `617cfc7bd82848a9a1c3f4782c3c80c3` |
| 59.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a1384d44fced4580b1753e19d8d997ec` |
| 60.0 | 2 | 2 | 0.0011098779134295228 | 0 | `576e9e6dd073427cb451ef106ced0b80` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 7ec675932e6947fba3dfc7fb363c9dc2, e0b4ef1c73cb4d80841f6623619695cd, 6a059f47b0f34ddebd2afea9064cd86e, 28887b33c5d148de9648a61219b08981, 8a2baa5ef5474f0c983ad93dfbe01696 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | 639704f425c54e869f21c90ccb4ab6cf, ab8617ac25b143bbbe1215c7172b490b, 6cf3754b15d5469f84328d7b9cb0b83b, 27d1df73b35d4264893694a2dde22772, 40f2918bef0b4c58b2e9f0fa2e4b5595, 28e28efc3175409fa0034928cf98a305, f5d30472035a4f328361920ab331fdbe, 6d778e82f6a04df2bbe6fd5fcb95dbaf, d6c65e4550bf4b18bf2a286c98bf960a |
| repeated_stagnation | ineffective | 0.9 | 28887b33c5d148de9648a61219b08981, 8a2baa5ef5474f0c983ad93dfbe01696, d16cc12e305c48a4af40e75f1fd75b61, f135051bc1234dc29b7ac2a1777a593d, 0d1879e2bb2c42d982b1f3757859e438 / action:2ddac5e22c8f2383, action:0d44223ff9a2d01f | 53f80db0a29e41e7ac9c53176395071c, 6d778e82f6a04df2bbe6fd5fcb95dbaf, d6c65e4550bf4b18bf2a286c98bf960a, 40e2742d272e4b189ec5b4712dc8e849, 5d44d07abd724bbaa33787629ccc1096, c38d8918d7d24a278bba321f0a92e551, b70c8504e1884024ac64bae5462bb43c, 98fd557dffa346209bf01ece2940b8f0, b5f0d0292e8948d6a859a90cc79cb77a |
| repeated_stagnation | ineffective | 0.9 | 28887b33c5d148de9648a61219b08981, 8a2baa5ef5474f0c983ad93dfbe01696, d16cc12e305c48a4af40e75f1fd75b61, f135051bc1234dc29b7ac2a1777a593d, 0d1879e2bb2c42d982b1f3757859e438 / action:2ddac5e22c8f2383, action:0d44223ff9a2d01f | df9872c1c6d2406399d1af2566706858, 6d778e82f6a04df2bbe6fd5fcb95dbaf, d6c65e4550bf4b18bf2a286c98bf960a, 40e2742d272e4b189ec5b4712dc8e849, 5d44d07abd724bbaa33787629ccc1096, c38d8918d7d24a278bba321f0a92e551, b70c8504e1884024ac64bae5462bb43c, 98fd557dffa346209bf01ece2940b8f0, b5f0d0292e8948d6a859a90cc79cb77a |
| repeated_stagnation | ineffective | 0.9 | 0fe06d8d81d04d8abbaef287151a58f9, c23651dd4cec4494ad24d6df2fa7d92b, f2011a7689a8451b98f2c81920537eff, e04151439cd24523b5d7b25efc4a7216, afd083edfffc400185d1e4fe0213a097 / action:79f5e0b637a7b713 | 6d4718d206dc4fe397d3ab80f10e4a65, 96b361de7ade422f93b27236258cc831, f8531e97eb0f4e3589367dcc30e9082c, 562b77ddee4c4c04bc6e366d7d0c0e05, 9cc8495b94474810937fe4347eeb437f, 5808ae44fb3d4499b45a6b879c73642c, d154145c36af4dfea559ff75066e1016, 6e94f3e16de045689165fcc953e9fafa, 1c10c2b375534f1b9f94226a1d8306fd |
| repeated_stagnation | ineffective | 0.9 | 0fe06d8d81d04d8abbaef287151a58f9, c23651dd4cec4494ad24d6df2fa7d92b, f2011a7689a8451b98f2c81920537eff, e04151439cd24523b5d7b25efc4a7216, afd083edfffc400185d1e4fe0213a097 / action:79f5e0b637a7b713 | 26d5876923fb462384665096bc2baf77, 96b361de7ade422f93b27236258cc831, f8531e97eb0f4e3589367dcc30e9082c, 562b77ddee4c4c04bc6e366d7d0c0e05, 9cc8495b94474810937fe4347eeb437f, 5808ae44fb3d4499b45a6b879c73642c, d154145c36af4dfea559ff75066e1016, 6e94f3e16de045689165fcc953e9fafa, 1c10c2b375534f1b9f94226a1d8306fd |
| repeated_stagnation | ineffective | 0.9 | 0fe06d8d81d04d8abbaef287151a58f9, c23651dd4cec4494ad24d6df2fa7d92b, f2011a7689a8451b98f2c81920537eff, e04151439cd24523b5d7b25efc4a7216, afd083edfffc400185d1e4fe0213a097 / action:79f5e0b637a7b713 | c854b2eed69745a6bad7212559dcddeb, 96b361de7ade422f93b27236258cc831, f8531e97eb0f4e3589367dcc30e9082c, 562b77ddee4c4c04bc6e366d7d0c0e05, 9cc8495b94474810937fe4347eeb437f, 5808ae44fb3d4499b45a6b879c73642c, d154145c36af4dfea559ff75066e1016, 6e94f3e16de045689165fcc953e9fafa, 1c10c2b375534f1b9f94226a1d8306fd |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2e647989db3a423c823ee3dce7985e75` / `gga-1:blarglike:76` | d0da90bcf9bd46b39afda0403c140811, 8f671c38b2d2440b88ae1d522e897a80 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5dd0233b93e9485e8288a4e0b326c383` / `gga-1:blarglike:332` | 00f383d25fbc4994bb44f3b0f8293a4b, 8446551f938a438ea46f02d913e1f559 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `3a32df21a827409fbbae8ccd5c027591` / `gga-1:blarglike:336` | cb371499a76042c398ebc5921d039e36, 0a81dab85f2442509f00f0e6034b8943 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c3e73382c5b34c0f8c473e5803847db9` / `gga-1:blarglike:344` | fd0526325c9b41e896e27a3f5ff58398, 958e80c81a9b482e8dc2afeb1ac54d53 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b0b3cf620e6b4f5090f3fbd2743240c6` / `gga-1:blarglike:348` | 01ca05cdc03d442595afa58e898911c1, f1f85cf321084a40a5211da8c27ea361 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `d672c5664925446dae201cb3227a720e` / `gga-1:blarglike:364` | 0de1148719444d0da234f5dec07fd1cc, 5cce9bdb47414d97a4e3b936db97bb96 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b29861ed0c0d4e508054c5bacf5687fd` / `gga-1:blarglike:368` | e560658cec744d9ba449714b885e09a6, 6925679bac864fc7a460f9d4e009b6b5 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `ee6e222ab04d4398b6b49971c218f547` / `gga-1:blarglike:380` | ed04663dca944d89a745c11a62353b3d, 4d4adf332f364e3c814b8093c8ff0ef9 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `025a7edd55ca47f697f36da16d8b9917` / `gga-1:blarglike:384` | ae2db9717197499f9efedd6e19d01ea7, 4ceec1b43347487185763b22cf3e62e7 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `3daac968ce204d0db155bd7cb3f96f81` / `gga-1:blarglike:396` | cc027a95e6694ca283bfe82a16b7b05c, fbf667e3985a493c8caf314bc4bf16cf |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `23201bdd9831447faf9812526c1b26d0` / `gga-1:blarglike:400` | 6288c8121ab64a98b9fa26b0adfe5d7e, c7ce1ce037b847ce8ad018fe80dc63fe |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `4e2352cec7c246ceaf5152e92e246497` / `gga-1:blarglike:404` | 1bd2dd03822d42e48dc0f17ad8d5a28b, e84311f2cc0d4d5e9bab1fcb55c8ea04 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| learning_failures | 133 | trace_explicit_signal | cf6d5cc4e9d146a08914cee5dd763a2d, ba75114f33944579a20b9a94c997b1cb, d200257b0683492789832da1517b0282, a7b40ade9db14767b84350adefeac7f8, efbc737e3036494e8d6654dc2f0f1a1c, 40a96de7b6194b17956ef440cf264d8b, 97163250cc1543d5b75f58a8001d87cf, d923b3fa2f6d41b6a944afd4b21a2285 |
| stale_guidance | 1 | trace_explicit_signal | 3d82eeb52c43490cb096b3a2e5ca5939 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=293
- **Strategic LLM:** insufficient_outcome_evidence=6

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 6 / 2 | 4 | 4 | 4 | objective_model_unavailable=1, another_strategic_request_selected=2, discovery_retry_cooldown=1 | 60 / 156 | 19 | 37 / 0 | 2 | 20 | 0 / 133 | 0 | action_trial_or_execution_attribution | lifecycle_state_not_applicable:uncertain=100, extraction unavailable or outside expected range=192, no_compatible_confirmed_baseline=4, change_met_confidence_or_repeat_threshold=37, unchanged_within_tolerance=19, lifecycle_epoch_or_applicability_changed=8, lifecycle_state_not_applicable:success=28, lifecycle_epoch_changed=2, lifecycle_state_not_applicable:failure=28, reward_has_no_action_execution_or_trial_link=1 | bee636e55b1d4166bd130e15a63d4f80, a706848d885445efa146e4ceed57401b, 02c288ae04464b8d8c129f3fded45425, e5a94d609e204cd78758b293dc01e3ab, e7db130c36974cc0bdb135770531c258, 0416990f40734de8801939990a7b64e1, 540d5078b59641b7b2857e1c2a5820e8, 81991b6c712a45cfa30a9ab982b0ce1d |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 168 | 6 | 93 | available (135) | no_positive_active_gameplay_evidence=130, two_frame_activity_or_title_transition_confirmation_not_reached=130, no_confirmed_post_dispatch_gameplay_input_interval=126, feature_frame_not_fresh_valid_or_same_episode_scene=105, current_terminal_loading_or_overlay_evidence_blocks_active=20 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 5 / 43 | 12 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=8; assessment_returned_unclear=1; not_sampled_within_assessment_budget=29.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_2045_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 0d27f254a03f4748b3236c487ed1783a
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 267d92bd456f41d880784ff207c51d2a, 0a88a882410b41d6b3915cc07c50e754, d4c6f2efa670453498881febfe34bb6b, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 9ad86696e237404d89b3ede64fd3e57f
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 6 times through 59.6s; refs: bee636e55b1d4166bd130e15a63d4f80, 02c288ae04464b8d8c129f3fded45425, e5a94d609e204cd78758b293dc01e3ab, +3 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 73dbc1d7fc5b4ed98f19293882a7ef2a
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 8188e44b11384d56a096341b8e5f244f
- **0.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: a31d8af5245f4a0690d64fc6404b866d
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e8859f0b07fb410c90c05e1e219288fb
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: ba701c6f9e924e63adc15aa43df439f6, 886cab3d785948f19d1048da85f55f8b, 51ba5e4372324afdb2ffa9322394f459, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 7f021f0bf9d542a2b002e39cfe1a3e29, a247aa33863644359ae8256f71b01d05, 7aba7f6d8a1c4f58a4c7c6b7a62154a9, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: faf7a6a6cb9d4979894fe11ee95d7a2d
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8c68e6ec6e78461fb3e462d3ef18b296
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: e51de5a751174e52bf0fc76e1a1eadf4
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 790840731ec6405f884251e69aa4bfa0
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8761aa65b4fb469f98d2aa52300b4780
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 51f7a0912657409b8baec97d9ea5c13c
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 277209f54abf43a9aa8a3d5bbb870df6
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 466ad11019fc46b3917e873ddea76f78
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 31a2ebbffd1749db90b8c1b1f99e7bea
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 1da01490fdac43528afa8b2338f2da64
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a163372a513f4eb48f2a55255046c929
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 934e849826ba4652967718db5352cd60
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: d54abbee684349e78e8526cabb1875bb, 8d7a596722f7428899a46bec6ba52347
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: d0eb32ceb4984391b5708db40714eebb
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 1c525c25abb2477584dec4c10dd01d21
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 2b7f06befcea406fbccde314fc61eb9e
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 4b410a34b9434897ab64f3a57417a178
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 23fb61d16e1b4d109ce5f981c295f080
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 77b41d36308243e0b6bcc667b5de6b2a, 7dba23db6c634f808e9c52de971423fc
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 6cf3754b15d5469f84328d7b9cb0b83b
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: 2888da6498be4c29939c5a6ea680cb57, aadd60bcf0594b7bbdbaa050f2b5f7f4, 6c1ba93302ec44aca8809dba44b6ad9b, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 1ecfb2a31a174e638114a542779b72e5, f4d53a9e482541d59dffe2b555d542e1
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: c33b3481341742c19ebe7548be001715
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.46, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.46; entities=[]; refs: 3e2428825eb7402a92631746a3e8efc8
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 48374c35d6184f00bad2a166871940bb
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 7ad87f61a7fe4f5a96f916d9410a32a7
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.46, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.46; entities=[]; refs: 3d91eeb90b10436fa9216d7810ed0da4
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 73fbdfb465b7400f8442fa5c7a8de6c7, 7448cde0491045668d8f4243bb45181a
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 933f1d51720a4f729757486515f0ef27
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 72ccb2bd1a6540118df001f648229b34, c45682d8804142188f40a7e1ba673c9d
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 89c77471c6d84641aa8049f0ecc74c1d
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.31, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.31; entities=[]; refs: 389e26b4f2cf44f699dc5970f6a6cece
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d305e81b929a4bde889e89c27ce1fbb7
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 26347132fca7407ea7fe1732443174cd
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.31, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.31; entities=[]; refs: 082fc63ef7f94838903e330e9cb85921
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 31aab2a718714aa89e05937ffd235cff, 01c00784113e4428a430fab7c43be299
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: 40f2918bef0b4c58b2e9f0fa2e4b5595
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: e433e7e6934840228c97183ea7c5a5fd
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 8.2s; refs: 5fb8c6a2b20d480d954fb8fea84a0259, 68740f8842da467189818fa1b9e21eac, 89e3f198e95a4939bb9c5a819d307439, +25 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: f83e2c41c950476595545aef5a84a001
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.31, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.31; entities=[]; refs: 4cea400623414cc58b118465b9358404
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 5f85b1c181d646579133ca4f9ca288fb
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 8 times through 4.4s; refs: 931033f2e74d4fc69db5f39a66e994e0, 4e3c7e6d9efc432199b17a0b3d6c207b, 3e17f3c5c3994996965498f13d8e7edc, +5 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: fdaed74f61ed4d2b9b383478cdf99e1b
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 26 times through 8.2s; refs: 0f23286435d64caa9dc1834155b91628, 1ed7c4c3b39f401c9f73be18eec40de3, 3f963ff82d3e466a8961a28d0490e2ce, +23 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 9 times through 6.4s; refs: 23072296c2324b59b746bbb247c1594d, 643a2c1d80d34ef4abde35c7f1712cf8, 28d802ed12f04d8f8558271a390d17d5, +6 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 6e88535869e24f678bda96967e4c32ee
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.31, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.31; entities=[]; refs: 577c5f2d3e7846afa3b43555f09c8d35
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 7ca1773aabe745209ed670c0d148f57c
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.31, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.31; entities=[]; refs: 457a74a270c84a5f9be93bcafa2742ef
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 855f40c6b89e47588777728c5ff49137
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.47; entities=[]; refs: 1c5d6ea636744c8f9b4639fc943ba8e0
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 08a560efc1d14971965d064ff08257b3
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.47; entities=[]; refs: 14fe2d4c0b8947a58dfaa2729fde0463
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: c83286ea39e94daa86e8d28862f7543c
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: ef1e533f04b54731849462e1b37a866c
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.47; entities=[]; refs: 8c83f21720f04a5e9c253e70b8d665f8
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: bbc4d4e638b6440a9f6ecd3f53223b47
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.47; entities=[]; refs: 98f900dee3e04430992d47a9fc48572f
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 57695b7ce59342dbb221f41053fdf57b
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 2dea3f1424964ed1bb8806dae8cd91fc
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.47; entities=[]; refs: 41815e6676be451dbbb25573739fe577
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 197eea1514924e58ad41317b3cb2273f
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.47; entities=[]; refs: 715087439b8943ef84298711c709af56
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 0b56e2b3c16447a09fa4dcdb6b39a054
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 2875908ac9b3412d96e5db0ebdfb8a88
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.47; entities=[]; refs: 0de6af35998f40f0b558c0b91060d822
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 56daaab362b84d05826821afb5489c7b
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: eca5ac9f7e644a19b85c932235de56c3
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.47; entities=[]; refs: f9c37b1669334b4f9f8129253328bf8f
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 10476a5eefe64ba38e7a18e2bed18b93
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 82802450db8e4e1299ff729a2e74f005
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 53b9e7eae5aa4b8993cfcd2dab07ef3f
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 5fedabd79f684b1b9bc98bfda2fbf04c
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: d11e5671d6754a478e13890875d9316e
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 1e42a69c7ca14da0a6bb42ded2a43c72
- **6.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:136; expected_effect="produce the documented effect of ArrowUp"; refs: 39917f0f7e354b4f9688fb8eaae086a7
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 15fe3f0fd9df430b8d93c964e73241d3
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: f9007e0f383041c09bdcd7041069adb4
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: aa89fd5c3fa9433ebe68039e88e8d691
- **7.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:144; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 8.0s; refs: 653c99e0cafb4e63a4fd2ecc589fa544, 39f1cf77b3134d279bc8a37580a21c07, 050e4811ebbc4ccaa314b7842d9868f2
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: d625b48c51954de9a9301e53d80940c8
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 56669f37531247b19463f598f623c998
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: c4e6346ce1a344a6937236b11dfc8775
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6361192ee9a44c3a92ac1ec44a9aedfd
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 5442557e97604313b9eff2fda746f645
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 838d74620a394ce5ae1bebd466e59377
- **7.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 74c70416381045f9933cbd71f2f2f6b1
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: dd0ca07e3d6c4950b7ea6461f54b7e89
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a31a96af39dc4d749d3e3d23c4159baa
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.0s; refs: f719ba0ef4934f288b1c80ddd54abe1c, 9ad9184ca1904cab8fa479580ef099d7
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 87d045db430045b28c5b3321fcad543a
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2d3405601b764d4f9dddf72bc2067f43
- **8.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=inappropriate; repeated 27 times through 13.6s; refs: 296ad7b6eabd4e75b4c7737b2c8ec06e, c202ad3f1e1e4203bbd1e22e11dba65e, 1e79d200bef44a088f7662ef0057cafd, +24 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: a79b6dc415cc4349b22ad47508aa88bb
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=inappropriate; repeated 27 times through 13.6s; refs: 4c42688d51384a5b90c47bb8fc1b2550, 30e0e3920e4541379d6b4f2a2002c2e7, c3c197d9af3c47efaf887cec9a89f115, +24 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 4b4153da2872474a83f2a2287f54b318
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f9bd46b2339e400a84fcb090058bfb2a
- **8.58s | G1/G3** Objective refined: {'primary': {'text': 'Descend through the turn-based dungeon by reaching the stairs on each floor before the battery runs out; the score is floor number multiplied by nutrients gat; obs=gga-1:blarglike:8; reason="The screenshot is the pre-run title screen, so the immediate objective is to begin; the persistent strategic objective ; refs: 5824ff618269456ba1ffd60a1d03c435
- **8.58s | G1** Objective validated: Descend through the turn-based dungeon by reaching the stairs on each floor before the battery runs out; the score is floor number multiplied by nutrients gathered.; obs=gga-1:blarglike:8; refs: b5c0e7c094bb4e8d83fe9f8154466b80
- **8.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f456c29f034f4240b600417d5b533f15
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 2c97253d289d47ffbba9f9bd6997ef47
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6672e5e46f974fe4862dfb2a0b8cd98f
- **8.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:176; expected_effect="produce the documented effect of ArrowDown"; repeated 13 times through 13.6s; refs: da2ba4e1e5ab452bb9cf885c280b9ae9, deb93d0ed2a14055baf6110d8aac4225, 150e3a403dd046b7bdd7d438711eec29, +10 trace refs
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: ceea41b1c19745198958acec3107ca95
- **8.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fefabd9582c1479ca46f054e4bb2fb91
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 7d6c5d13d98d4100b651d17cd4b686e3
- **9.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b477c962ca5241a0b5b7d4f94ee564d5
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: d688d56b420347538252db3dba3717a3
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b113136a4110474fb5a53062deb634df
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 91f2117dd22b4a519bd1b75d2d44a274
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: a05b90d8b8424106b89c2d19d55fe916
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: d90663806200443a97fbf09273cf11c1
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: bca91744c20d438f949a84fca5ae777f
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 635932f582504444ba2c0b199f4fb9e2
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: f5900e1249524108a21f761d5df61cd0
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: fe7f3313f47843d6b85b01ed4e4178ff
- **10.74s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 258 times through 79.61227178992704s; refs: ac397e338f0143f8b6ded1d46d3f8d07, d0a620eeca0d46f1be7f7b22d64ea576, 9afbfb96898e4916b6c039b98d9dce43, +255 trace refs
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 49654bb95e70402785359572fc8d13a7
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: a5f1b3d3ae0048e7a48b38928747ae60
- **11.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:220; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bf1ee8e5108a46349a609bdf137b78bd
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 471548b045654f13a1c303f9a5267186
- **11.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:224; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cd3373efd50c4f32bdfd30730a323dd5
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 99ba7192e5b64f289f39c1e155d2760a
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 2147e38ab5fd4b84a251e5dacbc80868
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dea6d9367d9b4ca6a8d04234b91e4360
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 809723571f0d4f2281a904d207b02227
- **11.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 52c862255e06430ea8d67778377fef79
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: 5fe35f1f2bb4484c864d43020fd25831
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 6e9d51309a3f4a3c804dd402baa2aa83
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 7b4a573319b54baca4f938d8a9931645
- **12.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0e7f1fb74e62456287f5aa4132733578
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 52ea23c388a242698ac0d71585ae9714
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a3c07642981c4f46bb80c6bf2c1dcf7a
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 978b4bded15b4c5d83d2ac9f81e35038
- **12.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8e9748e6ce1b4203bd8b9651ef203a3f
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 7cf470e13c0d455ba0e9a7073ff3a405
- **13.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: da958ff5a30c4d0dbda8443228f045cd
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 98f15d04e1814f19a4606e011523191b
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 106b0e7c4264489c8b80048249bfbad9
- **13.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c7e3272d0a9544f88d9bfef2ec22fac6
- **13.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:272; refs: 98aae89dcc43471fa50a9b36bf87394d
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: edafc308627345f5a86ccab2ff4928b3
- **13.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 29b04f8a0e764cffac0c9a449e011fb3
- **13.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:276; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 14 times through 16.4s; refs: 030b6f86c6614299a66eb266624128ff, 80f499a2026c4344ae8bfcb994f0cc65, 248287d3ca68439da0c8899ad459dc1f, +11 trace refs
- **13.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:276; expected_effect="produce the documented effect of ArrowDown"; refs: 77e6533a7b8d49e9a88555a1ce76610d
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: e28f78cddcd94b7b910681e0cf1cf6da
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: f864f80f2f5b43f6b09833843e2df883
- **14.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: a591524e16b1486fb3ae0ef15d349338
- **14.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:280; state="success"; refs: a57f2dcccd52490cba4bd1d3df3d9326
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: a26a542f75854c04b1c59354705b0048
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 8d6c4948b9ee45c5a3f09f0d42f72127
- **14.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: d8751d24e39c40098210e540f5eb77e2
- **14.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:284; expected_effect="produce the documented effect of ArrowRight"; refs: a32c88bccb1c4aa797818e25f44aef53
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: bf92b26d04da4af6939d17cefe881981
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 6 times through 15.2s; refs: afde7c8990a84439987f183348c90ebe, c9fd804f34d04729a7a96a8010572473, 8ca6e2030e694f4bb7f5ee36b4eb7fa8, +3 trace refs
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 22d1534ea9f3435f9e83572e9fb6c82d
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4c114ea7c3a7423480f97ee19c856961
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: 1b94c44cfaca49f1b246ce5c70b72de5
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: abb22c6f275741159ad3ef436d6fe12c
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 507a185f4dd1446b91ab9ca9150cefdd
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: 06b9c5a82d324d28a4bbe88412173448
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 6d09ee901bb84975aaade3c1bf87be19
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a5bcff426bc649e8a627fecf04d8f65f
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; refs: 4484f5f95b05435bbf90b5a3471d345d
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 562704a12c8c46df8a91fb10e47fd7b7
- **14.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eba8d2dbd57b4aa2b932ad4fbf3123ae
- **15.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:300; expected_effect="produce the documented effect of ArrowRight"; refs: 65e3fd7a05ef46909e7d7fa5633e361b
- **15.00s | G2** Lifecycle success; obs=gga-1:blarglike:300; state="success"; refs: a9c600f94e114718bea32a3d36b4392c
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 5a549bc4523e40508774a3492ac53dfd
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 57e51bae1d534af782aee21723559508
- **15.20s | G2** Lifecycle success; obs=gga-1:blarglike:304; state="success"; refs: dcf24aa46e144256bcf1e72fea97649c
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 7441ca0fc11d49a8b8cb4626efffe4e9
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d9bb499e2f214978b3aedac826555e38
- **15.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 27fc023a97e342919349e18d4c5a47da
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:308; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 19.8s; refs: 3c16b867e728474fa4524eb8a98ee39d, 215784231dcb44089a82828719bf21f0, d6ef936517ac4ee7bd5f5a6462530862, +20 trace refs
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 7fecb749fbdc426db9da94ae6d618241
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f33b621da22943d6bb82518cdb415cbe
- **15.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: e399662ea8ae421fa4954bad68c42636
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 3155e54bb45a40c6af666d933b5a7165
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 5635a147720b4cabb41fc07141b4501c
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7480df4ec3574c4eb6fd55e1096da8af
- **15.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:316; expected_effect="produce the documented effect of ArrowRight"; repeated 11 times through 19.8s; refs: f5d30472035a4f328361920ab331fdbe, d6c65e4550bf4b18bf2a286c98bf960a, 5d44d07abd724bbaa33787629ccc1096, +8 trace refs
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 6ea95cdb029b474a9230c89572d8e4d1
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 8b46fbebfefd45999e75ce73604f6a9e
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 576ae7e0c93241a0b44197e3224b4360
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: 9acb7ecb12fe4d8f9102346d363197b5
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: 823aeb3377f94c04aa3576daa00db3ac
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 2fa262c268364cb0939b21a371c592b1
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: f62e3aa03f8f49b8886c500ca6c9dda6
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 31904e3dad114485ac5e8cbcaa01a5ee
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: acef183c84524e08b5b71f537dc92890
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; refs: 33dc4d6c26484d328361b44578b2a9cc
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 1f49cfb0b5ee4585bd7d0751a32d6d0b
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4394, identity=0.59, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:4394"; player_identity_confidence=0.59; entities=[]; refs: de0b9df66b0f44d79a182bc037c99ab0
- **16.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:332; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=inappropriate; repeated 2 times through 16.8s; refs: e5aac3f6ce344975bd69f61a10b06572, 0cad6dac56b3427fbbe9f4a8f66c8f7e
- **16.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:332; state="uncertain"; repeated 16 times through 19.6s; refs: 92c721fd3e914141a7af7c7956387d66, 912ad14f8b8644eeae5eef323ae0f0eb, 8a3f49c8dd54486eb20043aa24592dea, +13 trace refs
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: f6287d1f700c4f8a983bcbc6b11d1911
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4482, identity=0.61, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:4482"; player_identity_confidence=0.61; entities=[]; refs: 2d711715dbb64c1892f9c68138ec2912
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: dc52b383f21148089b68b899ee9ad82b
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4482, identity=0.61, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4482"; player_identity_confidence=0.61; entities=[]; refs: 47d9ac27eae84ea18bde4a9f89868855
- **17.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:340; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 17.2s; refs: 380f64e32cb34347922e4ed725053b7a, dfb04a057ce641dfb81612f8c5c91678
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: c20dbae9c6e141828d73212b97c16cb0
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4482, identity=0.61, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4482"; player_identity_confidence=0.61; entities=[]; refs: ab7a0fe9a87441aaa8c9acb390de79e0
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: ce314ec98963494cb8e311e9917393c7
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4482, identity=0.61, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4482"; player_identity_confidence=0.61; entities=[]; refs: 6a6e6b014fa54ee285f98bf71329343d
- **17.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:348; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 17.6s; refs: c4456b53271e4497932b08cfbc5e2381, 0cc04db27c8146bb94c7497d54b8bbbc
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 41c4522a97f841638e0ada982c945f54
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4482, identity=0.61, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:4482"; player_identity_confidence=0.61; entities=[]; refs: 4f895d3e33244aac88a9d2e0d2560e94
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: 22a3232b9fd44624901fa1f2cbec6f59
- **17.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4482, identity=0.61, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_track_id="cpu-provisional:gga-1:blarglike:4482"; player_identity_confidence=0.61; entities=[]; refs: 915c6ec5f62c449894d2c013dc06836c
- **17.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:356; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 18.0s; refs: 42c8704888c4474596227f51c7c00998, 92fbd947c711452fb6ce03ca2bba0bdd
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 0b4ac52957cf4f7bb940f708620bdb30
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 494599d34185463c8c3ab8a75da7aaaf
- **18.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:364; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 18.4s; refs: 18745452721a48e39521aab3f5bce8fa, 38d51a60b1094c6aad950536c5a70532
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 8929da6c7bcf456d82da9298b081057c
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 48a191d481b34df6bc1202e401a930e1
- **18.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:372; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 18.8s; refs: 2f9317e76fa0422bb7d7a01dce72655a, 3d4ce7d0c29e4557accd4535958fc128
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 0f11584b59964c27aa631f52bf60f101
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: ab36765e80904804b1da3ad1d91e792b
- **18.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4482, identity=0.61, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_track_id="cpu-provisional:gga-1:blarglike:4482"; player_identity_confidence=0.61; entities=[]; refs: 71880d15138f4383abc73a86de828f97
- **19.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:380; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 19.2s; refs: 849781560c9a4350abfb025fea4d4855, 334a5eee2f9646adbb396aa164d758f9
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 0fd1ee783d1a4aa095dd8f8f164bdc5e
- **19.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 39b3e0cd1470407ba9f7d4b7cab1036b
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 79dc9273853a439388e77ff09fd52fc0
- **19.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:388; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 19.6s; refs: 62ffb11b31b24ed9a81d6b9d7122ca01, 72e9e74f645040c89cc26a5ae0d1cf6f
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 51ad28edfe7b47faad49279c06eee3ec
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 529ddc533e5f4ae7afb3ec2aad588dcf
- **19.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:396; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=inappropriate; refs: 5243dc19d55842fb8af5c88b8acc9915
- **19.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:396; state="active"; refs: 207668fc823a4223b92e8aa78dc395fe
- **19.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:396; repeated 2 times through 21.6s; refs: 9b52e98d2a584455a9667065b6ffbeb9, 9084f678c8694317b2fe85166a690b06
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 903587447a024b1a87ed14def798366a
- **20.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:400; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 20.6s; refs: c75f7791adfd4a02bc80b9de018b23fa, 6046ba2600974252bf83b81061fd7f73, 7dbac9abf9ba4bcb9875ff1e26216442, +1 trace refs
- **20.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:400; expected_effect="produce the documented effect of ArrowRight"; refs: 4bc0476b4169495bad535ee14908cf14
- **20.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:400; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 37 times through 27.2s; refs: 4ebb38f0340a47cbacd47197ef71729e, 1c9b45465af94433afd5e6bc27c284be, 3c855085cdd844178c81d4249d6e49ea, +34 trace refs
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 31748fbac68541558b6e5f08a5b07aee
- **20.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 5382d27437d7401c8cf0367a53688e99
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: e3b87a95eeb74634a0597b2b85ae54c1
- **20.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:408; expected_effect="produce the documented effect of ArrowLeft"; repeated 7 times through 22.8s; refs: ff27eb5d7d004ae8b24c5eae5f238c56, 271e490b8af1445d8cb1fd7d2866e036, cf9898c5d6e2439ba26b34174b88072f, +4 trace refs
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 0a677abf82a948aa8acc8af2f5dd22f3
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 3965f26e057249deb1785c62d050684c
- **20.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:416; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 21.0s; refs: 3fb942a456124b319b5691a0424f6cc7, 906ab614ca034a96a206b506a0917d36
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: 13e19e6a7c66426c970eac701b34eb03
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2ec03083294f4496955d5fef7e9788ec
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 8293a252f315451fa0569e9773157e24
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1862a65425b74594949cac543bfe4f7c
- **21.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:424; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 31 times through 27.2s; refs: 216902d14b564e45a3bda134cb49c4a5, a0724b215a64489ea550aa10c481d772, 1a27847b4d7c4c2fa305c37694961cdb, +28 trace refs
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: 0f6e8335d2e742d59d1c802ad5a7b3ef
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: 3b1f52b4bdcf492880e0e606b1b855c1
- **21.50s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:332; repeated 51 times through 74.34314902301412s; refs: f2dfd49da4cf4f4fae9e322ff0c8b1ab, 9597b33287a74d8195417f3fc0b29df2, 17fb7ae16fc64669a31f971d5ed53fec, +48 trace refs
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 47b28083a6234abfaefa9241dc622096
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: 5a69fd2c68c14b628f9ea4ef0d7e9d13
- **22.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:440; refs: 59b0566c0f4e4cb8bb6afd0da200d357
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 4a2ffefe6a65410b91d8958f64364d99
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: 0edbf63d61f743919f93c17d438a8d44
- **22.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:444; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7189f4e4f9cc40628271f706c0313907
- **22.40s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:448; refs: 0c0159da1d6c41e0ba759c257975b50c
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: ebca28e8365e4cb885a79373f96e7392
- **22.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:452; refs: 929ec9dbd50745daa92859edb3518ee5
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: eb02d49c38f54c648fd8478935cbb0d7
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: 624a9009d95e4e528a62388b4244cdcc
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5138467dac9140798edcdff174ab3aa9
- **23.00s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:460; refs: 6bdcabdbffad4f5382aad1760410e332
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 65f98a26fd804d0a86cc8a0d444593ed
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowLeft"; refs: f1882e6b28444bb49f9fcd1504ffdc75
- **23.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:464; refs: 0049a6b218e7473da80189cd81382d60
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0ee0ba896d894a6aa5bba019469c2100
- **23.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:468; refs: be12e991b5bd4cbd844e632f0a16505f
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 75b91a76707f4d45984c8ed7bf8b7df3
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowLeft"; repeated 5 times through 25.2s; refs: b40079131c824adb8261a3d79692b982, 067af9b103d6424db97587902af76d72, 6b94c112c5bd43199d30acf6fe52c341, +2 trace refs
- **23.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:472; refs: 99734a41538c429db919384057a0f93d
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 016f8a42b6734958a34883093c6b47db
- **23.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:476; refs: b5166c885fae46e1aec8880e29ebc666
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: ac2f3928356c4356a366b4104a89fd5d
- **24.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:480; refs: 8247aeeae3d64f8b8c01c84ae54902c4
- **24.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:484; refs: e619d54c23be4ceebc5c2c910a557385
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 777565541b6f4e03a97ed0d5d8715d30
- **24.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:488; refs: c7f021d27708456ba606d22ec2d1e3b7
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0697900fff0249de8284c33b004d5696
- **24.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:492; refs: 7f72e851a6104caba87e58c79f80b9aa
- **24.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:496; refs: 095e579f0eae49aca7855573a32e43c1
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: d34e76820dad41e1a1dd208d20dac6ee
- **25.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:500; refs: f9fd761e2e154f82998d924dc7456def
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 4725d0cc81e24c4c8484d51d51235868
- **25.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:504; refs: eaeebb4ab63b4b7fae940fb0184e46bf
- **25.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:508; repeated 2 times through 27.2s; refs: 77fb3bbc90aa4fb09fa6002d43ba0b93, 1e77f51f35864b74bb50c78d32e8f7ea
- **25.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:508; refs: 86b78f30417a496d83ebfdd20734ec0f
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f5d2e6604b604b8487273e6f770678b8
- **25.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:512; expected_effect="produce the documented effect of ArrowLeft"; repeated 10 times through 27.4s; refs: f3d9ed11fff1451681122fa513f89013, f7b818fde2154ec4a8c823a7794b6d97, f53bbf3f691c4e9491cabf5e1b2f843d, +7 trace refs
- **25.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:512; refs: 4e50cd64962f4c8381bc74cd33f26d28
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 79c5fe470d424da39ecec7f76ae0ca4d
- **25.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:516; refs: 19dea15ccfd644f4adc8602c822ffbdf
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f281246c50f54d838761f2d74e5fa37b
- **26.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:520; refs: 6cd222e8c93c4c83bfa543d1cb169e20
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 9467d58c8a6e4597ae2da411fcf5b8fc
- **26.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:524; refs: 4b0dcf443997486ea819b653a4d04746
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 53a09d8fe1a34c9380e4e761557080d7
- **26.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:528; refs: eabcf86e386647eeaddf70a6f72f9798
- **26.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:528; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 7ba2fc67f24c4bfb9e0edf7a886774cf
- **26.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:532; refs: 8304a2cf93ed412aa1afad6998438d14
- **26.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:532; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 37b0dd866e2f4eec96c8e078f38df148
- **26.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:536; refs: 12736187dcdd4aa98f13fc4bc2d9be0f
- **27.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:540; refs: 5eecc7e6f05c47a6b24a1432a050a758
- **27.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:540; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: d70f670c0308403694347679587c1972
- **27.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:544; refs: d66603ab54ea478983a75788186c8330
- **27.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:544; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 7b32d4a5394d41ae9c740eace61c89fb
- **27.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:548; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 27 times through 32.6s; refs: 09b9f550b7a54967b6b27d7300f6caae, ad0edc940d6d40a5871a758bcc397f4c, d388acd4f058406f81b786241e01edb9, +24 trace refs
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:548; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 9c08046b7f8e481cafce094a9d420d45
- **27.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:548; refs: f5314365d1a14f798dd0b7a534d1b6f0
- **27.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4f7d5f72b26246139793c1531456b745
- **27.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: c47bf59d950c41ff9d30a05f2892f60c
- **27.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:552; expected_effect="produce the documented effect of ArrowDown"; repeated 27 times through 32.8s; refs: eaf13d987c0744dda866ff0f13ed9b3b, e8ddf4b25d3e447e90265650ca95685f, 171f1e99187146beb745bd341095e13e, +24 trace refs
- **27.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:552; state="success"; refs: 0d067153a7054e90ab40fb13023e5ed6
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:552; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 722617a6a45b4aff8760a23fdaf491a5
- **27.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:552; refs: 964f062523a34901bab675e06bb566e6
- **27.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:552; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 8dec76a497654061a53d1ee2b374f064
- **27.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: f9595e48b5c74fe396860b2d40ec453e
- **27.80s | G2** Lifecycle success; obs=gga-1:blarglike:556; state="success"; refs: 82e520f1df2d42bea5f683371e6ff827
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:556; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 28.6s; refs: 76c6dfc19be84b679d98c9d697eb3020, f7e4f1a337124726bcd118e448e017b3, 3ee0fc3cc4214a998f61c435c4faa50e, +2 trace refs
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: a49db3d9bb774cec98de7398b0a18468
- **27.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:556; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4ac3d068706644638d690c2128d0bc46
- **28.00s | G2** Lifecycle success; obs=gga-1:blarglike:560; state="success"; refs: 51e589ee87e242348a7a73ce20ca8d7c
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: 72bc20cbb3444617869a440a7b2e6a90
- **28.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:560; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: caa2662fffd84f1a9b6560c0f948e119
- **28.20s | G2** Lifecycle success; obs=gga-1:blarglike:564; state="success"; refs: 856e1f43f210493094c0a163e11e08fd
- **28.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:564; refs: 65321aa842634f478577d6120e8e1c0b
- **28.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 42f5b66a95934a9b8461332c11c45c8c
- **28.40s | G2** Lifecycle success; obs=gga-1:blarglike:568; state="success"; repeated 2 times through 28.6s; refs: 9386dfbd504b4f9398b6560f4b17cf9e, ded0f657a3954d9284078048265ee7e3
- **28.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:568; refs: 27806798d15a4056bd25bde0ff3cf3bc
- **28.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e28141e381574a2ba7a5627c8e894033
- **28.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 923354f518bd46a1b13c362fd532b5c8
- **28.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 2a87c610af3c4cd8843c009a23203987
- **28.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 45a8972e2b3b49b0aade0e61fcc9b612
- **28.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: d2a0020014bf43df98a6921e6bc91e7d
- **28.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 46db00506d55491b8f53fa7688f238d5
- **28.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: a2e09ec75f564a25a10c986e8323ca54
- **28.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:572; refs: 6fcc11dd76464e9ab46fc7c73a5aa0f4
- **28.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e4b5ed675609437f885520422f9babbd
- **28.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:576; state="uncertain"; refs: 20bc643ef8a94adba38cea2116d496dd
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:576; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 32.6s; refs: e16655a03f89491b9b4a0ff31eddf3f7, 2c2365eb2a864313b54981713b71c28b, 55d1f140a0844ea19d86074cd01e60cb, +17 trace refs
- **28.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:576; refs: 3921952cd1e547129b30efba623a8382
- **28.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: df54464912294c6583f9660808d72eca
- **29.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 4562d82bdca94f28bf38a5f27e3315f3
- **29.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:580; state="uncertain"; refs: 1706ec5e4734498dbcb84560bd67d9f9
- **29.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:580; refs: 87bc820bdecb464e816a6c64639bb005
- **29.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8fa7ac40e27f43278eaa3db41c7c5314
- **29.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:584; state="uncertain"; refs: e984e70c772a43aeb0acf28854f43c85
- **29.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:584; refs: b67e245f310541e69c2c641af931f337
- **29.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:584; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: db530f84f83045cba003817328655721
- **29.25s | G2** Entity state changed: resource moved; state="moved"; refs: 59f66e8c11a848ecbf9eeda7c3f1db9b
- **29.25s | G2** Entity state changed: resource moved; state="moved"; refs: cfef396478c643458805ae381c0aaeed
- **29.25s | G2** Entity state changed: resource moved; state="moved"; refs: a2715b5637db48e89778a069d1b9c366
- **29.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:588; state="uncertain"; refs: 2d2636bf31ac4e1fa77f65cbafff7cf5
- **29.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:588; refs: 89c69ad439514df08bb0f51aa119a381
- **29.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:588; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 9ac1c583b6f54a60bee67274c19f3263
- **29.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:592; state="uncertain"; refs: 733dd143ef1d458c8ed288f562f4dcd1
- **29.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:592; refs: 444ee6c3b4fa48d1b6b24a10c50b4aa4
- **29.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:592; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: c1b3a38be2084d1fa1479706b90f906b
- **29.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:596; state="uncertain"; repeated 11 times through 31.8s; refs: 4412686eea0b43a698759125cf2e6b0c, 2d1dc765127e45e1bafe8f7222ac73ea, 671085644e834b7f83c512e4e8582298, +8 trace refs
- **29.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:596; refs: 535ba6b5b5d841e1939c3034c2f6001a
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0d7a5da1c4ed4e2fb140b72ba99762b7
- **29.80s | G2** Entity state changed: resource moved; state="moved"; refs: 6956cac796d24121a0702437686e7a5d
- **30.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:600; refs: 40a5a538eb3245349a8ee9ec0d118cb7
- **30.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:600; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ce35fd24d4bb4e96962e8a445aef3c6b
- **30.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:604; refs: 1577e9ac9d19476989f861b894f791c2
- **30.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 13d17fb07d664d1ba1b49f20ea7355f4
- **30.37s | G2** Entity state changed: resource moved; state="moved"; refs: a98a574b028a4c14b4f827ef4a2ea157
- **30.37s | G2** Entity state changed: resource moved; state="moved"; refs: 1a9fa9bb84e843f4b6d47db29cb3ce91
- **30.37s | G2** Entity state changed: resource missing; state="missing"; refs: db22c5ad1ba54be5bba7246cb91efc2a
- **30.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:608; refs: aca7f1a80f1e417b90f2de34ed167c8d
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8356, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:8356"; player_identity_confidence=0.57; entities=[]; refs: efda74f341534f9cbf88bc9a94100f8a
- **30.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:612; refs: 8f0686b9c994468eaa57932f14ef51bc
- **30.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8356, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="cpu-provisional:gga-1:blarglike:8356"; player_identity_confidence=0.57; entities=[]; refs: 2fde613570fa43108efef3471be452b6
- **30.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:616; refs: 098aa558ba2a4ad9b3857bb210cd5f1c
- **30.91s | G6** Learning update: action_sequence; obs=gga-1:blarglike:472; outcome="repeated_stagnation"; repeated 6 times through 71.9786254200153s; refs: 639704f425c54e869f21c90ccb4ab6cf, 53f80db0a29e41e7ac9c53176395071c, df9872c1c6d2406399d1af2566706858, +3 trace refs
- **31.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:620; refs: 16d444b18daa4ebb997d52594aab660a
- **31.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8356, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="cpu-provisional:gga-1:blarglike:8356"; player_identity_confidence=0.57; entities=[]; refs: 94c3384f8b5f4c4a9472cfefdb6d765e
- **31.18s | G2** Entity state changed: resource moved; state="moved"; refs: 91ee9328d6364a8197bfd298903fc36f
- **31.18s | G2** Entity state changed: resource moved; state="moved"; refs: d52c87d16ee04251afc3ffcfc8f52ffc
- **31.18s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: efc153ddefd9401b8c2cb5241fbd9564
- **31.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:624; refs: bb831eb1b3e640fdb470aadde244ce0a
- **31.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8356, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="cpu-provisional:gga-1:blarglike:8356"; player_identity_confidence=0.57; entities=[]; refs: 9fa86d58b4ee4afba09568b5af290a19
- **31.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:628; refs: 9f7b2659e6394bdf849e1a69a909d624
- **31.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8356, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:628; player_track_id="cpu-provisional:gga-1:blarglike:8356"; player_identity_confidence=0.57; entities=[]; refs: 67c1f9140834403ea8c3b783fc6eb3b9
- **31.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:632; refs: 9ad9b547a5554e1eb93bdeeabe0790d3
- **31.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:636; refs: f0339948a67e429b95865f4d67028011
- **31.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8356, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:636; player_track_id="cpu-provisional:gga-1:blarglike:8356"; player_identity_confidence=0.57; entities=[]; refs: cbfb1ad813f145d38caf6decc01e6bf9
- **32.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:640; state="active"; refs: 92bca68b85014954b7fffe3873ab8c79
- **32.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:640; refs: 85e9b21df60e430f8e7a8ed98865a9de
- **32.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8356, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:640; player_track_id="cpu-provisional:gga-1:blarglike:8356"; player_identity_confidence=0.57; entities=[]; refs: 4f663f6ce0fd45869bd966d98e38c77d
- **32.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:644; refs: f8a07262659245d79b72e9029ffe01e0
- **32.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8356, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:644; player_track_id="cpu-provisional:gga-1:blarglike:8356"; player_identity_confidence=0.57; entities=[]; refs: b3453b6931cb4a649830d13323e6b35f
- **32.28s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8c2b77e9ad624e89aff8f9bacd3d66cb
- **32.28s | G2** Entity state changed: resource moved; state="moved"; refs: 2baba57a06074a5cbbbd9ba640f506f8
- **32.28s | G2** Entity state changed: resource moved; state="moved"; refs: 1fba604da09d4d989e964a5a5e422359
- **32.28s | G2** Entity state changed: resource missing; state="missing"; refs: 5d9739c03db04ccfbbce1add7d34b6a7
- **32.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:648; refs: fd02b7ca4fd549428095b1de62d3be09
- **32.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8356, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:648; player_track_id="cpu-provisional:gga-1:blarglike:8356"; player_identity_confidence=0.57; entities=[]; refs: 24037acdad3746c7a17fabb054e10e9c
- **32.55s | G2** Entity state changed: resource moved; state="moved"; refs: 47751b2c8f6f4361875f2471ac1e16dd
- **32.55s | G2** Entity state changed: resource moved; state="moved"; refs: 8135bd9434fd40ba8b1575878d4a1085
- **32.55s | G2** Entity state changed: resource moved; state="moved"; refs: 22515dbed41748f1850942ca33aac610
- **32.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:652; refs: 054902f12cee477c978d7f959a1a274b
- **32.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8356, identity=0.57, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:652; player_track_id="cpu-provisional:gga-1:blarglike:8356"; player_identity_confidence=0.57; entities=[]; refs: 7019711369804092b1d575f72647ada7
- **32.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:656; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 57 times through 44.0s; refs: 8ec542c5b688486aa46e5ef1a1ff195b, d15437e84d04497d9138f5e61565878e, 90eb23cd77fb488aa9fc5b9ad0abd560, +54 trace refs
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:656; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 35 times through 39.6s; refs: 42d06871bb3e4b5d8141de8b0831c122, 36d873b0dbac4c999b07ee7e0b73c277, b5b7756eb0c44639949ed4f87184bc53, +32 trace refs
- **32.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:656; refs: d1513479c3244830bb5bfe17c2c406cb
- **32.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:656; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f0d22041485747b9a6ec34ff0e6c0a4f
- **33.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 79b61f70751d4f92bdc03d09cac53458
- **33.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:660; refs: b7d51902510947439eabd84f28a33316
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f6a2c75193fa4cfb87a27f0254fc0fc2
- **33.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:664; expected_effect="produce the documented effect of ArrowUp"; repeated 16 times through 39.2s; refs: a976cb389e9d4d24a6cf88d1362bf0cb, 88c6effc26c54035a3dc9760a12e0571, 4cce268b42294957a12809c6cf6e88dc, +13 trace refs
- **33.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:664; refs: 46f5cc9d50134fed888ae10c0bf593bb
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 67d5fd879e03429db954e773f7d0934a
- **33.35s | G2** Entity state changed: resource moved; state="moved"; refs: 617c2f2f004f411cbe82defdc192ba4b
- **33.35s | G2** Entity state changed: resource moved; state="moved"; refs: 96c5ecb5eed140afbacb97ea4de1233a
- **33.35s | G2** Entity state changed: resource moved; state="moved"; refs: c5dcf74e31a848299415f24c440866b1
- **33.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:668; refs: 9b9673e6d8344165bbc197cea73236c2
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ffc2d12261a34d808e429d0541175180
- **33.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:672; refs: 15ba92a528bd407dbd9201feece2f1d2
- **33.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:676; refs: b51c41f829e340828ed8aa29bdb5b454
- **33.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:676; refs: 6f12b2ff1ef44ff7b20483829e5c4dac
- **33.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:676; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: cbfa00376c8f46ea9fde23010fdd8295
- **33.88s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 9573229525a64096b4dbb8eb95546c7f
- **33.88s | G2** Entity state changed: resource moved; state="moved"; refs: 87095f33c9b44caf9fa2be88ede54468
- **33.88s | G2** Entity state changed: resource moved; state="moved"; refs: 1f47a48d544b4604a0bd604871e6eb55
- **33.88s | G2** Entity state changed: resource missing; state="missing"; refs: 2cb8e9ee70b846f0b55403be52417908
- **34.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:680; refs: 37e457b76d51478f894ae0203e26b9dd
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cdf5e1802b664e659a88dcc824d43afc
- **34.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:684; refs: 8207bd3e0d564bac8fdfa9f7d5bf66e9
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 1de8afc4c7a74864b0c6bb8e55270e0b
- **34.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:688; refs: 2990edc3791d464cb4a3e05224886048
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 190083a26a5c41d688dcf6048c56224b
- **34.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:692; refs: 6c88758fa76241eabb1a29469dde472d
- **34.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:696; refs: df4bbe947cad463aa8ca84343a10a53b
- **35.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:700; refs: c0ae8084fd094d0ebdfd6f7ef0d87e3a
- **35.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:700; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 4c15684037044347bf813a338ef5177a
- **35.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:704; refs: 5c7ff2417ad74d6da1c768ba525af0f0
- **35.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:708; refs: 2a8af61251824423b7c66a6124f8cb6d
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: c88e1e46cb9e42f6b4b546a567c47ac0
- **35.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:712; refs: 8b66164d69a647ada5171130e2e5f862
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e5f53dbae032493eac1f239b5b14b25c
- **35.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:716; refs: b6c1bc6280f8461fb10497877db081e5
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 388318bfe2d34f4491e272f906136d9a
- **36.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:720; refs: a79325dae573476ba7b4dc4a8234da4a
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9ea0713db92e4c8dae4e654bf5da825c
- **36.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:724; refs: 70253c0ae8b0480e9789c8653fa4365f
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: ac3c68acb7a64b16b464e1c7f714440e
- **36.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:728; refs: f6569f4b16a34bd09440119ae45beeed
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: e0268f6ccc4948eaa322247e3c5c79f0
- **36.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:732; refs: c005b57f941b44fdb8b75b54e6cbf78e
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: c28ae11168d94e058e26ea624099f9a2
- **36.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:736; refs: fec3a6631ea84010b368b03d24fc38c9
- **36.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:736; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: bbe823bd10e347878846bb6e4a617d7f
- **37.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:740; refs: 560ab8659d94492591c4507e3791dde9
- **37.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:740; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 67c0eab9416e42bda7b9799a0242d9c5
- **37.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:744; refs: 1c9d0a2ad8144d5c8457efa31d4e910e
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: aba7abd7673941a4a80dcd304ca77db9
- **37.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:748; refs: a2326e05376344d8b48a5fb1476ae5ad
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: b3a2aabfc5754373b2ff6889784f43a5
- **37.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:752; refs: 9638483bf93041fa9d5fdbc423dadba5
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7ab4d9d823034f4983f75069f64e17d6
- **37.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:756; refs: 7c018713db5c49e1b0500a5e55eb9a0b
- **37.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:756; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4f4f62afb8664eb28f5f391a2219edec
- **38.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:760; refs: b577e1ef80ef4fcfa430b8f2ec5bb4b3
- **38.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:764; refs: 94060daecd7a40c090baac4c7ab2113c
- **38.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:764; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: cb73d91cc66740e89707c3fdb73b4cdf
- **38.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:768; refs: fc6dafefaf2f4dbebd9ff7256c5c7f23
- **38.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:768; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: dfd267b816354f5fa1b995e9d5c4f484
- **38.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:772; refs: 0e215f6f41e245ecbe5acb11c4802030
- **38.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:772; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: d4a373062e724e04ade39037ccd4ff37
- **38.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:776; refs: 207cecc4fe164a858e6bec89f5f154b1
- **39.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:780; refs: aa69c55a059f474a85a258dcb5bf9c4d
- **39.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:780; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 667038de74db41fe862a5559b9cea867
- **39.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:784; refs: eff7762e18564e7ea68fd72b85d2a19d
- **39.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:784; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b0cf20eb0ed2467d982262d3b2f46037
- **39.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:788; repeated 2 times through 45.6s; refs: d46d8d19b92e479daf972d601e620d51, b34b81ece94648b7b6d9007738ee8559
- **39.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:788; refs: b4b03cbf2f8c468ead8578f00b838269
- **39.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:788; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 3193a9081b3f44b2b6cfa76f5bc74a5a
- **39.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:792; expected_effect="produce the documented effect of ArrowUp"; repeated 24 times through 44.2s; refs: 1f47e12489d7416ea8bebb2443dde1f5, 55bc92c75f0747aca151e424459179f9, 72b4389e6a5b4312a394469937485ebd, +21 trace refs
- **39.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:792; refs: 82c1a66497e34bd8bf24b447a000a3ca
- **39.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:792; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 6b9890c8c9114cec9e7f51ebebc6bf5a
- **39.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:796; state="success"; refs: cfea70c792c54bf99d5bbf7c0bc8cca0
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:796; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 634ebbe6d16348148c3a70e47a15e052
- **39.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:796; refs: 1aed9886d6064925a3f436d7a7f15819
- **39.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:796; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: a8e66c70b4bb4b95840909d0846358a6
- **40.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: b3689619594942fd88f72d5adaa5e556
- **40.00s | G2** Lifecycle success; obs=gga-1:blarglike:800; state="success"; refs: 889d6aefd5b74b3bbc9be5966427e1a3
- **40.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:800; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 40.8s; refs: 7fab741fa8de47738a0c5bda19dba123, a3347d11ec9743c686075344b98991d1, ce80be1ab8f3494a8fa70cda57d5b3eb, +2 trace refs
- **40.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:800; refs: c53979e0615b4d469e43f9c949e2f35a
- **40.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:800; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 69864ff7644046d295582bcadecdde71
- **40.20s | G2** Lifecycle success; obs=gga-1:blarglike:804; state="success"; refs: e27527693ab34767972faba77f9cfa03
- **40.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:804; refs: 0f700d76223145bdb53aa43592b81e6e
- **40.40s | G2** Lifecycle success; obs=gga-1:blarglike:808; state="success"; refs: 89ea5afa45604e729650743032a9d871
- **40.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:808; refs: 5aa787a3660946e39e9a30343981ce8e
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f240daebc6ef47dc94dc3e871b21cfc8
- **40.60s | G2** Lifecycle success; obs=gga-1:blarglike:812; state="success"; repeated 2 times through 40.8s; refs: ae6930941e9c4f2db199d85039b36919, 066e8c422a76482cb00490122b5c2824
- **40.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:812; refs: db8a49e6c9934fed81f4d932c960fe26
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f11680a8d63340ed8a2c4f040c4b7793
- **40.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:816; refs: b64e7f41f82d41efb8a1eb4e13703995
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9ecc9998d686491f984f397bf1bc0725
- **41.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:820; state="uncertain"; refs: 38924f178e09456fa832b477398561ec
- **41.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:820; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 44.0s; refs: 86358e9d9fa44e8f9990a347030520a6, fe6781e654044468b4a738f8875c3c9d, bf8d7c6f1e4a478a826b2649b601442b, +13 trace refs
- **41.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:820; refs: ed8e28bc93b34e0da177a88ee7c5977b
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dcda2bd025dc49b697ff8a9ddd9c1636
- **41.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 471fc3980acf46a79903e086e811a1dd
- **41.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:824; state="uncertain"; refs: a51b6badb0b2406fbb2e2573c0df240e
- **41.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:824; refs: a09de3da541e40ea9fe82a0bcfdb1ac4
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f44c456303354f14bade2163fc763407
- **41.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:828; state="uncertain"; refs: 083ff6c81d854f8c9d753cf5821f8678
- **41.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:828; refs: 3805ea4a58314c0f883f3979307f2ee8
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 15132b79d502429ca8b2c6e4f12a96e0
- **41.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:832; state="uncertain"; refs: 6c72306617b84a58a810c91304a40716
- **41.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:832; refs: 38184964ff1046668d6be284571daf77
- **41.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:832; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 75d8ec1f5c4c4819b6a31360a58b942f
- **41.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:836; state="uncertain"; refs: d0f9274df2864f9cadfeb1857ddbcc20
- **41.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:836; refs: 3043a43a55304afebb8f9364de3f6daa
- **41.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:836; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 2f66c21aee9b456e8b87daca3c6631ff
- **42.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:840; state="uncertain"; refs: 136b339fe0684a73b9f39f234b4087dd
- **42.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:840; refs: e671d1c156ea4bfb9d84ba0714efce8a
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 52058beac2904e80836b11d15372b96c
- **42.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:844; state="uncertain"; refs: e1576aadb5d14df4ad7a8030711932de
- **42.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:844; refs: 5383f07992f9460fbc087a91851e4e41
- **42.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:844; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6394fbebcf9f4239bf9060f687627c54
- **42.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:848; state="uncertain"; repeated 16 times through 45.4s; refs: 5b4bb32277c74e50b2cca84ffe1a2d01, 6af197738e594fd4be5b3f8bd5eb57ab, fa6a408017884b4385cb4811ee5dc471, +13 trace refs
- **42.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:848; refs: 3c336fa22e9841a2a4234a0231d358d1
- **42.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:848; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c3158dec65e4407398f6a46b11daeeb4
- **42.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:852; refs: 69ed07446c3c403ba50269aef7bb6c0f
- **42.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 76b75d8a17594966bdc5e364aea2023a
- **42.63s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4545089650834682934edb2b4d5de919
- **42.63s | G2** Entity state changed: resource appeared; state="appeared"; refs: b9a0c6b718264e02adfcbbbfae2fa38f
- **42.63s | G2** Entity state changed: resource appeared; state="appeared"; refs: 603a9531b0f34b17a7333353abdbd3bb
- **42.63s | G2** Entity state changed: resource missing; state="missing"; refs: 44cf70cc2a084368aabc4ad348dc5c4f
- **42.63s | G2** Entity state changed: resource missing; state="missing"; refs: 3b829010fd4c4803bdfb50713882ecd1
- **42.63s | G2** Entity state changed: resource missing; state="missing"; refs: c329d77dabc641a0afd9063346ea0cfe
- **42.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:856; refs: 9419891cf686469aae31a56c5a1a08ea
- **42.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:856; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ecf56f50f26c4914906a65f49c41d1e2
- **43.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:860; refs: 29c78609e7044364a471041385ab32f4
- **43.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:860; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b545e0c38ba04d7da29c9d8097e7d6be
- **43.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:864; refs: 034a3a78dba2451a8614cdc13d02249d
- **43.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:864; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cf4d7298162f4c57a13140cd76105227
- **43.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:868; refs: f2db6d3fbb89466288d96c148e1d2bbe
- **43.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:868; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ce64734b9ea54c20be4babbad8c0eca4
- **43.45s | G2** Entity state changed: resource moved; state="moved"; refs: c711e17269474500b729eba02fd10ccd
- **43.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:872; refs: 21140660ea344d8590616dc47c8c1c12
- **43.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:872; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 04ae64fca2db41aeb2b35caf0514ed72
- **43.71s | G2** Entity state changed: player appeared; state="appeared"; refs: 9eb33cedccdf451ea67816f6e22523a9
- **43.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:876; refs: 1ef82f7087854f93bd1da45755124858
- **43.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:876; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c67258aac7074e5f892852a9f7d9b241
- **44.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:880; refs: 523cfb48a0de4d7c932a95e115577476
- **44.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:880; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3c2e8b8d20d24514a4f12d306c561cd4
- **44.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:884; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 24 times through 48.8s; refs: 193a11ced6054a55a77ac0d0d9f4ef10, 61853a3d91d948f1ad3a90f9bd60eb70, ec64dbd063464e18a48fa98bdebe407b, +21 trace refs
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:884; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 49.6s; refs: 88740e81d719424f9144d7377e8517ad, 845575a1c0f14629a30cc35e1fa26831, ae7245d403064033bf7c635ff20ec64b, +25 trace refs
- **44.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:884; refs: 50ae3877322b43ea89e21aabc3e33adc
- **44.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 56faa15cad204531a22c78fd7165c806
- **44.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:888; refs: 1259b3a411b449fc9a5361e029a2c13a
- **44.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:888; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d70f7aff19cc44d592fb3d0dc33fd142
- **44.60s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:892; reason="lifecycle_state_not_applicable:uncertain"; refs: 540d5078b59641b7b2857e1c2a5820e8
- **44.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:892; reason="lifecycle_state_not_applicable:uncertain"; refs: 81991b6c712a45cfa30a9ab982b0ce1d
- **44.60s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:892; reason="lifecycle_state_not_applicable:uncertain"; refs: 4426a02b7ad04f96a869fd0e1e84d778
- **44.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:892; reason="lifecycle_state_not_applicable:uncertain"; refs: 8572017a249247678a67f990fdb14d23
- **44.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:892; expected_effect="produce the documented effect of ArrowRight"; repeated 11 times through 48.6s; refs: a8ce219f43b0423b9bd2b6ffa6bb39c7, 1019bd4cc0db4e64bae99c85e0b711c1, d12f9d7f653f498a997b64cfaa73b725, +8 trace refs
- **44.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:892; refs: 8d7a9108415a468b851a46243b9d39b0
- **44.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:892; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e137f81eefd847b397407e6385e0f317
- **44.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:896; refs: 27e999ef597c4006a3db673ac18436fc
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6291349f93c34f8bb76711c0264483bc
- **44.80s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 45.34429114998784s; refs: 2f77b37b1ddf4132b5b19b42a43d062e, e340868af804403cb79fdab2399000df
- **44.80s | G2** Entity state changed: resource moved; state="moved"; refs: f8d0f72bb2254a188eb9e1bc40694cb9
- **45.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:900; refs: 2294a8010b534b199d73df85b69ca263
- **45.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:900; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 974c7323510b4bafbc56f52335a1dc63
- **45.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:904; refs: 25f37c8ece1549b294ded5d09843afaf
- **45.34s | G2** Entity state changed: resource moved; state="moved"; refs: 66a9cae7c1ca4e8585480b15f1529d8d
- **45.34s | G2** Entity state changed: resource moved; state="moved"; refs: be689b385e8a4357bfadd666e6d98966
- **45.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:908; refs: 67430847c50249aa8f9eaa2edf28f824
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 480be6707d18483da21a39816ca940e1
- **45.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:912; state="active"; refs: caa6b2aa28c54c639d63e14e4346666f
- **45.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:912; refs: eaae0af17ef4467f8d5247f3207080fc
- **45.64s | G2** Entity state changed: resource appeared; state="appeared"; refs: e595080685c349d8b8824b6dd097a9ed
- **45.64s | G2** Entity state changed: resource missing; state="missing"; refs: 9992e52b321b4ddc9ec1ccd4a20e3a8e
- **45.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:916; refs: 800ac1aba18948bbabee3186de8f491c
- **46.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:916; valid=true; value=28.0; refs: 866fe309159a4f0eb3d6baf0bc70533e
- **46.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:916; reason="extraction unavailable or outside expected range"; valid=false; refs: 2b2b5d6838d845e292a4cab27c5282a9
- **46.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:916; reason="extraction unavailable or outside expected range"; valid=false; refs: 75c54cb730dd4abf8252d82d11b3a8a0
- **46.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:916; reason="extraction unavailable or outside expected range"; valid=false; refs: d6be9a0628bd41189d5641badc1e4d0a
- **46.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:916; reward=0.0; refs: cf6d5cc4e9d146a08914cee5dd763a2d
- **46.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:916; reward=0.0; refs: ba75114f33944579a20b9a94c997b1cb
- **46.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:916; reward=0.0; refs: d200257b0683492789832da1517b0282
- **46.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:920; refs: 57f1aabd690042638224f796d0151f04
- **46.17s | G2** Entity state changed: resource moved; state="moved"; refs: e576aaf722d54e8ca31c8ea04f85f405
- **46.17s | G2** Entity state changed: resource moved; state="moved"; refs: 1bbb46d8f9cb4d569b26bdd4d28bb95e
- **46.17s | G2** Entity state changed: resource moved; state="moved"; refs: 26bbd4d63bf84d32aab60debb0b430a2
- **46.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:920; valid=true; value=27.0; refs: 41253a92c9174782aaee80aed45d9c4a
- **46.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:920; reason="extraction unavailable or outside expected range"; valid=false; refs: 690209e361524d44b6f4f67d8017a628
- **46.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:920; reason="extraction unavailable or outside expected range"; valid=false; refs: abfb94fc5dd64b80b117f28bdec71de7
- **46.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:920; reason="extraction unavailable or outside expected range"; valid=false; refs: 751453c08d1a418280a9a19cd6b227a3
- **46.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:920; reward=0.0; refs: a7b40ade9db14767b84350adefeac7f8
- **46.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:920; reward=0.0; refs: efbc737e3036494e8d6654dc2f0f1a1c
- **46.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:920; reward=0.0; refs: 40a96de7b6194b17956ef440cf264d8b
- **46.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:920; reward=0.0; refs: 97163250cc1543d5b75f58a8001d87cf
- **46.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:924; refs: 1c7b12b177e74498924120ed95aa532f
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 825fb466c6654bb0a43c1980e1b77011
- **46.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:924; valid=true; value=26.0; refs: 6c7468424f28489a817be9f19c407c56
- **46.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:924; reason="extraction unavailable or outside expected range"; valid=false; refs: aafef107ffb64b9d9342aeb87e3933b1
- **46.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:924; reason="extraction unavailable or outside expected range"; valid=false; refs: 11a7ff8921cd4546ab7e5728585be92e
- **46.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:924; reason="extraction unavailable or outside expected range"; valid=false; refs: b874e13a52e04e789c3cc16f5aa013ae
- **46.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:924; reward=0.0; refs: d923b3fa2f6d41b6a944afd4b21a2285
- **46.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:924; reward=0.0; refs: 3d50fe9ca5c84f1f9f2e16f2b9f8decd
- **46.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:924; reward=0.0; refs: ecf385bc724d40f390aabfb44ff06840
- **46.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:924; reward=0.0; refs: f64cdbadd5cc4cd198a4cd9c0e9b1702
- **46.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:928; refs: 41f63543a9074a61971c5fd8e6d41dea
- **46.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:928; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 84140302fd3547ce9d8ab2a0cc503780
- **46.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:928; valid=true; value=25.0; refs: 8ef033f2c31f4423bc22416faff1f7f9
- **46.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:928; reason="extraction unavailable or outside expected range"; valid=false; refs: d97f11c9e7a94513b74e09d13f59d6a1
- **46.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:928; reason="extraction unavailable or outside expected range"; valid=false; refs: b497771cc95744fbaafcde2a561b52ee
- **46.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:928; reason="extraction unavailable or outside expected range"; valid=false; refs: c980356015a344af94bb05a069e01576
- **46.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:928; reward=0.0; refs: b6a3549e93b647e4995832a332a9f4a3
- **46.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:928; reward=0.0; refs: 0a6fd671278a41a5b090c092b3360574
- **46.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:928; reward=0.0; refs: 0945d458b5694fb1817e9b791b9bda3e
- **46.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:928; reward=0.0; refs: 1ee1b6d1987c47098766b7c7ca5aa8c9
- **46.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:932; refs: f2220e04d6854b91a7d057dfe297611d
- **46.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:932; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 11e10d18fa894a3b9c86c8e9e0378e7e
- **46.74s | G2** Entity state changed: resource moved; state="moved"; refs: 2313dde31cf542de91652b0109020495
- **46.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:932; valid=true; value=24.0; refs: 0253d6aa764e4bae9a9257aa5fa0846d
- **46.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:932; reason="extraction unavailable or outside expected range"; valid=false; refs: 5eaa5c0da1894e36a3b4d695b89e7eb7
- **46.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:932; reason="extraction unavailable or outside expected range"; valid=false; refs: f6f71a05b3a349cb8acdec6938d4447d
- **46.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:932; reason="extraction unavailable or outside expected range"; valid=false; refs: 7756f73cb0f64b60824932b060bf8241
- **46.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:932; reward=0.0; refs: 9527cf2e7e144af7b8174bc559a5f2f6
- **46.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:932; reward=0.0; refs: eec432d4c53a40cbbf7c6115a2b2907a
- **46.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:932; reward=0.0; refs: 9c3c7bf0fbf545628d076a2ae862365e
- **46.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:932; reward=0.0; refs: d4872ce718ae4f00a36a35c03674ab74
- **46.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:936; refs: f77098b7c79a45fca9bd5361d3c89e5e
- **46.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:936; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 582c4c863b3a4c03a1ae2aa064be9f61
- **47.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:936; valid=true; value=23.0; refs: 444558d7a3714fe5bd9e67f1d145e5fb
- **47.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:936; reason="extraction unavailable or outside expected range"; valid=false; refs: 4126baf4eaa24cfa866eb418f4a84b79
- **47.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:936; reason="extraction unavailable or outside expected range"; valid=false; refs: 9122a23ace5c41d0ace5c98fc4f7ae76
- **47.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:936; reason="extraction unavailable or outside expected range"; valid=false; refs: ab5feeef65494dd3a692b48682961da9
- **47.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:936; reward=0.0; refs: 31921ed2cd63486da99cd0fcb03f4c7d
- **47.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:936; reward=0.0; refs: de2cf2966bb1438c8fe4c20c68f7ed79
- **47.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:936; reward=0.0; refs: 0b981583425d4374a2cf6c008ed31593
- **47.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:936; reward=0.0; refs: 9d546d4197084af2be4cb0a8cc5e61f3
- **47.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:940; refs: 1c25f55705fa414e9a5b582aa32d6b61
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5e9d7d5fc38e405b99ef31ed9e124a36
- **47.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:940; valid=true; value=22.0; refs: eca1bae4c33b44e7b8a711580376e05f
- **47.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:940; reason="extraction unavailable or outside expected range"; valid=false; refs: bc02c4a0f8254e72a025f5b8ec678dc3
- **47.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:940; reason="extraction unavailable or outside expected range"; valid=false; refs: 73026b0923874930b22828671051beff
- **47.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:940; reason="extraction unavailable or outside expected range"; valid=false; refs: 7ce1deba54564381904abb75071da318
- **47.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:940; reward=0.0; refs: 3862ed040ce4474c9b87c187b985c164
- **47.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:940; reward=0.0; refs: d19bc24840f44021847ea4e5acd0249d
- **47.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:940; reward=0.0; refs: b2e9183af2224113b3783c929a3394ec
- **47.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:940; reward=0.0; refs: b9ce36212354424e858f36ade8e4d8c6
- **47.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:944; refs: c50ab7bf776f417bb41d19b973b04ac4
- **47.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:944; valid=true; value=21.0; refs: ee7f28b77c944ae5924ac526412db055
- **47.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:944; reason="extraction unavailable or outside expected range"; valid=false; refs: 04d012b7f57d42a4869de85492e8853b
- **47.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:944; reason="extraction unavailable or outside expected range"; valid=false; refs: 5b67d176b82349b4af031677794b3260
- **47.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:944; reason="extraction unavailable or outside expected range"; valid=false; refs: 1924f66ddda844daa8a8c4b0cd1e1b7f
- **47.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:944; reward=0.0; refs: 60c47e2e5f5840daabb77dfbdca7c223
- **47.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:944; reward=0.0; refs: ee6de0f263094710a3f2f46fdc0c4aed
- **47.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:944; reward=0.0; refs: 73fde7aed481410caf9db329b8ab1db6
- **47.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:944; reward=0.0; refs: 471aeb2228b0429a8e3f9f21c87c9501
- **47.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:948; refs: 77364579452348c69ccc0971079ca03f
- **47.55s | G2** Entity state changed: resource moved; state="moved"; refs: 4a6460f89e614aaeb6e24b1e9916901c
- **47.55s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 70df9e48f67c4adfad3355d992b3d93c
- **47.55s | G2** Entity state changed: resource moved; state="moved"; refs: 376f964c01014d8db7a4d0aa02eb2474
- **47.55s | G2** Entity state changed: resource missing; state="missing"; refs: d358da27ce36498395fd22c9a66a9367
- **47.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:948; valid=true; value=20.0; refs: 3ea2d989ba3c426286d2d7e16862444f
- **47.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:948; reason="extraction unavailable or outside expected range"; valid=false; refs: 839948229b3d4576a1aa2132a4647974
- **47.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:948; reason="extraction unavailable or outside expected range"; valid=false; refs: 2c3ed571c4e34bf6b2a5cd222ec8976d
- **47.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:948; reason="extraction unavailable or outside expected range"; valid=false; refs: eac8730137fb4a449265cd6f9f6ca2bd
- **47.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:948; reward=0.0; refs: 392e7e0f479b4938990475f09efdd091
- **47.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:948; reward=0.0; refs: c401df3ea7934aef98a12da20e2b1d29
- **47.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:948; reward=0.0; refs: a399e874a01b4e458061923931673e56
- **47.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:948; reward=0.0; refs: cc6563a298dd46b4bac5de0587571c4a
- **47.60s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:952; refs: 80641a0920034024b1308a8eab5a6e45
- **47.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:952; refs: 693052ec0c604ba5ae025f2cf99eda7f
- **47.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:952; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e7cd43115cc2425c83f8c054f5ada131
- **47.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:952; valid=true; value=19.0; refs: 268ab624f83d417885db79fd6de8eb0f
- **47.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:952; reason="extraction unavailable or outside expected range"; valid=false; refs: 777bb83e13664bd997bc4f378bc27941
- **47.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:952; reason="extraction unavailable or outside expected range"; valid=false; refs: c49ec2fffbac4929a41fe89a1d4c5b45
- **47.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:952; reason="extraction unavailable or outside expected range"; valid=false; refs: 709c9bdbb5464c84b2dc6635c1b29c4c
- **47.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:952; reward=0.0; refs: ab82e49273954a228002f372bbe7f59d
- **47.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:952; reward=0.0; refs: ef73cb20696046aa8c8157be28a2ef62
- **47.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:952; reward=0.0; refs: e67d299983e54d678063c1b08cdc8656
- **47.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:952; reward=0.0; refs: 6035cb1a78a143bfb4a4e234cdf799ef
- **47.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:956; refs: a7c99c5851ac4cc9a45cd6fe24ac64cd
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a5f51cdf863346beb86b66caa980fec1
- **47.82s | G2** Entity state changed: resource moved; state="moved"; refs: c4362838a79b4bca805cd74eac744b12
- **47.82s | G2** Entity state changed: resource moved; state="moved"; refs: 4b883f317f8740a8bd84bd4d51aecb32
- **48.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:956; valid=true; value=18.0; refs: 035c2dcf0c66478a8789b4996049623f
- **48.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:956; reason="extraction unavailable or outside expected range"; valid=false; refs: 525c0d0d18824d3199f939601636f903
- **48.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:956; reason="extraction unavailable or outside expected range"; valid=false; refs: 6a63ff06b0fa4dd08e1aa24d35053a7d
- **48.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:956; reason="extraction unavailable or outside expected range"; valid=false; refs: bdaa26074aaa4816bb180d4e6ce416ae
- **48.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:956; reward=0.0; refs: 9c73dbfea3c746b292ef7fe78f936a6a
- **48.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:956; reward=0.0; refs: f6c83e18b1ea4459b6d0dd23e53043c4
- **48.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:956; reward=0.0; refs: 66febfac1dc64bfa9e25baee7bf273e8
- **48.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:956; reward=0.0; refs: 4ca9c48c99384c718ebd376f8cc1a943
- **48.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:960; refs: 6a134bf9ea5e4365849560765684cdaa
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2eac6471b1574562a28a1d6afc440b2c
- **48.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:960; valid=true; value=17.0; refs: a4980b2cd81944b895df1a03f3185a4f
- **48.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:960; reason="extraction unavailable or outside expected range"; valid=false; refs: b4894bfa3cc84fe9921b44bddd93b93e
- **48.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:960; reason="extraction unavailable or outside expected range"; valid=false; refs: b482a4e271b34881aa50c5170598a8f7
- **48.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:960; reason="extraction unavailable or outside expected range"; valid=false; refs: 571c529369e24e32ac702eb56e9e02fb
- **48.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:960; reward=0.0; refs: b3d492074bd44cc3bffef723e59dfa1c
- **48.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:960; reward=0.0; refs: 25bfc7f779864d538320126ab17bff65
- **48.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:960; reward=0.0; refs: 5898f843b4fc4d81b0779d4761d206e4
- **48.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:960; reward=0.0; refs: 7cbd698036fd4dea95971fe7905e17a9
- **48.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:964; refs: 1f1eac20aebb43ccbb0509bd6a0b2007
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 96207fd5201f445da9fddad9ddc73ea4
- **48.38s | G2** Entity state changed: resource moved; state="moved"; refs: bbae4e93de034869a7a74c40ab12a5d5
- **48.38s | G2** Entity state changed: resource moved; state="moved"; refs: 14698a11f5db4e7288cbd6ffb106063f
- **48.38s | G2** Entity state changed: resource moved; state="moved"; refs: 08f4f45e495e4f09b6f6ec28de67005b
- **48.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:964; valid=true; value=16.0; refs: b0d633aa700041d4aec25a1033a80e30
- **48.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:964; reason="extraction unavailable or outside expected range"; valid=false; refs: 913231b3885e44e186042a80fc672997
- **48.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:964; reason="extraction unavailable or outside expected range"; valid=false; refs: 0617bd17311d41319517c88e06d2ca47
- **48.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:964; reason="extraction unavailable or outside expected range"; valid=false; refs: cd4f90903e4b4951807cb812ed6a668f
- **48.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:964; reward=0.0; refs: 6c04b2dc25e2437191a3ecafc9d558e4
- **48.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:964; reward=0.0; refs: bc4589f514dc4fc0b7165f60bafa8813
- **48.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:964; reward=0.0; refs: 8a45424e96bd447e8c988d952cad1067
- **48.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:964; reward=0.0; refs: 91310e190cb1429f81fc0eebcefd5149
- **48.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:968; refs: 8faf3a3e3b74400482ee93753133cbfe
- **48.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:968; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 66e492fa421a45e7875dde3c4aa677bc
- **48.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:968; valid=true; value=15.0; refs: 4887068bc5c742c784bb6d7bfd535233
- **48.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:968; reason="extraction unavailable or outside expected range"; valid=false; refs: bd8d5e994d7644149e5eb94fde9e9795
- **48.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:968; reason="extraction unavailable or outside expected range"; valid=false; refs: fae141a21077407eb9eec9fc6fd9c063
- **48.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:968; reason="extraction unavailable or outside expected range"; valid=false; refs: a40dd20b0cac4b42bd2904a326a8ee99
- **48.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:968; reward=0.0; refs: fd81485b60e94cb4bb472e13e27338e6
- **48.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:968; reward=0.0; refs: 35a555e7a7aa49b3a19131af2dee50f8
- **48.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:968; reward=0.0; refs: fa013bc995b04cd6a5b284d51ccc9a1e
- **48.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:968; reward=0.0; refs: 3ed0a4bd422f4f26a7c3792c30770a9c
- **48.60s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:972; refs: 37d4639a21a8430f9d399242dc4fd103
- **48.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:972; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: aa66a1b9d98f45768e263f9d19170809
- **48.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:972; valid=true; value=14.0; refs: a8ca905c93b846d598535e1ca3054624
- **48.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:972; reason="extraction unavailable or outside expected range"; valid=false; refs: aebd45f207b54c35af7481e9f83acb48
- **48.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:972; reason="extraction unavailable or outside expected range"; valid=false; refs: 4345c4a6a630498bb876fc077aac1a94
- **48.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:972; reason="extraction unavailable or outside expected range"; valid=false; refs: 5c408a21fe01457282ab51227076fb56
- **48.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:972; reward=0.0; refs: f74acff9b22742f28a9b8aef657ad730
- **48.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:972; reward=0.0; refs: 60e1e804c395494cbf90cae36f9d211f
- **48.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:972; reward=0.0; refs: dd22ad49306949adba8e00afce2edc96
- **48.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:972; reward=0.0; refs: b30736db4c454b148e5ab5969cd4ff5b
- **48.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:976; refs: cbb2192cb993454fa6d1070e2efe4385
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 09ef1df7657a4dd584d2bb6536ca0b48
- **49.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:976; valid=true; value=13.0; refs: 31646bcb64eb4b72bf5ae480bd6aadfa
- **49.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:976; reason="extraction unavailable or outside expected range"; valid=false; refs: 37daf90dd73249e08dd9d382890f850c
- **49.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:976; reason="extraction unavailable or outside expected range"; valid=false; refs: 29eeae365af94aa799a2d2a3981a65a3
- **49.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:976; reason="extraction unavailable or outside expected range"; valid=false; refs: cb08e0f6ca8d4b91bc1eee95649e9406
- **49.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:976; reward=0.0; refs: e0800b9a67ad4cdd9e616526dc156bc5
- **49.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:976; reward=0.0; refs: 66ff03a7577c4240acac996841ab0772
- **49.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:976; reward=0.0; refs: 87d3ad0008ff46fb9075b96effa73f43
- **49.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:976; reward=0.0; refs: 6f37146692874a348b4065917f57c46a
- **49.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:980; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 49.6s; refs: ab5751fb91d044d89aa046d403f9ad56, cc2f242efd984db1862bbd227f381d8c, b9be0413e3df49d6945e8481531989dc, +1 trace refs
- **49.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:980; expected_effect="produce the documented effect of ArrowRight"; refs: c982cefd8fc347b2a2c1b615cf64567d
- **49.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:980; refs: 6085639f1b7b477f8be981870dc2580c
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: a51ca6927009446ca7787e28318c02d3
- **49.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:980; valid=true; value=12.0; refs: 5d52d54acafa4e0fa2baae7b0f732068
- **49.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: a4f64ac06eee4541a848a8c259536c63
- **49.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: 44bda33e373f48a698af7c6e0619ff45
- **49.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: ef219aed70bd4a03afb530df839d2c94
- **49.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:980; reward=0.0; refs: 6aec30c101154b65b1bce33b2e35f097
- **49.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:980; reward=0.0; refs: 4065f3b1b08f4f7a88c97b739000b76b
- **49.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:980; reward=0.0; refs: 78be6782c3ca45359c6ffb0a18d57c87
- **49.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:980; reward=0.0; refs: 500f8f6f839c4dd1946547b94ce1f7f9
- **49.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:984; refs: 14c3459370b2439bbe9a846b48a2de15
- **49.23s | G2** Entity state changed: resource moved; state="moved"; refs: 5fa4206758984716af102a18b93b076f
- **49.23s | G2** Entity state changed: resource moved; state="moved"; refs: fc6a12e772004a6383e0b52a060d2815
- **49.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:984; valid=true; value=11.0; refs: 7b91f99c3df54c1cb98e85434843e561
- **49.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: e5addffbeb2645e5b034d84f3c768b02
- **49.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: 59a5c6ddc39941e9aa71d1eec42d4b44
- **49.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: f50a652b983a4343b5d618ba580f7417
- **49.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:984; reward=0.0; refs: 9d623509489d40f9981a436b409f7111
- **49.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:984; reward=0.0; refs: 8e0aba3346884173875378ba09fb59ea
- **49.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:984; reward=0.0; refs: a73d1c93eca645d391c059c63877becc
- **49.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:984; reward=0.0; refs: 0a782f19e4b64d8baf767336d6defc8c
- **49.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:988; expected_effect="produce the documented effect of ArrowRight"; refs: 20ee828d46f745aab973ca08bcc109c7
- **49.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:988; repeated 2 times through 51.4s; refs: f1a31e278d4f4265b904ec0a968593a3, 4ccb450172e34602b92b57d485ddb314
- **49.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:988; refs: 62f9ca67f9e74b0b80412f4361e8ee84
- **49.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:988; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 506f3cc7c6284db8b3b2a036c61776a2
- **49.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:988; valid=true; value=10.0; refs: 6bae18be336d4e88a92ea524e6298c93
- **49.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:988; reason="extraction unavailable or outside expected range"; valid=false; refs: 92428df41fed40e9a8714827ee0ee424
- **49.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:988; reason="extraction unavailable or outside expected range"; valid=false; refs: 1a295654b19343aa9ac604aa31bcfaae
- **49.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:988; reason="extraction unavailable or outside expected range"; valid=false; refs: 8dc6adeadd6c4d9b81b8a61a9c5cd9e1
- **49.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:988; reward=0.0; refs: d18f14a57cde4c5981ab3fdf81f34fe4
- **49.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:988; reward=0.0; refs: f40a8235af034bc8b91fcd3c2fbf7009
- **49.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:988; reward=0.0; refs: e5716478371345cabfef1e37f56bd4cc
- **49.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:988; reward=0.0; refs: 7e84200e730647a4ab61552ca51aef74
- **49.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:992; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 49.8s; refs: 3e3f30f9c661491e82c18068a5c3479f, ef62c91840d745e4bd905e02d64084f9
- **49.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:992; refs: b5d1a818364f4c6f99b5b9d5d02a140e
- **49.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:992; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 8d94a201ec4d441f9673d91f5f248213
- **49.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:992; valid=true; value=2.0; refs: 2656f06ffacd48478dcfd7198f132fd9
- **49.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:992; valid=true; value=1.0; refs: 17bf5e73e79b480081da875988c5371f
- **49.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:992; reason="extraction unavailable or outside expected range"; valid=false; refs: e9eca83ea4cb48a8bbfe6649cb954664
- **49.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:992; reason="extraction unavailable or outside expected range"; valid=false; refs: a9e3217723e94bc3ba7d2538ded46103
- **49.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:992; reward=0.0; refs: 3f47943195064f4aa904901c544983e5
- **49.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:992; reward=0.0; refs: 395c4cb3fa66413484bfe5c912100a18
- **49.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:992; reward=0.0; refs: d42add9ceeb34774bd0d01aa1e4c7a04
- **49.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:996; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 26 times through 54.8s; refs: 671599a3761a49b3a0559bb8eb5e2230, 15b2727ebedf4ef69df276165335bf0c, 4a8ead9527ba44e8a0dc44bd4bc0009f, +23 trace refs
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:996; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 51.6s; refs: e367a8318f2d4ca58388cc23218aeeac, 03da40454e1a4816842570def24d9536, 6ea5b89e050b414a90201e5d3bdee0a2, +7 trace refs
- **49.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:996; refs: f27d4af20e9a4f798e053836c36c0207
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e8a1f3166aff4e1d8fbcdeba9b231eb2
- **50.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 284a5ee9acc04dfea3aa8213ebd20b60
- **50.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:996; valid=true; value=8.0; refs: 2a13a083cff143d393cdf0b38338681d
- **50.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:996; valid=true; value=1.0; refs: 99607782de0941d2b645275c6622fe1c
- **50.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:996; reason="extraction unavailable or outside expected range"; valid=false; refs: adc957ccc90544b8983e9b2d84d51f6f
- **50.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:996; reason="extraction unavailable or outside expected range"; valid=false; refs: 82b578fac5b342fa80eca36c4333171e
- **50.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:996; reward=0.0; refs: 2a7aef5c6a8e4e24bfdd41c46ef72cc4
- **50.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:996; reward=0.0; refs: bad1c09e3e40460db0cad2410f25d51d
- **50.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:996; reward=0.0; refs: 8beaaa3375984fe6b10b6f017d6d2813
- **50.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1000; refs: dbc2b6a1ac154cfb95e7d04ca221d166
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 91ad924902dc44a58c250599d6bf7e2a
- **50.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1000; valid=true; value=7.0; refs: 488d42825cd646d4852a86c784f87dd2
- **50.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1000; valid=true; value=1.0; refs: 4597c6cc498a4fe893aee143bb8ab021
- **50.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: 1f442e7118f140a4968aab2e1f519a61
- **50.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: 8e3cf93b04e741bbbb7b155a587596f6
- **50.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1000; reward=0.0; refs: 994f9633e529484fa154c38823d186bc
- **50.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1000; reward=0.0; refs: dd76b3b9b34849dbb1be4f0890441866
- **50.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1000; reward=0.0; refs: e796dd540605495dae28224ee66ebfeb
- **50.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1004; expected_effect="produce the documented effect of ArrowLeft"; repeated 5 times through 51.8s; refs: ad59e9ebd14f438c9503f5f0d6c33ad3, 2ad57f3b70ae428db6c8d3d4bffe803d, ebaca0f6b5404157a494c70075a5798b, +2 trace refs
- **50.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1004; refs: 37041726253f427a810b18a84d244cd7
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 5a3b08f4b9ca4f88a423da42c212075d
- **50.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1004; valid=true; value=6.0; refs: d6a7685d5efc421c81f181b166bbc9d8
- **50.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1004; valid=true; value=1.0; refs: 3d6c01321a324c42b1988b9a174c2e04
- **50.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: 9b92e22a7d0248cf98fcf1375e8c37ef
- **50.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: 869fb9c6741e423cbe226e32d03f2741
- **50.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1004; reward=0.0; refs: 025a6fc754e946548233fb1b904fd053
- **50.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1004; reward=0.0; refs: 0589000b1a824a69920b436ee2a67246
- **50.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1004; reward=0.0; refs: fac3eab8c376459ea01eaa922ac54a92
- **50.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1008; refs: ea9d293030c74ec7a133f006a186176a
- **50.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1008; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 40826194949f4eedb514aa0f2159cfeb
- **50.59s | G2** Entity state changed: resource moved; state="moved"; refs: d1ef067d6a474b4e9f955fb960af684b
- **50.59s | G2** Entity state changed: resource moved; state="moved"; refs: d5ee1e46f24543cc95eea2c1cae89e16
- **50.59s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 1c8f7fb4541e42ff928b106d8f867746
- **50.59s | G2** Entity state changed: resource missing; state="missing"; refs: 64f82473903741589b8f183ad587bc9a
- **50.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1008; valid=true; value=5.0; refs: aed72e258dba4d7eae07748f4e823ce6
- **50.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1008; valid=true; value=1.0; refs: 2d3bc04df6194a39969c0fe9d151fa6f
- **50.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: 2e06c256971c47caacfd152cf8ceea80
- **50.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: b99b6ecfa98549ca917486608b69c084
- **50.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1008; reward=0.0; refs: fa0063daaf1848debab17d606a83d13b
- **50.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1008; reward=0.0; refs: 0429d41c999542f08bff0c45b7dcf483
- **50.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1008; reward=0.0; refs: 02770555a2574bd09f0f3e12708b3c6d
- **50.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1012; refs: 63c8368d485849d6876ae4d24074cf65
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8b8987bc91ea4c77a2fcacd49e3adbed
- **50.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1012; valid=true; value=4.0; refs: 67ffceaf57d34540a2709aef713e8d78
- **50.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: 7d83ccc83dd444ec94c757f64f11123e
- **50.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1012; reward=0.0; refs: 729b73a525254b1e9a05064bfc915299
- **50.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1016; refs: e12907302d8a4b2b9ff2a5dd45fd7da3
- **50.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1016; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d79053b2db714571a6484c62637379d5
- **51.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: a1b3c42bb07f400599e621b922d73283
- **51.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: e908082996c3492c8e3b29681c980e92
- **51.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1016; valid=true; value=3.0; refs: f033a1422a23425aa94e89993621c59c
- **51.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1016; valid=true; value=1.0; refs: bfc574a18c6b4c4b99a3b1a61d98db87
- **51.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1012; reward=0.0; refs: 9432a893eead468b80feccdac5806748
- **51.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1012; reward=0.0; refs: 6e2e0c0d662747e780c7e64ea5cf136d
- **51.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1016; reward=0.0; repeated 2 times through 51.2s; refs: 4b5574c48d254bb5bbc39a6ccb71472b, 538c7e8812d24ffbaf8c7a407cba4853
- **51.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1020; refs: 219b5f47c67e489f8b6da872c317da8e
- **51.13s | G2** Entity state changed: resource moved; state="moved"; refs: f90e30b0dfaf4188941fea6312a9919a
- **51.13s | G2** Entity state changed: resource moved; state="moved"; refs: b279aab47af94dc9bdd682ef42c69dde
- **51.13s | G2** Entity state changed: resource moved; state="moved"; refs: d09654020641421885c59b03a45fca99
- **51.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1020; valid=true; value=2.0; refs: 724052a091a04a1a878ff58c37085328
- **51.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: 07d0ee5a781a4f9eb5f9ff2b7f21009c
- **51.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: f1d3a748fd964cf59aefef7da7f68ee8
- **51.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: a8b3ad8f9f794729ab6af2c8a0712baa
- **51.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1020; reward=0.0; refs: 58d3ae00e6f945d4921b56dc95a90c45
- **51.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1020; reward=0.0; refs: 08af47d59e30471f8050bc829e5cc11b
- **51.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1024; refs: 4d9e1c03aefe4431b5fcc5e65f4c214a
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: d8505f659d8742abb2306ea555ae66bc
- **51.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: 0f849dfe2184400bbbf6e7507d85fc2f
- **51.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: e46627c47f2d4deda9a1b6d466a45393
- **51.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1024; reason="extraction unavailable or outside expected range"; valid=false; refs: 40abc1e0383c45bd8959cb55113f9e1d
- **51.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1024; reason="extraction unavailable or outside expected range"; valid=false; refs: a2ab8d947f214e90bab2665b37a22bad
- **51.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1024; reward=0.0; refs: 32f31f9774674135b56b526141eb76c3
- **51.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1024; reward=0.0; refs: d7d550b770e14f718b357c7039b9b3be
- **51.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1024; reward=0.0; refs: 9bd7625eb32b422e819b2b90f575ec33
- **51.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1028; refs: 9ebdd56f1f9b49d8a128f35a30d7bcfa
- **51.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1028; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 7cc5449c28ad451ca0f6d1e94ca76969
- **51.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1028; valid=true; value=0.0; refs: c9038bafbda74a9b94eca2cd7d1ed373
- **51.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1028; valid=true; value=1.0; refs: fafbcb26b5b64656b69b913cc7d8fdbd
- **51.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: 0a38544674d04f30a61510ac861b0783
- **51.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: ac5bf77feab24b098ff31ac4e6b37d09
- **51.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1028; reward=-0.9; refs: 6e4c78b6058f447a8af611bb38708594
- **51.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1028; reward=0.0; refs: 2111b0d0c3f94290ae43465677d28a98
- **51.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1028; reward=0.0; refs: 843857d98bb042519909f70ca5eee8e8
- **51.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1032; refs: 65cbba2aeffc4d278237da80187f015e
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3e065d1328884b9db0e265055b2c24c0
- **51.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1032; valid=true; value=0.0; refs: e059ef03afe34e68b516334090300cc4
- **51.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1032; valid=true; value=1.0; refs: 9dc6c295bf394554b46b76509dce6736
- **51.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1032; reason="extraction unavailable or outside expected range"; valid=false; refs: 588d445982b94954b398b4202e7a5b06
- **51.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1032; reason="extraction unavailable or outside expected range"; valid=false; refs: c3aa19e14df945dbadbc8b98844424d2
- **51.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1032; reward=0.0; refs: 140fc201067149a99b0dcd89d42b481a
- **51.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1032; reward=0.0; refs: 0f33780c7b19494cacb73799838ffd72
- **51.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:1036; state="success"; refs: 24174a60213449fc9281d77d7b6abf62
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1036; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 7afbe2a7bd664ed3950932a1f9e9dd5c
- **51.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1036; refs: dd19122949474c3ea2911f0d258f2c7b
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: ed2e3a0da48c4de397646af067370831
- **51.95s | G2** Entity state changed: resource moved; state="moved"; refs: a3fe49941404479ab0bc546932aa8aa9
- **51.95s | G2** Entity state changed: resource appeared; state="appeared"; refs: 972fdcdcaf8b49d09e65cb14c21adb58
- **51.95s | G2** Entity state changed: resource moved; state="moved"; refs: 1ead344fa9694d7d907b79abff2d247b
- **51.95s | G2** Entity state changed: resource missing; state="missing"; refs: 29c3d28d424a47f8a78c9190127f9b84
- **52.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; repeated 2 times through 53.2s; refs: 74188cca57744bd0a97f344a4f1b8f18, 3db1f358d90a4e0dbb38c5e76d47988b
- **52.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1040; reason="lifecycle_epoch_or_applicability_changed"; refs: 86d97b259a0f46399073e05e1623ef35
- **52.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1040; reason="lifecycle_epoch_or_applicability_changed"; refs: f30f2f819f9440388756f759dc67993e
- **52.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1040; reason="lifecycle_epoch_or_applicability_changed"; refs: e952ea96ee1e4370bcad5594c9060ad7
- **52.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1040; reason="lifecycle_epoch_or_applicability_changed"; refs: 9e9446a8c9434460ad91a3410c92c3cf
- **52.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1040; reason="lifecycle_state_not_applicable:success"; refs: 0f011d715c0541d7a1f8a6d77f1192ee
- **52.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1040; reason="lifecycle_state_not_applicable:success"; refs: e02c9cfdbe0646d3bbb496bb0b8ba716
- **52.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1040; reason="lifecycle_state_not_applicable:success"; refs: e6a372827ca14eec8c70357013829baa
- **52.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1040; reason="lifecycle_state_not_applicable:success"; refs: ad763d8f07064a42ba9d8198a7be8583
- **52.00s | G2** Lifecycle success; obs=gga-1:blarglike:1040; state="success"; refs: e6ad0ce096ff4fcfa1668f758dabb797
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1040; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 52.8s; refs: 55beafc9da024c039aed7bd409f73437, 7de145cabfe74a7486a23245976db1e0, 376e78452ab0405eb420a78b70a6f15d, +2 trace refs
- **52.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1040; refs: aee5f102e7874b6b99a5089327b1b3d5
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8eab7c9a77d34a879d843a9c7b7df674
- **52.20s | G2** Lifecycle success; obs=gga-1:blarglike:1044; state="success"; refs: 092d71ed419a4ed985d4a743840c6537
- **52.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1044; refs: c331e977c4d34ea8aba316650447d62a
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1c0e17375bcf4c3283d1cfac9d2150e3
- **52.40s | G2** Lifecycle success; obs=gga-1:blarglike:1048; state="success"; refs: e50637ceac704ebbb3525b525ec92b97
- **52.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1048; refs: c8311be9ac01462caa139b16a41f338d
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5fbe57ba79b54dbf8c7907f19c3b583a
- **52.50s | G2** Entity state changed: resource moved; state="moved"; refs: 1dff40f5ff1242a68741c28af5e0ee73
- **52.50s | G2** Entity state changed: resource moved; state="moved"; refs: 65beab09820b4e13a9615f266ed78049
- **52.50s | G2** Entity state changed: resource moved; state="moved"; refs: 77ebcc71c22348d4ac50f33d38697987
- **52.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1052; expected_effect="produce the documented effect of ArrowLeft"; repeated 2 times through 53.6s; refs: 8302ea0945bc4bbc9cec987d75b4a6da, 6db06abc58df4316848d3c5486d366ca
- **52.60s | G2** Lifecycle success; obs=gga-1:blarglike:1052; state="success"; refs: 7038a967c38d479a9f38640945633502
- **52.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1052; refs: f09aa509428d4f079162409a2774b144
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8b303f818a00479991df3e1675d60b9f
- **52.80s | G2** Lifecycle success; obs=gga-1:blarglike:1056; state="success"; refs: 1f3d7da65de74dd98b5a01682fff05c2
- **52.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1056; refs: 6349cad0666f42399aced9bc02d06f65
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 78cd05982dbb4d04b91b6dd7511a6039
- **53.00s | G2** Lifecycle success->failure; obs=gga-1:blarglike:1060; state="failure"; refs: 3aa550cbfdf045d2abd8e7ba8e7db018
- **53.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1060; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 33a7bc190c874285961abe0f757dc268
- **53.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1060; refs: bbfc0c18e3bc4656b9d2f698acfbea1c
- **53.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1060; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 24af40c6a2504b3187551515744f652f
- **53.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1064; reason="lifecycle_state_not_applicable:failure"; refs: 3baeea6df5914fe9b8975aad06fd10a0
- **53.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1064; reason="lifecycle_state_not_applicable:failure"; refs: 3a28ae609a36416da1ef863737b8cafd
- **53.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1064; reason="lifecycle_state_not_applicable:failure"; refs: 17e3976d43544304914b7aa4004c9684
- **53.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1064; reason="lifecycle_state_not_applicable:failure"; refs: e0a2c94733ed4ebea45a5aaf9d9bcad4
- **53.20s | G2** Lifecycle failure; obs=gga-1:blarglike:1064; state="failure"; refs: db29d19a799d478792d27e791f029d6d
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1064; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 54.0s; refs: e9c20ff3d9a14c28b6e17782fb6f5e63, e2d8ae8a02544cc394116d127987fb84, 5503090e1e2a4249b6a4d2a0d1f3df9a, +2 trace refs
- **53.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1064; refs: 7ac90807a35948adac57ac8b389aa010
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+62 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ab371bb62c364b0fa122a1a7357501f5
- **53.40s | G2** Lifecycle failure; obs=gga-1:blarglike:1068; state="failure"; refs: 6ededb724032476f9a30c06d443de8f6
- **53.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1068; refs: 194df2e692c340bb99006f9bf1cd9cd2
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=62 (+4 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=62; refs: f620d0fcc9d54eca91a219b11ae92d8e
- **53.60s | G2** Lifecycle failure; obs=gga-1:blarglike:1072; state="failure"; refs: e19e958259984f6dac6257e7ed14d93a
- **53.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1072; refs: 3634cc93889f4e2080f298ae60dccaba
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=4 (+4 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=4; refs: 9598d29c00304b18b38615fc8bf0c7c7
- **53.80s | G2** Lifecycle failure; obs=gga-1:blarglike:1076; state="failure"; repeated 2 times through 54.0s; refs: d81cb33424f746a5a260a64946d3814f, d0dbbf422505412698dcbc777e682e91
- **53.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1076; refs: 64f9cc2c65b64400ab0929108c3b25c9
- **54.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1080; refs: 159362d9b0b04e958402f8e4a22da8f9
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=4 (+4 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=4; refs: 6368db34ebc144cc98a22e2b8927195c
- **54.20s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:1084; state="uncertain"; refs: a89e243423b5476aa9ab94e9525b740d
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1084; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 56.0s; refs: bf02ebbd397c4a9d8ca49199fc95fdcd, 6c6980a1fc9348efb8145169439cc819, 1afdc8b301ed4f04b98613eab889877e, +7 trace refs
- **54.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1084; refs: fd78ad568bb643b9ac9a16a769970c77
- **54.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 9fe34b52cb87437593275e4d612b2f61
- **54.40s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1088; reason="lifecycle_state_not_applicable:uncertain"; refs: 2966166e6b104bdc947db9ac470429d6
- **54.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1088; reason="lifecycle_state_not_applicable:uncertain"; refs: a550e2e203304db2ab875caa68b4e201
- **54.40s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1088; reason="lifecycle_state_not_applicable:uncertain"; refs: 57ad9cfdf13a4e1eaaa4bbf40866ecfd
- **54.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1088; reason="lifecycle_state_not_applicable:uncertain"; refs: ffe706d43b1f452891e8965d0780c3e7
- **54.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1088; state="uncertain"; refs: b96922ca59294630b824614f95f6cb79
- **54.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1088; refs: 923f0fea75bd4c48a9afbeaa59d73fc5
- **54.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1092; expected_effect="produce the documented effect of ArrowLeft"; repeated 5 times through 56.2s; refs: fa0ad5077d11423c88ad2d0dc9361d4c, c201e1be5c1f4b78abf87dae18bd9738, 360c93cf80554c7fbd64bebd030a503a, +2 trace refs
- **54.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1092; state="uncertain"; refs: 0c579e16c82a4cf7a252fe21528fe959
- **54.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1092; refs: d6e003ce9c2e4a3f9038718bc6c0fec1
- **54.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=4 (+3 provisional); obs=gga-1:blarglike:1092; player_identity_confidence=0.0; entities=[]; entity_count=4; refs: 30eccbc46d594da7a052b799ba65dee4
- **54.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1096; state="uncertain"; refs: 8d47b8d8c5da4bae82d88fd245729dea
- **54.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1096; refs: 8a412918eaa74974b3e9d06228250f97
- **54.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+38 provisional); obs=gga-1:blarglike:1096; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 50045a5843674af6a34b525f857e8f80
- **55.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1100; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 55.2s; refs: 5e19868861f044a28692bceb39d74729, dce518d4580b41559b530fa49f730eb4
- **55.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1100; state="uncertain"; refs: 3e483084f01442a987ed5f491e62490f
- **55.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1100; refs: b05a8533302c44139d14dbcd0719f37e
- **55.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=38 (+64 provisional); obs=gga-1:blarglike:1100; player_identity_confidence=0.0; entities=[]; entity_count=38; refs: 264c01ed3ceb44119fb7aac6ef5a6d70
- **55.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1104; state="uncertain"; refs: 0c34cc6344654607b65de3619d70de0c
- **55.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1104; refs: 5d12371d149c4c8ebb498b23165c9b0a
- **55.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1104; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 852fb83ac2b04aea868678b9a27e2bea
- **55.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1108; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 56.0s; refs: 2d8bbf36bc984c758b454c6f51ce91e0, 5928abac56f543618b9d4b22ca63242d, 61ab7798451e44be97215b51a0c6f90c, +1 trace refs
- **55.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1108; state="uncertain"; repeated 11 times through 57.4s; refs: 18b94bcf6ff74cc5bafc3d81785a636b, 664fa6b3154b418e957e7ed840b6e664, 609573b35a3c4130b5f84fcdc3bebbe5, +8 trace refs
- **55.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1108; refs: 1c94ae911ce44af49073eb261f7facfe
- **55.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1108; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 69acbb9b61614406af4e4897e29619d1
- **55.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1112; refs: 84486c13431c490da71615432ef2e38e
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bbdb8e3b0d764666a76b246d24a09cf7
- **55.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1116; refs: 76eabba39b9043c3a37319015194af06
- **55.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1116; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e8eb06fbac414e9d9b9466bc443ae970
- **56.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1120; refs: dcf380924bfa463eaeda6e52ab3f8ff7
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3972a5d470cb4a7082f773d9101c7e87
- **56.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1124; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=inappropriate; repeated 19 times through 59.8s; refs: c75770f9da184fdb89e5a2eb5b9549b4, ab905738bf5044c8ae42fac9d9738d59, 0d03f3b648b64996bc54670049145a11, +16 trace refs
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1124; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=inappropriate; repeated 19 times through 59.8s; refs: 2a8ff210db944b26afa35fd9979816ff, 6bccc3bccef54c6da4e3226c59ec027a, 2d7b4f20f3fc4442b813a39081775a81, +16 trace refs
- **56.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1124; refs: ab29594d4f8f42698d756065e7a7d0d0
- **56.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1124; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cbae1d0989354bd0b9cd8857aef1946e
- **56.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: da1bc674802440a79610964584ffcabf
- **56.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1128; refs: 5fc9a988ab6c413690c0f258f53b3ccf
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e0b48146101d48669ac02d78f374a17f
- **56.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1132; expected_effect="produce the documented effect of ArrowDown"; repeated 9 times through 59.8s; refs: 24fc428759164511bbae5bed113fad42, 171fc97705064e73912b9e40b01cd7e8, b6bffd8b115247a49a56a2286f23701f, +6 trace refs
- **56.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1132; refs: e4c6df9fca1a4e67bcc7019393ce58fe
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f9a5e11474ea49af835a68414b32abcb
- **56.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1136; refs: 75d492083f164785bd2ac08d10f0d5f5
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 529c2b4ebe794cf5b487668b9dd2fab2
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: 3a9b4f66aea6489cbcf6d79afa0ce32e
- **57.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b45f3add3d244d828ec9a039ba037473
- **57.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1144; refs: 9c7ced465b584e58b2cf3b6b8c39f028
- **57.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e947ce3720a141bda8fbf72b2b677f65
- **57.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1148; refs: ab006322c05d4f7e86353442a9dee318
- **57.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1152; state="active"; refs: c84a68e9d0394630bc8606f6c2522029
- **57.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1152; refs: f01b4354c5cb4e0ba4f95473766265cc
- **57.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1152; refs: 11f6ab923aab4ccd8d54d698a7620077
- **57.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1156; refs: 6fe9223f0d99448dadd30bac306ff49a
- **57.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8f064df6ec3d408898558a7635041b4f
- **58.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1156; valid=true; value=34.0; refs: 477b47c001f042ab9166afe31a303e1f
- **58.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1156; reason="extraction unavailable or outside expected range"; valid=false; refs: bafb40ca6c1a4ebb8a3c6c10f89002fc
- **58.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1156; valid=true; value=2.0; refs: d0abdcc8a38b4f4cafe59378281c7e97
- **58.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1156; reason="extraction unavailable or outside expected range"; valid=false; refs: 8544245001bd4105bdab2403825d92a4
- **58.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1156; reward=0.0; refs: 052546af9fb04274b411f976a5c8ee87
- **58.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1156; reward=0.0; refs: be9f19b4d1124b7a80047ddc034a1429
- **58.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1160; refs: 60c07b42160845d3ab2fb0338ba85218
- **58.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 71b8a95a25d74d5baafbee84d22370f9
- **58.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1160; valid=true; value=33.0; refs: 714ab19d993c48d6895c11b5e053330a
- **58.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1160; reason="extraction unavailable or outside expected range"; valid=false; refs: b8aafbf8389b48e9995f6c77bb56e2a8
- **58.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1160; valid=true; value=2.0; refs: d67665f842d849cb8e63e592e8433e9e
- **58.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1160; reason="extraction unavailable or outside expected range"; valid=false; refs: 2b0ae631d3fc47179d689d0f7120d6ab
- **58.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1160; reward=0.0; refs: 38c56fe7dbfb43e79769997c222e8a5b
- **58.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1160; reward=0.0; refs: 0de31e2fbfc346db8e28fef9ec6191ed
- **58.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1160; reward=0.0; refs: 696c870253794172bf0039a93c921a98
- **58.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1164; refs: b422ca47debd43ad97a20e86285c66e5
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d02d4d3ebc584f089d3ddd3bf3beee15
- **58.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1164; valid=true; value=32.0; refs: 4edd25050d8a4cbf957f1205e001bfb6
- **58.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1164; reason="extraction unavailable or outside expected range"; valid=false; refs: bc067c8831a8401c88b377d9aafd22c5
- **58.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1164; valid=true; value=2.0; refs: 5c404a8691564fbdb2f7f1b3e22fdc9f
- **58.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1164; reason="extraction unavailable or outside expected range"; valid=false; refs: afdbd0d0f5884205bc768934c6f01f73
- **58.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1164; reward=0.0; refs: 649e373ecb9342d4bc926c605763c409
- **58.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1164; reward=0.0; refs: 002e6fd4f3bc459c95add080896e439a
- **58.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1164; reward=0.0; refs: cafb2ed6ca2248e1b7fdf03ceb6f5cc9
- **58.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1168; refs: 07c3df6c31ba49be8166e7c2198a3d43
- **58.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1168; valid=true; value=31.0; refs: 78db8276bd9342c1bd13ab7ccd879f84
- **58.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1168; reason="extraction unavailable or outside expected range"; valid=false; refs: 436afc204e974968ab3c7d34c10ba083
- **58.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1168; valid=true; value=2.0; refs: d3bf458d3af4496482979e2296543521
- **58.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1168; reason="extraction unavailable or outside expected range"; valid=false; refs: d06a021ebe3f4965a167317df7ff9052
- **58.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1168; reward=0.0; refs: d74e1d30ffa04857b24a3d329ac7c093
- **58.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1168; reward=0.0; refs: a2da40bf036c4d26b477d85f8638f0b5
- **58.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1168; reward=0.0; refs: 33538bdc35ab4e1892b0dc1da06d0767
- **58.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1172; refs: be79a7b2e2994558a620754378753651
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 947c5a14e2b345b9a9efce86e7eed3b1
- **58.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1172; valid=true; value=30.0; refs: 5f654ac9386746f09b0f0ffee25fd70e
- **58.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1172; reason="extraction unavailable or outside expected range"; valid=false; refs: 3372562d0fbf4cd3a1ec5eb3b6c82a0f
- **58.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1172; valid=true; value=2.0; refs: 4f8230ae22534ed595e30acf13bef008
- **58.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1172; reason="extraction unavailable or outside expected range"; valid=false; refs: bab7edb8b2ab46afaaa2fa9e71e9051b
- **58.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1172; reward=0.0; refs: d315b45cfbdf48f6bf6295cd8fdb4797
- **58.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1172; reward=0.0; refs: bb03cc7df2964c58aed20688f8c3c79d
- **58.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1172; reward=0.0; refs: 83c52df7f449456a937675b007b3a383
- **58.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1176; refs: 8da3ff1138954cd3ac89be862b1d659f
- **58.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4a0dc875d5ed43b79a96d6ea8cc07608
- **59.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1176; valid=true; value=29.0; refs: 5d0813058e90486b8ee536d04fb2e26d
- **59.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1176; reason="extraction unavailable or outside expected range"; valid=false; refs: 7e4f150e570548f2bb562b5c1b473a72
- **59.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1176; valid=true; value=2.0; refs: 29ae83378d1e4528acb02cc2d36b0a8e
- **59.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1176; reason="extraction unavailable or outside expected range"; valid=false; refs: dcd4583daf234e0ab607f7ef62e0cc4c
- **59.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1176; reward=0.0; refs: 2a5735852bf64d249c09fd970560d06e
- **59.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1176; reward=0.0; refs: bdc07680172d442c90b24f916f9e5594
- **59.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1176; reward=0.0; refs: 1cce767e385942c88cb779cb1053e260
- **59.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1180; refs: 588fe042a23e474999f11fc18d21ad58
- **59.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1180; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 37ecf1022d264aee878f9effb8b2daaf
- **59.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1180; valid=true; value=28.0; refs: f25ae2bd663c4ac981d56f649e8edef2
- **59.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1180; reason="extraction unavailable or outside expected range"; valid=false; refs: 9aa7ece4e103422b899642d4f4569ece
- **59.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1180; valid=true; value=2.0; refs: 0263e97ce37545fb813693e4f1851e45
- **59.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1180; reason="extraction unavailable or outside expected range"; valid=false; refs: be392307e4c64d72bfb67dc3dc8b0321
- **59.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1180; reward=0.0; refs: f09dbe3d0ee94e2a94440010562c3ce9
- **59.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1180; reward=0.0; refs: 2ea2bf1dffbd48a3be10e82cf99edba5
- **59.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1180; reward=0.0; refs: 2be7d47d8136464f806619278efff159
- **59.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1184; refs: f6311f16046c428a8a8e112b3d02fedb
- **59.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1184; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 567ec8f1a4ed4cc188aed320d3c8fac3
- **59.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1184; valid=true; value=27.0; refs: ff322823ce9b40159496240167cafb8a
- **59.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1184; reason="extraction unavailable or outside expected range"; valid=false; refs: 9c24e9e437d5464c8d24c30f0f7b2e9d
- **59.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1184; valid=true; value=2.0; refs: 769d50ed97e74b0f978873f44980d139
- **59.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1184; reason="extraction unavailable or outside expected range"; valid=false; refs: f4c4a34982a4403ba2bb11e8dcd84bcd
- **59.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1184; reward=0.0; refs: 1c80771f9cfe46ff8a4a2fedfa741065
- **59.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1184; reward=0.0; refs: 3fb6ade85bac430e829f9790c560b6c3
- **59.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1184; reward=0.0; refs: abd85637a72142ee9d852225321e73db
- **59.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1188; refs: fde175b058264bb4b930f3db4cfe0aad
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dfe5c797b6f34044825cc60f11a87d34
- **59.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1188; valid=true; value=26.0; refs: 072d6c3e0617484a89f738255c82d935
- **59.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1188; reason="extraction unavailable or outside expected range"; valid=false; refs: 36c8fa960d3949f688d3880c2363c2bd
- **59.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1188; valid=true; value=2.0; refs: a0d2c7b19ceb4093a074a9b6cb84be6d
- **59.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1188; reason="extraction unavailable or outside expected range"; valid=false; refs: e9f49531df22495d965577fa60c530df
- **59.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1188; reward=0.0; refs: 57f53283c186496cbce9ce4be7d9cb6e
- **59.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1188; reward=0.0; refs: da2d192e5dcb477d8d41450a86e0ba5f
- **59.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1188; reward=0.0; refs: ccb729c2e08c4e8a9313164b7bc90350
- **59.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1192; refs: ceb902d2fd8e40bcb6e3c8fffff0c38c
- **59.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1192; valid=true; value=25.0; refs: 485b0c24d87d4d6ca7b29bc7deaaa42e
- **59.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1192; reason="extraction unavailable or outside expected range"; valid=false; refs: 7208dbdb249146cbb9c3b7524d9ae7b9
- **59.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1192; reward=0.0; refs: 6d568cb8385a41cfa714cb91a7aab1fc
- **59.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1192; reward=0.0; refs: 74da7d4de4224064bd70fbb9c1876b1f
- **59.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1196; refs: 84c78c27eb544b66b8828d09a1caa90e
- **60.81s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 9da77517a7f14cdab8c2682c334d6509
- **60.81s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: cd50b35eabd943079a946a2b4ab35c84
- **60.81s | G2** Entity state changed: resource missing; state="missing"; refs: ffcbb1c409bd4a8682d635547e6a6fe9
- **60.81s | G2** Entity state changed: resource missing; state="missing"; refs: 76e5deae388f4a5eada8567d28867c51
- **61.65s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 62.76522183592897s; refs: c5501ad83b5e43bfbd0e43a4d9748a01, be7cf739b4124f35afdfeab0bacfe6dd
- **61.65s | G2** Entity state changed: resource moved; state="moved"; refs: 927471fd9f684a8fbdde859b9b7e81b6
- **61.65s | G2** Entity state changed: resource moved; state="moved"; refs: 5309733798fd4e75b4dfda9b9e80dd3b
- **62.77s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: cb7b209fb71649fd9c43924226bd1c3d
- **62.77s | G2** Entity state changed: resource moved; state="moved"; refs: 92613a20671b4661ade510edc1246cfe
- **62.77s | G2** Entity state changed: resource missing; state="missing"; refs: 1356bb307ff04664a57db0cfe244ca87
- **64.17s | G2** Entity state changed: resource moved; state="moved"; refs: 45b75ae4ac9c4028a84435ede1040c7b
- **64.17s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 3b3ac1b03b3543bc911d4e6f3929241c
- **64.17s | G2** Entity state changed: resource missing; state="missing"; refs: 301d849afad04171902d8467c480a813
- **64.44s | G2** Entity state changed: resource moved; state="moved"; refs: fd30b6acccfb4742963f7f8c8de6bebe
- **64.44s | G2** Entity state changed: resource moved; state="moved"; refs: 261c56eac4c342a6b1c06240c109875c
- **64.44s | G2** Entity state changed: resource moved; state="moved"; refs: df5992d8d03a46b499e1a2f16c2158c7
- **65.28s | G2** Entity state changed: resource moved; state="moved"; refs: 8228999e22ef44b0ab838bacd4a5b150
- **65.28s | G2** Entity state changed: resource moved; state="moved"; refs: 9f41d16153854e0fb5dbc2ba713504a2
- **65.85s | G2** Entity state changed: resource moved; state="moved"; refs: d08b56988f4c468db176457f307cb832
- **65.85s | G2** Entity state changed: resource moved; state="moved"; refs: fc4091b3a29e49aeaff1457a2b5117aa
- **66.14s | G2** Entity state changed: resource moved; state="moved"; refs: 94f5f9e0934147579c429b0543cf5a4a
- **66.14s | G2** Entity state changed: resource moved; state="moved"; refs: 84e2ae8986ba403b99927f4aff9ec994
- **66.14s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 54a4f37b000e41a19747fc653422c67d
- **66.14s | G2** Entity state changed: resource missing; state="missing"; refs: adc63efab8b34b6d831e8d22b39f246a
- **67.28s | G2** Entity state changed: resource moved; state="moved"; refs: 83b67973390c439db8b5d84400e46cc8
- **67.28s | G2** Entity state changed: resource moved; state="moved"; refs: 177063e3706e46e4a23f8b2aa64318dc
- **67.80s | G2** Entity state changed: resource moved; state="moved"; refs: b67119e111814a3b986afe0a59623696
- **67.80s | G2** Entity state changed: resource moved; state="moved"; refs: ed1a0c4bfcce415c9e517bdbb18287b6
- **68.89s | G2** Entity state changed: resource moved; state="moved"; refs: fa87666f6c6e4096a3a48325682f61fb
- **68.89s | G2** Entity state changed: resource moved; state="moved"; refs: f40c6852ba24476ebc3045fd6e3febac
- **77.38s | G2** Entity state changed: resource moved; state="moved"; refs: 008f580efc784bdaaa7dfc043f735781
- **77.38s | G2** Entity state changed: resource appeared; state="appeared"; refs: 801605f6700847909471fc99aec97c33
- **77.38s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8b5186d056a2466e8a4075a55bc822df
- **77.38s | G2** Entity state changed: resource missing; state="missing"; refs: 1dbd513afee3482481b651e093ee1576
- **77.38s | G2** Entity state changed: resource missing; state="missing"; refs: ed6d1c8fabff4e168e841b5906c5920a
- **77.66s | G2** Entity state changed: resource moved; state="moved"; refs: 35b4d583ffef405787680af9248d7f4a
- **77.66s | G2** Entity state changed: resource appeared; state="appeared"; refs: d5b45bf9beae4c6d920a1ab943ead1f8
- **77.66s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: aa8f953feb174be98699587b8aa5cb6e
- **77.66s | G2** Entity state changed: resource missing; state="missing"; refs: ade5a10337844bb48c84febc470d7d82
- **77.66s | G2** Entity state changed: resource missing; state="missing"; refs: 234f96519ec44a6493cb69ea34ad8b42
- **78.24s | G2** Entity state changed: resource moved; state="moved"; refs: 33c16361d023487bb08104f8650ad40a
- **78.24s | G2** Entity state changed: resource moved; state="moved"; refs: bcf5ce70008d4fd7b00739e9e038642e
- **78.24s | G2** Entity state changed: resource moved; state="moved"; refs: 90c54723c5394a21b4efbcb70477bb3f
- **79.63s | G2** Entity state changed: resource moved; state="moved"; refs: 858fc8e9869549258d266480caae5559
- **79.63s | G2** Entity state changed: resource moved; state="moved"; refs: 28e2cf67c0814b89b6a1d7bc483309b4
- **79.63s | G2** Entity state changed: resource moved; state="moved"; refs: 3c3fabd5d52c4ef1961feb22d31f0e89
- **80.49s | G4** Inputs released during interruption; refs: 6d5d82ee83a341cf8685bad74561d9b3

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 7 | 0 | 7 | 0 | 0 |
| blarglike | tactical_llm | 1 | 0 | 0 | 0 | 1 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | inappropriate | ineffective | 0.88 | associated | `296ad7b6eabd4e75b4c7737b2c8ec06e` / `gga-1:blarglike:168` | Pre/post pair shows the yellow robot in the same upper-right location and no visible downward movement; game message indicates a wall collision. Enemy positions change, consistent with independent enemy motion. | cpu.dynamic_candidate_evaluation:66dbc9a0979c4104b7b7358333f268f2, cpu.action_selection:296ad7b6eabd4e75b4c7737b2c8ec06e, learning.action_trial:f2160fae13324877a2617b204f2bbc25, execution:bc50f166e81048fa81a28a1b6f9d8950, data/experiments/V10.2.33/20261208_2045/episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000168.jpg, data/experiments/V10.2.33/20261208_2045/episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000172.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.84 | associated | `030b6f86c6614299a66eb266624128ff` / `gga-1:blarglike:276` | The yellow player and surrounding stable terrain are visually unchanged; only pink enemy animation/positions differ. No evidence that moving right advanced toward stairs or nutrients. | cpu.action_selection:030b6f86c6614299a66eb266624128ff, learning.action_trial:55dfe0fa5e0e42c394d00b16e21cb6ff, execution:a2e0d5773c9a439aa9a30d1fd0ef2977, data/experiments/V10.2.33/20261208_2045/episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000276.jpg, data/experiments/V10.2.33/20261208_2045/episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000280.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.82 | associated | `c75770f9da184fdb89e5a2eb5b9549b4` / `gga-1:blarglike:1124` | The player sprite remains near the center-left of the open corridor across the supplied images; the HUD battery falls by one and score/nutrients remain unchanged. The pair shows no visible movement or objective progress. | cpu.action_selection c75770f9da184fdb89e5a2eb5b9549b4 at gga-1:blarglike:1124, execution 745f41bc5158492b81382f9c563416ad, pre observation gga-1:blarglike:1124; post observation gga-1:blarglike:1128, episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000001124.jpg, episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000001128.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.84 | associated | `e5aac3f6ce344975bd69f61a10b06572` / `gga-1:blarglike:332` | Pre-action player is near the center; post-action player is far right and the visible playfield reports an 'Ooof! You've run into a wall!' message. Movement occurred, but the result is a wall collision rather than visible objective progress. | cpu.action_selection:e5aac3f6ce344975bd69f61a10b06572, input.dispatched:5c434fa35dd147edb67f415adf601cf2, action.execution_feedback:436434a88d104e179d5cf5b73a94a551, observation:gga-1:blarglike:332, observation:gga-1:blarglike:336, data/experiments/V10.2.33/20261208_2045/episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000332.jpg, data/experiments/V10.2.33/20261208_2045/episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000336.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.81 | associated | `dfb04a057ce641dfb81612f8c5c91678` / `gga-1:blarglike:344` | Yellow player is at the same right-side position before and after; no visible approach to a resource or stairs. The ArrowDown tactical preference was rejected by final arbitration, so this is not a judgment of the tactical model itself. | cpu.action_selection:dfb04a057ce641dfb81612f8c5c91678, input.dispatched:595d5ea3e4a5435ea802b2edc96d0a44, action.execution_feedback:6609779001bd4af59dcb061872111d3b, observation:gga-1:blarglike:344, observation:gga-1:blarglike:348, data/experiments/V10.2.33/20261208_2045/episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000344.jpg, data/experiments/V10.2.33/20261208_2045/episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000348.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.82 | associated | `5243dc19d55842fb8af5c88b8acc9915` / `gga-1:blarglike:396` | Yellow robot is close to the right boundary pre-action and farther right in the post-action frame; score remains 1 and no objective is visibly collected. Tactical ArrowDown was available with a higher score component but CPU arbitration selected right. | cpu.action_selection:5243dc19d55842fb8af5c88b8acc9915, learning.action_trial:1ad598ae32b6436294c5e7fb19f14593, input.dispatched:6a68a963419348a58f6a927dfed0d9cf, action.execution_feedback:a27c1da4b7c2449fa2dcd9ffa7acc6ae, observation:gga-1:blarglike:396, observation:gga-1:blarglike:400, data/experiments/V10.2.33/20261208_2045/episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000396.jpg, data/experiments/V10.2.33/20261208_2045/episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000400.jpg |
| blarglike | tactical_llm | unclear | inconclusive | 0.98 | unresolved | `030b6f86c6614299a66eb266624128ff` / `gga-1:blarglike:276` | The pair supports judging the executed CPU ArrowRight action only; no tactical recommendation event or candidate is supplied for this decision. | cpu.action_selection:030b6f86c6614299a66eb266624128ff, data/experiments/V10.2.33/20261208_2045/episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000276.jpg, data/experiments/V10.2.33/20261208_2045/episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000280.jpg |
| blarglike | cpu | unclear | ineffective | 0.7 | associated | `77b41d36308243e0b6bcc667b5de6b2a` / `gga-1:blarglike:40` | The pre/post pair does not reliably identify the player or valid movement because the scene is mostly black and map rendering is fragmented. | cpu.action_selection 77b41d36308243e0b6bcc667b5de6b2a at gga-1:blarglike:40, input.dispatched a31d8af5245f4a0690d64fc6404b866d for observation gga-1:blarglike:8, pre observation gga-1:blarglike:40; post observation gga-1:blarglike:44, episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000040.jpg, episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000044.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 3; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 1, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `153.061s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `326.934s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V886-03 | deferred | None | N/A | N/A |  |

Codex reported 1 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


