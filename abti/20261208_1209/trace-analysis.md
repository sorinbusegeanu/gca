# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.19", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 30.646237079054117, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e83ea9e6da864ad089cceea0033b046f` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9e2fe219fa794db4ad15fa362ee68d42` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `65522e6a971745babe855bc07c0aeff3` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `10bd1072c59448d880d4c4fa39808b64` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b52a0f8100e0401ab400bf1798e26e3a` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `01f416d37a2d426cb1fd7216271c9cec` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `acf2162837a54cf8a15898bb31921f6f` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `30b745ee641b430189737f0ddf1e97f2` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3896a8e023f849dc8e2b80e8754f7ae7` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d41faf072b0a4527ab1a476b14b4e50c` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `32dd02b0fd054da9a9e7d4edb85a26df` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b3bd4c6f930a4b1c83e4cf20cd5fc2e2` at `2.6s`.

### S-02 — Input-grounded player identity evidence: PASS
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 12, "physical_input_events": 273, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `207dd29ce7384b9880b4e2f3536471cb` at `30.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a6e4155f5fee4c8f891678dc7081ee97` at `30.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `30ace75e394e4d2f894c47ea1c240f1e` at `30.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dde1b3cd2b8044dd81aea1b96a4c3c54` at `30.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `057db75960af4229b8a424b14d62828f` at `30.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `853a06b57fbc495890a53b8732c83e9e` at `31.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f3649b0e0bd64e27af79ec3cd2406774` at `31.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6c299d9bafad49dc9439e83b64129afb` at `31.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b8fd915405c94fafa432ab3ff9921d58` at `31.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `39b6bb64546d46a8adcc4d273b3caaf0` at `31.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3e2b977c8f4546e2acb00a46aeca8610` at `32.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3cf1cd9021234744923f2f2712c60606` at `32.2s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_1209_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.18"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5711, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [17.95864615496248, 9.025496173999272, 18.61499861907214, 32.20662592595909]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 5, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3562, "prompt_tokens": 96191, "total_tokens": 99753}}, "bytes_written": 17697264, "dropped": 0, "dropped_essential": 0, "events": 5649, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00013074593152850866, "instrumentation_overhead_s": 0.7497926668729633, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.17933086003176868, "total_instrumentation_overhead_s": 0.7497926668729633, "trace_bytes": 17697264, "trace_writer": {"bytes_written": 17697264, "dropped": 0, "dropped_essential": 0, "events": 5649, "flush_complete": true, "flush_duration_s": 0.00013074593152850866, "instrumentation_overhead_s": 0.7497926668729633, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.17933086003176868, "total_instrumentation_overhead_s": 0.7497926668729633, "trace_bytes": 17697264, "write_errors": 0, "writer_busy_s": 0.6120244159828871, "writer_terminated": true, "written": 5649}, "write_errors": 0, "writer_busy_s": 0.6120244159828871, "writer_terminated": true, "written": 5649}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.077931, "p95_s": 0.0875, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.013568016467615962, "p95_s": 0.01689630700275302, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.112625, "p95_s": 0.1286, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4202e429205648deb883d3ec1c2a8c0f` at `81.04090820997953s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.8713535540737212 s; successful requests 187/187; stage samples 744.
Value: `{"recommendation_age_s": {"count": 183, "mean": 0.7221813976142525, "p95": 0.8713535540737212}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 183, "mean": 0.7221813976142525, "p95": 0.8713535540737212}, "inference_s": {"count": 187, "mean": 0.4168977705241345, "p95": 0.4670215450460091}, "preprocessing_s": {"count": 187, "mean": 0.013953310148018526, "p95": 0.03121546597685665}, "queue_s": {"count": 187, "mean": 0.14077249746694961, "p95": 0.25515516998711973}}, "submitted": 187, "successful": 187}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 23, "cpu_agreement": 0, "dispatched": 184, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 183, "selected": 152, "visual_view_counts": {}}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 273, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 298, "cpu_suppressed_by_lifecycle": 27, "dispatched_actions": 273, "effective_actions": 277, "physical_inputs": 273, "selected_action_decisions": 277, "selected_decisions": 298}}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 18.2868225, "p95_s": 32.206626}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 18.362764741992578}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.3670033670033669, "lifecycle_s": 59.4, "observed_s": 21.799999999999994}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 1, "cues": 11, "unattributed": 1, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 18.362764741992578}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_1209_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 18.08751352597028, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "late", "objective_request_delay_s": 0.013695126050151885, "provisional_before_first_decision": true, "request_id": "0f0b0228bada4fdfb608139519fde5ce", "stage_timings_s": {"commit_s": 0.11297619203105569, "eligible_wait_s": 0.0014872429892420769, "inference_s": 17.958646, "request_preparation_s": 0.00027272303123027086, "route_to_request_created_s": 0.0006840839050710201, "scheduling_s": 0.01238298206590116, "validation_s": 0.000583415967412293}, "validated_objective_delay_s": 18.085928651038557}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261208_1209_r01_01_blarglike_blarglike/trace.jsonl` event `f64e8795e66346bd806c1a1cedcdeb71` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 45, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_1209_r01_01_blarglike_blarglike", "guidance_event_id": "8b6a956f71a840c9969032683ce00c55", "guidance_request_id": "0f0b0228bada4fdfb608139519fde5ce", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1209_r01_01_blarglike_blarglike", "guidance_event_id": "6282271093ce446b9d428d304753dc36", "guidance_request_id": "0f0b0228bada4fdfb608139519fde5ce", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1209_r01_01_blarglike_blarglike", "guidance_event_id": "c808c7db14434c838dee8f00b0df2e3e", "guidance_request_id": "0f0b0228bada4fdfb608139519fde5ce", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1209_r01_01_blarglike_blarglike", "guidance_event_id": "8d7a9845565148bd90701349884e1a1e", "guidance_request_id": "0f0b0228bada4fdfb608139519fde5ce", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1209_r01_01_blarglike_blarglike", "guidance_event_id": "491f1c64a9f04840b38b45cab1445f1b", "guidance_request_id": "0f0b0228bada4fdfb608139519fde5ce", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8b6a956f71a840c9969032683ce00c55` at `13.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6282271093ce446b9d428d304753dc36` at `14.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c808c7db14434c838dee8f00b0df2e3e` at `14.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8d7a9845565148bd90701349884e1a1e` at `14.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `491f1c64a9f04840b38b45cab1445f1b` at `14.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `25df1efc7bc7400dab436e6314d81da6` at `14.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b6fe5cd9413f4f399afd158cb9e54e90` at `15.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c0f52f7995534fa09bb053a6770dbd82` at `15.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6824781be74d4080805fd4f37eb9b8f6` at `15.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fc4dcd6356734ca88fb221f9ca0e54a3` at `15.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c55d3da4f1c84fb9b24e894c030e6fcd` at `15.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1c0e9d9a78a34df189849cdf73a7967b` at `16.0s`.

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
Value: `{"context_reuses": 0, "events": 319, "malformed": 0, "scene_transitions": 0, "trial_events": 319}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 220.629 | 0.008730546678744582 / 0.010973916971124709 | 298 / 0 | 271 / 27 | 0 | 0 | 271 / 0 | 273 | 0.23774975990525177 / 0.25659328093752265 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 187 | 138.448 | 0.43101125131772067 / 0.49168325401842594 | 187 / 0 | 152 / 31 | 31 | 0 | 23 / 23 | 184 | 0.2377402351924937 / 0.2563786880346015 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 183 (100.0%) |
| Strategic LLM | 5 | 3.702 | 19.45144175 / 32.206626 | 4 / 0 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 5 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 273}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.008730546678744582 / 0.010973916971124709 | 298 / 0 | 271 / 27 | 271 / 0 | 273 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 187 | 0.43101125131772067 / 0.49168325401842594 | 187 / 0 | 152 / 31 | 23 / 23 | 184 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 183 (100.0%) |
| Strategic LLM | 5 | 19.45144175 / 32.206626 | 4 / 0 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 5 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/183 | 0.0% | no attributable action-effect or objective-progress evidence (152); recommendation rejected without an execution outcome (31) |
| Strategic LLM | 0/5 | 0.0% | no accepted, applicable guidance influence record (4); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 91 / 2 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 150 | 96 / 1 | 141 | 141 | 0.0 | 0 |
| 60.0–81.04108697595075 | 0 | 0 / 1 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `75cc7d051e75462aa9da9dfb162e91ea` |
| 1.2 | 0 | 0 | 0.0 | 0 | `623078f8ce3949a1bbf7758f4ac06ef4` |
| 2.2 | 1 | 1 | 0.0 | 1 | `0ec4c9e025d94871824c19afe6eee2ea` |
| 3.2 | 1 | 1 | 0.0 | 0 | `1151db0e88bf42a299a9c79a59c1bf88` |
| 4.2 | 1 | 1 | 0.0 | 0 | `38386975801c47c4a9e6afbb31c7dc39` |
| 5.2 | 1 | 1 | 0.0 | 0 | `88738098d24b4fd1a95d6e920cd0466c` |
| 6.2 | 1 | 1 | 0.0 | 0 | `ceb904a4f2584ccb890a5630b2370b18` |
| 7.2 | 1 | 1 | 0.0 | 0 | `7f3341ea7ba04e8da8ab127f944f3496` |
| 8.2 | 1 | 1 | 0.0 | 0 | `4ec36b3cc07146e1a3f314b33b2b8d5b` |
| 9.2 | 1 | 1 | 0.0 | 0 | `83f91d8458c34a31a00b5a79c6895735` |
| 10.2 | 1 | 1 | 0.0 | 0 | `f9c7eda4f7844870812ca23835652b15` |
| 11.2 | 1 | 1 | 0.0 | 0 | `f64504df23bf413690e298f4fab6158a` |
| 12.2 | 1 | 1 | 0.0 | 0 | `75f24c3924634b9a94e7aaa9039e5ec8` |
| 13.2 | 1 | 1 | 0.0 | 0 | `acbdb30b454c48fe856c567a43c08bba` |
| 14.2 | 0 | 1 | 0.0 | -1 | `cd2bc0f3c88e4420946f881d812d49be` |
| 15.2 | 1 | 1 | 0.0 | 1 | `89304aaf283140dbb03634937980216e` |
| 16.2 | 1 | 1 | 0.0 | 0 | `a1857a857bf243fc8b93cc0074936d57` |
| 17.2 | 1 | 1 | 0.0 | 0 | `6f09261a571c48bfb2c99a0d119372a7` |
| 18.2 | 1 | 1 | 0.0 | 0 | `71543357913f4c21a0408f61e2d5cd3b` |
| 19.2 | 1 | 1 | 0.0 | 0 | `6240294b347e40cf96c88e885a3d1b09` |
| 20.2 | 1 | 1 | 0.0 | 0 | `ca4eb71ff64949d2ab0d18644e0c2539` |
| 21.2 | 1 | 1 | 0.0 | 0 | `b47c7ba34e0448729b0dd06e38affb4b` |
| 22.2 | 1 | 1 | 0.0 | 0 | `35cc063bd9184ff38ba8b29ccf0201af` |
| 23.2 | 1 | 1 | 0.0 | 0 | `e5802cdb0f544685964bbc5478bfb110` |
| 24.2 | 1 | 1 | 0.0 | 0 | `8339c91c37dd4fc9af2d278a752ad8fc` |
| 25.2 | 1 | 1 | 0.0 | 0 | `3d4b6a7bf02f4fb09fa343c35bd9ca9b` |
| 26.2 | 1 | 1 | 0.0 | 0 | `52319932e1eb48359f76dc5309529264` |
| 27.2 | 1 | 1 | 0.0 | 0 | `3b34ede42edb4a91bfd89810a78dcd04` |
| 28.2 | 0 | 1 | 0.0 | -1 | `7a3498e20cad4229bb3b1b6935c83fa2` |
| 29.2 | 1 | 1 | 0.0 | 1 | `f65870bcebdc4e2ea793ac3b2dd082ec` |
| 30.2 | 1 | 1 | 0.0 | 0 | `5473acd85ce64d58b9aeb82633d933d6` |
| 31.2 | 1 | 1 | 0.0 | 0 | `079146af8c3c45dbbb89f7c6f4a5e810` |
| 32.2 | 1 | 1 | 0.0 | 0 | `e6279c0f09e742db92ae69b3364122c6` |
| 33.2 | 1 | 1 | 0.0 | 0 | `7e4dda61bb784a869d2d1a85b6ac0208` |
| 34.2 | 1 | 1 | 0.0 | 0 | `cdfe1fdd18b94dea9cf03e07a1d79f4e` |
| 35.2 | 1 | 1 | 0.0 | 0 | `881885d649cb440286f66e34056a0b4b` |
| 36.2 | 1 | 1 | 0.0 | 0 | `852539b085e44751a7abd9b1f9953862` |
| 37.2 | 1 | 1 | 0.0 | 0 | `ca9cb7adad8546b2a14dc592e15db617` |
| 38.2 | 1 | 1 | 0.0 | 0 | `b60b71db324d400db0df74fafc5736eb` |
| 39.2 | 1 | 1 | 0.0 | 0 | `3c08a3bf3bf24040b0d56295eb4157f9` |
| 40.2 | 1 | 1 | 0.0 | 0 | `fbdaafefe7944e2991f6c8fd4b8c94d8` |
| 41.2 | 1 | 1 | 0.0 | 0 | `e5f9420663464c81b9cfa5d6312dd3e8` |
| 42.2 | 1 | 1 | 0.0 | 0 | `5093ea7726e445a7b8e2ea28511b4238` |
| 43.2 | 1 | 1 | 0.0 | 0 | `07ddd34858094113a50ccc06a4641ea9` |
| 44.2 | 1 | 1 | 0.0 | 0 | `b4e1c4d1fac94cdd864b4fae2c1ce13a` |
| 45.2 | 1 | 1 | 0.0 | 0 | `f42f811deabe4d44af9fa946148bbf18` |
| 46.2 | 1 | 1 | 0.0 | 0 | `92073964a6fa4b44ac9f81083b05392a` |
| 47.2 | 1 | 1 | 0.0 | 0 | `0c918fa1dc8a427bbc8e401717563860` |
| 48.2 | 1 | 1 | 0.0 | 0 | `eaadb67c1beb469b88f31d16254ec396` |
| 49.2 | 1 | 1 | 0.0 | 0 | `3d2093bf4ea84f24be2c1d276cf8e34b` |
| 50.2 | 1 | 1 | 0.0 | 0 | `ce2ba350074d4077af7c9a0eafb71328` |
| 51.2 | 1 | 1 | 0.0 | 0 | `f766c7979404434dbf50e380f46ae152` |
| 52.2 | 1 | 1 | 0.0 | 0 | `2a6fabc8b5964545b81d4459982160e0` |
| 53.2 | 1 | 1 | 0.0 | 0 | `04c3c3bf29ee490582bf8e119d76e1f5` |
| 54.2 | 1 | 1 | 0.0 | 0 | `49e78f3d848345e199f81c2e5d324aeb` |
| 55.2 | 1 | 1 | 0.0 | 0 | `aea934930c014ab38cb380ddedcea093` |
| 56.2 | 1 | 1 | 0.0 | 0 | `8880bf3f6a7c47e499056f237f46b8e5` |
| 57.2 | 1 | 1 | 0.0 | 0 | `2a6b2c7a12b544788275407b1e8fb71f` |
| 58.2 | 1 | 1 | 0.0 | 0 | `5a34db6f2cd1477db88b5500ee2ded61` |
| 59.2 | 1 | 1 | 0.0 | 0 | `523b115230b84859b951dbf594703c48` |
| 60.0 | 1 | 1 | 0.0 | 0 | `fee7242d7c69487c84dd62d1ba48044a` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 2c95514f61b641b9aaff0dfb0c7fb179, 316b2b56946c4becb8d373648915f858, d69f122486f548d6b1c3313b501e6d19, af9867cfda4d401385a87da565f1f3a4, 40e305f04bc64a7b89901e1cd28f59cf / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | 42efbe6fc4e443249430e72b4e57268e, e4a3079305404c13a1de6c3991c586b6, a3f904f17a004884936fed482455313c, 2d25cf8f73ee458aa971daa150a1f811, d42d2e2e16fd480ca0d2e1da58bf2a05, d19a715991084b058eb36a812f92e771, 579b10854047454fb1d40ddb95f4ec18, 4bcb88c53a104b9eb4de3432bf10829f, 0b0964ce7dc6460bb54ca2737c2a21f4 |
| repeated_stagnation | ineffective | 0.9 | acf3583620094b7f80ab27ac664f222c, 3a55c6b1ff1548cb98d56e29ea3b7299, 6aaef3e0fe9044979a0ed3ab9304b343, 42107a74f6a94d03b4eeff5decc13fdf, bb0d3d9273cc46f4b071e8752be7e78b / action:88dec47c43791522 | 5a402da4097d4c57bae6a0125e9a2950, 3bab2fc0b4ee4737ba7363b16211e720, fc8a286381ea42b5a5c7f73a4d8b3876, 7f60d55c4978456182b3c63bdb7255c4, 1f221d26992346198138b9369f4600a0, ec8ebde87a874939b5db25d77456a90a, 97f7276707e447baa8e98eb5471c0667, 862e7cd467f247efbcc4aeb241326e3f, 1553f175d2fe45068ac6b55b37a8706b |
| repeated_stagnation | ineffective | 0.9 | acf3583620094b7f80ab27ac664f222c, 3a55c6b1ff1548cb98d56e29ea3b7299, 6aaef3e0fe9044979a0ed3ab9304b343, 42107a74f6a94d03b4eeff5decc13fdf, bb0d3d9273cc46f4b071e8752be7e78b / action:88dec47c43791522 | a723fefecbb4442bab6cb8b6c0b59aa5, 3bab2fc0b4ee4737ba7363b16211e720, fc8a286381ea42b5a5c7f73a4d8b3876, 7f60d55c4978456182b3c63bdb7255c4, 1f221d26992346198138b9369f4600a0, ec8ebde87a874939b5db25d77456a90a, 97f7276707e447baa8e98eb5471c0667, 862e7cd467f247efbcc4aeb241326e3f, 1553f175d2fe45068ac6b55b37a8706b |
| repeated_stagnation | ineffective | 0.9 | acf3583620094b7f80ab27ac664f222c, 3a55c6b1ff1548cb98d56e29ea3b7299, 6aaef3e0fe9044979a0ed3ab9304b343, 42107a74f6a94d03b4eeff5decc13fdf, bb0d3d9273cc46f4b071e8752be7e78b / action:88dec47c43791522 | 96e038c01070480d9071290fcf1ef07f, 3bab2fc0b4ee4737ba7363b16211e720, fc8a286381ea42b5a5c7f73a4d8b3876, 7f60d55c4978456182b3c63bdb7255c4, 1f221d26992346198138b9369f4600a0, ec8ebde87a874939b5db25d77456a90a, 97f7276707e447baa8e98eb5471c0667, 862e7cd467f247efbcc4aeb241326e3f, 1553f175d2fe45068ac6b55b37a8706b |
| repeated_stagnation | ineffective | 0.9 | acf3583620094b7f80ab27ac664f222c, 3a55c6b1ff1548cb98d56e29ea3b7299, 6aaef3e0fe9044979a0ed3ab9304b343, 42107a74f6a94d03b4eeff5decc13fdf, bb0d3d9273cc46f4b071e8752be7e78b / action:88dec47c43791522 | 051053d484884e9292b48d139eea444c, 3bab2fc0b4ee4737ba7363b16211e720, fc8a286381ea42b5a5c7f73a4d8b3876, 7f60d55c4978456182b3c63bdb7255c4, 1f221d26992346198138b9369f4600a0, ec8ebde87a874939b5db25d77456a90a, 97f7276707e447baa8e98eb5471c0667, 862e7cd467f247efbcc4aeb241326e3f, 1553f175d2fe45068ac6b55b37a8706b |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `13552868d8be4b1c83844aec40c94c0f` / `gga-1:blarglike:40` | 4a2133c69d334dee94fd3e24398fdc70, 48769f88bc8d4a048424a6df4b3ced55 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c700434ba727495fbc680237fcea9b2f` / `gga-1:blarglike:48` | df2b82e7e583427b942f2b1acd5de737, 36c249945ea74433a57382511998562d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `95dc6218483f46378e37c2391baa61cd` / `gga-1:blarglike:52` | 1a4c7dbbe07f4d10965f7804590d9468, 84f4b713cd09431cab5b03329f79fdf5 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `0d4abf80c38b4470ba1179fead464bf7` / `gga-1:blarglike:60` | ace78d93a26e46efb5401e132acbdb03, c827f8e6e6aa443f98153044f144f8c7 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5ed6da0ddf57405292e07befafae9940` / `gga-1:blarglike:68` | 721c6b2b04214f0eb60d5384b26306fe, e726b777729c4d5481df23409b3a8e77 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2e1ab489cdfb4759a898019b5b984466` / `gga-1:blarglike:152` | 0fc6a2b537124ce08a211c0438fa684a, ed270f479b7142419e9fa5ecb1fcb6ba |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `3f43c70471ea4f38ab3866cb23f96588` / `gga-1:blarglike:156` | 1a519638affe4a3599d88d71f69a3c47, 82199150604e414ab120c2cb09b57433 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `abfd22d3429f42dead2fbf3477321fc9` / `gga-1:blarglike:244` | 03fcf2cf53aa4bd8a150b5bf67355653, d88103b34a92478083c6f6f6c1dcc57f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `59a2d9c2f91f42ab8da331269adbf5a9` / `gga-1:blarglike:252` | d06fd48bebaa456dbc0d5819cc1e2e50, c45884cc6ddf4c189f049e951f79192a |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6279f8fc1d294f0abcf48b0af39df442` / `gga-1:blarglike:284` | 1a796c1ff105461ca296a58b1b8bce86, 075c45eaf48b440cb15c9be829a03884 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `0a023efb556049168f8b35cb4969c688` / `gga-1:blarglike:292` | 3b443c68ea264489ba20624863fa5ac0, bdf3ec11f19b458e9118d62077df5873 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2eb7d1500d894cc9adbccbc6f8475715` / `gga-1:blarglike:384` | 82d99d64c6764779944376cddbe49d0f, 3cb626f5f9c244749746fe0eea848554 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | 4202e429205648deb883d3ec1c2a8c0f |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=183
- **Strategic LLM:** insufficient_outcome_evidence=5

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 1 | 4 | 4 | 4 | objective_model_unavailable=1, another_strategic_request_selected=2, discovery_retry_cooldown=1 | 0 / 0 | 4 | 0 / 0 | 0 | measurement_applicability_or_extraction | lifecycle_state_not_applicable:uncertain=12 | 87c071d8009542d6858d68efb902b579, d446d400def34510b1410d84c8f26845, 95ca581994754ddd8def9ad7d78d3765, 21d5828bff264f2584f98108ea97a759, a13a166f5d754788be2623226785b9d3, 9ef7fcd1f1b64771a0cd1d821ec00666, 5918ae2f2b1e47c1b44077fa041b6c1c, 72d5605e7ab84c4b9a91a63e7e02ff49 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 132 | 6 | 110 | available (169) | no_positive_active_gameplay_evidence=166, two_frame_activity_or_title_transition_confirmation_not_reached=166, no_confirmed_post_dispatch_gameplay_input_interval=162, feature_frame_not_fresh_valid_or_same_episode_scene=152, current_terminal_loading_or_overlay_evidence_blocks_active=44 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_1209_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 2b475994202949919e71f973050fbd5e
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 8 times through 1.8s; refs: e086451f3ff44505b68fc4518a27732e, 01ea4ff1f3c445b39db085701e2261f2, a5fd10d445654509b923b59c23a251e6, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: c02897fd461d4b238806e9772fb77381
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 59.6s; refs: 87c071d8009542d6858d68efb902b579, 95ca581994754ddd8def9ad7d78d3765, 21d5828bff264f2584f98108ea97a759, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 08edc0a6e7004e2fbd8dca588c45e7e1
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: e83ea9e6da864ad089cceea0033b046f
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 7041ea51125d4f3196390832996ec536
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6b99290950e04ff9a9630a0932399728
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: ce11ed992bea4e06866519f90cd2224e, e798c1dac5ff4499a570bd96b0a0c3a4, 9529933650864fd889ab981ec99b602f, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: e314ddbacb714420a83d2f7d384154a5, a41b50566aef4d5c94f554bb5537da59, 88fab80160e148528bec985a20836c53, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9e2fe219fa794db4ad15fa362ee68d42
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.30, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.3; entities=[]; refs: 10bd1072c59448d880d4c4fa39808b64
- **1.20s | G6** Action trial ended: 360f5bfbfb784d2d8bd68adc3e313155; obs=gga-1:blarglike:24; refs: 4417657b36114437afe90be0c8f27ce0
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 7cab86d802a54ec587dad22640e2e25e
- **1.40s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:8; refs: 1d83bceee8354c25a055419596752574
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: f0abdd7de0ae4b76b4c5c60d0b120aba
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: fc38114066704aa09cf4d3b5d94e757e, 36e5cf421aaa46528bc6e448f560d7bc
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e5abea613f804e1eb610cebc4886002f
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 7749f228a4c24fbb999f00657905fb57
- **1.80s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:28; refs: f9fd16a110e94032b1c9a00057d88d95
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.0; entities=[]; refs: 30b745ee641b430189737f0ddf1e97f2
- **1.81s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:32; changed_cpu_decision=true; visual=unclear; refs: c84a555f2e6846c9998550576a1a5d44
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 2.2s; refs: 246d1d4911634fdcb749a7064056d89d, f1bb941b3b3c44e48f45ac67fe7c6f8f
- **2.00s | G6** Action trial completed: e1124b29403748feb515401a97729095; obs=gga-1:blarglike:40; refs: a3f904f17a004884936fed482455313c
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 3 times through 2.4s; refs: 8a6c403bec404957a8cb70b98a0ef896, 6604b816d2b44fd083d146048c6a170c, 08cb4aaa27e54f2f80a588853e75d390
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 5b1c03a4eb5744eaa6f7f7d1c50c9240, 330f5dbd03bc492bac440bf29f5bf50c
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.00, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.0; entities=[]; refs: 3896a8e023f849dc8e2b80e8754f7ae7
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 41d5db580cbb496b8f15489816352364
- **2.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:36; refs: d4a05c160c4947a5bba43074f6081444
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.00, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.0; entities=[]; refs: d41faf072b0a4527ab1a476b14b4e50c
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 2.6s; refs: 49114131b1fe4b469a312be12463b010, e297b75d82ef41efa092676be0a6aa45
- **2.40s | G6** Action trial completed: 36bf649f3ad14f48adc6927625331ec0; obs=gga-1:blarglike:48; refs: e6e33845c9af43e996bda17e1d3738ee
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: fb246a58200246359dd27059add2e543, 957bc113664e41a88fceacc5b0bc1b0d
- **2.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:44; refs: a08ba17fa7be41db991e8e8139486a9c
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.00, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.0; entities=[]; refs: 32dd02b0fd054da9a9e7d4edb85a26df
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 874703dd29434a7793500524c1cd36ed
- **2.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:52; state="uncertain"; refs: bea6a722d1d243348574f6cd49053a83
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.33, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.33; entities=[]; refs: b3bd4c6f930a4b1c83e4cf20cd5fc2e2
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 3.0s; refs: 54fe122684e643669e9719c70e4c1d3c, b63a9004d34343d1a227e54a001a65cf
- **2.80s | G6** Action trial completed: b80ce271818a4da1be8af77d06b4dcff; obs=gga-1:blarglike:56; refs: d42d2e2e16fd480ca0d2e1da58bf2a05
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; repeated 14 times through 5.4s; refs: 793a67a2d6da41d49da549ab2f917846, edc2ea2099c54f7299091e66bee1b05a, d4ebadc9ca744982bbaa3b68677512a3, +11 trace refs
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 7.2s; refs: a90af38567ea49b68ac6706966700d93, 27a5f74a833b4fb189fbf57e7dbd2bc4, c6e22a9c83d9499aa29c7bf208da73e0, +20 trace refs
- **2.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:48; refs: bb22af11857d45f1a4d3af5911244f42
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: caa7d25c45834005880c17134896dbb3
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 3.4s; refs: 6418bb419ba4479c856cf0c877e4f97e, 3630b4f4cf2a4b3e9f31bd2ccfb71051
- **3.20s | G6** Action trial completed: 79435c44200e40d5882d88cb1e17e298; obs=gga-1:blarglike:64; refs: e612b837bf414c72a990b3442259729b
- **3.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:56; refs: 631e8c55275143dc829b600ae9b50cd1
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.55; entities=[]; refs: 6ba2583af39f41d6b69c830c4810ff08
- **3.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:64; refs: 20551fefd3424d649cb3aa3955a9fcea
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.36; entities=[]; refs: a0dd623e400849538bb395d1ca2b4d37
- **3.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:72; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 4.2s; refs: 0b66011fb942466f85238eb8fb7ad371, e1d524810cf74967b30d310819817158, 851dc98e094e4e2dba3999a6c4704799, +1 trace refs
- **3.60s | G6** Action trial completed: 2affd5dea45742d1ae4733547f78d52c; obs=gga-1:blarglike:72; refs: eb17d27c114542bc864d672d10b2781b
- **3.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:68; refs: c5388678d9e8458b8c0eea65565d31e7
- **4.00s | G6** Action trial completed: 42969aedccb04a14b24f9830b078b823; obs=gga-1:blarglike:80; refs: 42ee570172e34b4cafc8be4ab8fb7c99
- **4.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:76; refs: 94665bdac84c41ebbc091e35c8cc8db0
- **4.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:88; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 4.6s; refs: 29683921e85741c1940c6e3222044dbd, b9d2b4a73d664029bf668f4fe583ebbd
- **4.40s | G6** Action trial completed: 56b8b5b8c3a840c39d901695ef7ecc03; obs=gga-1:blarglike:88; refs: 7837cb6f3afb40e783287906d30a420a
- **4.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:80; refs: 37d4e6a34ecc45b2a8dcb31030c3b833
- **4.41s | G3** Tactical recommendation selected; obs=gga-1:blarglike:72; changed_cpu_decision=false; visual=unclear; repeated 13 times through 9.294180192053318s; refs: 36fcde8847b84381a67e401c4e9f84d7, 29fe63b5571c40fc9c78aa5070ffe514, 13519226b4e24f41a99d1b7e7aebe532, +10 trace refs
- **4.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:88; refs: 3426912f373047c4937b7b2e189c850a
- **4.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:96; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 5.4s; refs: 3c064b9cf3924750a510a64dc8739a68, 1e876364b62145b4aa7c25d50cd38cb1, baed69fd036946bdb08048acea2e7d24, +1 trace refs
- **4.80s | G6** Action trial completed: 6fcd757b7bd7416eb757549305f14e4e; obs=gga-1:blarglike:96; refs: 680608e532624e09b7539d8f10c29de7
- **5.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:92; refs: e9d6ea080f17490eb3d3e706ecf27d15
- **5.20s | G6** Action trial completed: 675479ac9c84428691a6bbf68defd196; obs=gga-1:blarglike:104; refs: a9156a1424354e9e97d10388eb6dd594
- **5.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:100; refs: 43d925d361124c8889ed9a07eb52cf1e
- **5.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:112; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 5.8s; refs: 89479728c925499cb0f35ae498f38eb1, f589c0a3c2c3426c88fdaecd096d20c8
- **5.60s | G6** Action trial completed: 30a28165a15c42b69d9c1770534b5609; obs=gga-1:blarglike:112; refs: ee5382905c3847e8bce769dccd32913e
- **5.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:112; state="active"; refs: a5cae6e005484ee98ab60f83c182b693
- **5.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:104; refs: a56321a580d247cdb53f4bf12ecb0570
- **5.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ba5591957d9c4d90b665e055881910c9
- **5.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:112; refs: 948bddfc399e4fc3a9ac1ce87d8d98cb
- **6.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:120; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 6.6s; refs: f5592ef5fca5432ebb0f64b31d5365dc, 29e5ef6f9f8e43bfbda4e39a83ca1649, 5d919e1957db46048db2b3f0e98bf8ad, +1 trace refs
- **6.00s | G6** Action trial completed: 6b4515b928804225b7be71fed537d261; obs=gga-1:blarglike:120; refs: 9217d26d1d62469b9d825b3beb67812f
- **6.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:116; refs: b5a9e5b0679442948e265949b82692ba
- **6.40s | G6** Action trial completed: 491145d206634a40ad104d0ae9995bef; obs=gga-1:blarglike:128; refs: 48c9f6a13ef94995a3fc1bd30994c82a
- **6.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:124; refs: 19c49162100649e1b092a45a9ed8d2d0
- **6.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:136; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 7.0s; refs: b215012655ac471ea7e23fd651cdf301, 56421b51dc094158b93d23bc33418536
- **6.80s | G6** Action trial completed: 8bcb11c7afbd4684850833b0d5432c99; obs=gga-1:blarglike:136; refs: 8a0bf9b2a62d44e585a24f90a72f572a
- **6.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:128; refs: 62d18812173149469bdec08bb389dccf
- **7.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:136; refs: f935bfbbbc7c45b08a6515f629a08211
- **7.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:144; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: e062757e27df410db6c978d536ddaecf
- **7.20s | G6** Action trial completed: 162b52a477a64ef69320784eef41d185; obs=gga-1:blarglike:144; refs: 8edee5a10ee64834a700e5863a46214c
- **7.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:144; repeated 2 times through 8.8s; refs: cfd0d053a3354130bb85b5a163b4d7c6, aed524d8414d471886be488de71026a1
- **7.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:148; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 7.6s; refs: f69628cbe9c141bb9f2f027f3a1c9fb3, 4585b6d0e8db46ab97127f137b7e8891
- **7.40s | G6** Action trial ended: 58358e2779e94f919a350322086ddd30; obs=gga-1:blarglike:148; refs: f9e1deac4465487d9ddaa5c81f176945
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:148; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 12.0s; refs: bf5f6daa01114634b74bdd18b28f84d2, 056b839c9e3b4cee8a058bc5a648a1c3, 4af0d97d24234758b5584093dfee5d0b, +21 trace refs
- **7.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:140; refs: 3a7607e6ea944550a53f9502744a6946
- **7.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: ec6e48aa494d410db54a8a1b30be96a7
- **7.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:148; refs: 5120a8fad9e9410499a19de7aabdd0b4
- **7.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:156; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 8.0s; refs: 118f7772e19645b58949c72f83c29db1, 6f1cbd7ea5b14757847e00e1764cc7a0
- **7.80s | G6** Action trial completed: 4f4af9f309aa44e994bc8ed3f8a0ba96; obs=gga-1:blarglike:156; refs: fc26717457bb47d9a716894e54e07702
- **8.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:152; refs: ee3b077f137d4d02bfd0b0e09584f3f1
- **8.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:164; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 8.4s; refs: bfc30cdb95ab46ccb58f4cdc80811f00, 47273de2403845869c8cd4780f0dee76
- **8.20s | G6** Action trial completed: 4bf3dece2dc644cfbfea95dbcc42d072; obs=gga-1:blarglike:164; refs: 99f99064a5cf4ebc86872a3122492f55
- **8.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:160; refs: c2298d3198344ff1b62d0ad381141aa2
- **8.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:172; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 8.8s; refs: a961c7c2a419421bb89cb2e6c14c31dc, 108bce876e5e4a038105fcfd407ae760
- **8.60s | G6** Action trial completed: 795ccaf1525446f9bfdb6907cdf02517; obs=gga-1:blarglike:172; refs: 5e95734b17fc4128943e2e40de06f649
- **8.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:164; refs: 439ffb8256ff47dfa42d1fdfbca8aeb2
- **8.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:172; refs: 2d1a79608323470d8bc7fd383f699e06
- **9.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:180; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 9.6s; refs: 01bffead8461496d805150dff2ee0e7b, f748dafa42ff4b6aa7c6c6567a52b41d, 17cdea901be74fa1a1c7ef9ef56ab0a9, +1 trace refs
- **9.00s | G6** Action trial completed: 696727f02ce94fdf8dab7383167026df; obs=gga-1:blarglike:180; refs: ba6c9a825e764d8482b7768fab1d2fd8
- **9.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:176; refs: b7c913559a774fc4b6fac1dcfbc5595e
- **9.40s | G6** Action trial completed: 659890cac7054fa3af5fbcf64c0c4089; obs=gga-1:blarglike:188; refs: 40deccc127d54391a8aff536a204d787
- **9.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:184; refs: 86f5a1cccec84280af72dc1bd5178287
- **9.56s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:148; repeated 263 times through 80.12138194800355s; refs: 5368b17b5e644d67889d6928b737e656, 09bb64f7cf28497ba0018f6d0bd93f22, dd13ce10e3004c85a81fa47ae6997ceb, +260 trace refs
- **9.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:196; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 10.0s; refs: 2abb133397c6436b961e87a6200d36ad, 419efd4c1210441a8095a58a9658040a
- **9.80s | G6** Action trial completed: ce9a25621b1349cda55de471d2d085f4; obs=gga-1:blarglike:196; refs: 64e1bfc303fa4a4b8084fffe1d4e1e82
- **9.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:188; refs: ca92467a99854bc6b945d74ea2e2ecd3
- **10.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:196; refs: e5ce87899755429bb9efa2df40464b39
- **10.11s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:156; repeated 61 times through 49.25701104605105s; refs: 2394878ae15f4e82bba72334d6db3790, 14b4fd870dff4dcb9d9ed92ca8c19ca4, e834b2cbd915493c99c35a6287884909, +58 trace refs
- **10.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:204; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 10.4s; refs: 908e547367354f8b8a04f7c294d9984c, f14721633de742e6afab27b5d08df292
- **10.20s | G6** Action trial completed: fc1a21ddf34448bd8329e6aff6a30646; obs=gga-1:blarglike:204; refs: 8f1622ecdfc9492e8627d4865cea6542
- **10.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:200; refs: 8daa8d9f1147410f8d264860bd463662
- **10.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:212; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 10.8s; refs: c34ec52a58fa42e1ba0a62f22d181420, 1c627ef9d5524cd7847c9273c4d9d877
- **10.60s | G6** Action trial completed: f5047da9449f4076a4d0ea5b1e317e63; obs=gga-1:blarglike:212; refs: 53158fffafb641a79d45fa318ca0283c
- **10.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:204; refs: e73772c602034cccbf65132a783c0d02
- **10.67s | G3** Tactical recommendation selected; obs=gga-1:blarglike:164; changed_cpu_decision=false; visual=unclear; repeated 14 times through 15.88986992801074s; refs: 96e2b18095cf464282939c9a1aa219d9, f6243cd453ba4af0bcab7a3ff0dd9089, 9eb8be57a50749a6b24b8d4e56804b62, +11 trace refs
- **10.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:212; refs: cf62b3e56cbe49f48bb879412a18bd56
- **11.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:220; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 11.6s; refs: e0055f63d0024f339b1fccd5ecb98bfd, 30d61a92c9d64943b290d1b27ee6ca56, d0e275938bfe40bda22173a978e7a752, +1 trace refs
- **11.00s | G6** Action trial completed: ed9aac5df7f549878d04511a5b1d2f75; obs=gga-1:blarglike:220; refs: 98db7dac172941849e7b336852eae5f5
- **11.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:216; refs: 9e4b80454ba1406bae668af2e70414d5
- **11.40s | G6** Action trial completed: e9cd20f36b844586909a45b1e2be0a17; obs=gga-1:blarglike:228; refs: 01a3b8be87724c78bd92b2fe5ec361f7
- **11.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:224; refs: fe74e2f9af8545aca4c74a51cdd228a0
- **11.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:236; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 12.0s; refs: 2f115626c73b45cdb55237a5b561b5e1, c692eee135b54b409f4c1083f1dacd90
- **11.80s | G6** Action trial completed: 02e6b0bee158447786de642b55127b79; obs=gga-1:blarglike:236; refs: d5a03aaa831d40e2af1d51a822d5dbcb
- **11.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:228; refs: 83fc2d212fd84e069e2bf6792d658522
- **12.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:240; refs: 54cc1825d31f4a2b80ba977be2e35a29
- **12.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:236; refs: a1dbfa71ae6d41dbab3e4eee13353b83
- **12.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:244; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 12.4s; refs: fcd9d2dfbb524a4a8cb83b0aab0a7966, f36edecdfe4b4fcbbf8574429a4f1e4d
- **12.20s | G6** Action trial ended: 5ddcc54825ef4c5e86df205391ab86e4; obs=gga-1:blarglike:244; refs: 87f84f1fff1c423c8edf54fa4141690f
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:244; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 13.4s; refs: 7b77038f41db4d42b9cf7aa4d1e27c8c, 40c54ce3098d41a3b2b5318125308cdb, 09faa7e9a44241688f5155022707a0f6, +4 trace refs
- **12.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 9fcdcd216fe7498681f909eb8d6cbf17
- **12.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:240; refs: 3f7fb99182184f0f87e0006ce8633688
- **12.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:252; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 12.8s; refs: b26003101fdb4e4ea36076c78ea82381, 448c8d8136a14143baee1392422ad84b
- **12.60s | G6** Action trial completed: ec35e6883faa41e9a353f3977b59110b; obs=gga-1:blarglike:252; refs: 4077ee90611945bfa0dcc22d047d1d1c
- **12.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:248; refs: c6ba6d0c8e38460fabb820593880d4da
- **13.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:260; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 13.2s; refs: d8ab934b5c364648a6b762e3d72cb022, defb4911effb479bb079174b7f1d23c3
- **13.00s | G6** Action trial completed: 15d739d333a34d129b278c9299f7e9af; obs=gga-1:blarglike:260; refs: b365b05c842546fa9dba7f510749198e
- **13.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:252; refs: 5784dd382d33488ea09ce7f395b42e75
- **13.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:260; refs: 3a92531a5678434b861b1e31c414139b
- **13.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:268; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 13.6s; refs: 907cb6d660054639a53394331a25c167, 1e2c6fc1218d402a96ce7e3f3ee6cd7a
- **13.40s | G6** Action trial completed: 05717a7c8844453ab82ab0f172f336df; obs=gga-1:blarglike:268; refs: 5dec1c1ba5e843799d3dfacc66822cbc
- **13.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:272; state="success"; refs: f6dd3bb999b64d1cae37b3fd1c4a3386
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 3baea6172c8a4697abc3fbf4990f800e
- **13.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:264; refs: e55dff732598424c96076ff02464c7ae
- **13.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 119814b0003d405b8f24e0dde2dc3a08
- **13.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:276; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 14.4s; refs: 2a03f1879e2c4288b8d3d3f97c132dd8, 0bb7473f666b4fe3b3186e4832b3dccc, 317f74a337aa4336a2e00a7e369f240c, +1 trace refs
- **13.80s | G6** Action trial ended: 5a4cd268b5874b4f8fefce4af47d3498; obs=gga-1:blarglike:276; refs: bed56258597446b5a3a64b281b1e6a6f
- **13.80s | G2** Lifecycle success; obs=gga-1:blarglike:276; state="success"; refs: a8ed0f47243b4823bd98c5afa813ba56
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 14.6s; refs: 9764f610daf342aea2cfd3623ec794f1, 5b3d0144d3634e44bb1b85f098e98933, 58846aa60a0e4c73b96afdc13d8d13c5, +2 trace refs
- **13.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:272; refs: b2cc08d601fe4e37bf8893dcd201f4a4
- **14.00s | G2** Lifecycle success; obs=gga-1:blarglike:280; state="success"; refs: f63810ad99ba4dd8ab4f600572a06407
- **14.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:276; refs: 15c8d91fff774a4fb4d6be0ffa999f4e
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; repeated 3 times through 14.6s; refs: 6b1d9cd310864047895600968ffcf833, a15c972d191042819a06319367a57e07, fee61ae3d3334e28855e6365f63dc66e
- **14.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:280; refs: c856fbd73365413387427200f29119bc
- **14.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:292; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 5 times through 15.4s; refs: cac7ff3d3a5442be85fdf2a05d35330e, 491a9c190e854868920e0d62b74027b7, 6d0e4dee3bc0459da2a068d716ecd58c, +2 trace refs
- **14.60s | G6** Action trial ended: b6319724d52f464aa962ef40e285b2f0; obs=gga-1:blarglike:292; refs: 93e7a56a8b3f489faabb96ea66c51dd9
- **14.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:288; refs: 1e1e94cb3a98486c87b438114e228416
- **14.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:296; state="uncertain"; refs: 8ed016572bed4e55b1fc356b81d61113
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 22 times through 19.0s; refs: ba927f769cee4693ba76e18706ab47db, 41964d5a06c44873a4552cf2dc6f4c90, cc20a1b73e7340ad8be1652f2bdfba20, +19 trace refs
- **15.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: ee51ecc2fa9b46ac8180d9908d5113be
- **15.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:300; state="uncertain"; refs: 17b56dda251a4fbfafeae408362ec573
- **15.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:292; refs: bb3923090d964141bba4208908c16b96
- **15.20s | G6** Action trial completed: f57b1251099a4fceae8396015acb90ef; obs=gga-1:blarglike:304; refs: 579b10854047454fb1d40ddb95f4ec18
- **15.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: 1c9a08ddae064f5bb84845f4e0eb2ba4
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 345276a3102047848aa8e95abefcacfb
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 2c20f55d93b84cbbb03a225fb55a6d09
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 075496bb49784e7a9ee43855168cee03
- **15.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:312; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 15.8s; refs: 053ea8982a60440ca4b81abb6a59a51b, be8cc529a0184574809f9a4a45b4d41f
- **15.60s | G6** Action trial completed: ea0bd89d132d4d34bdeafaf769ea2f53; obs=gga-1:blarglike:312; refs: 0b0964ce7dc6460bb54ca2737c2a21f4
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 1145eaa7d5604e2c855ea8f241d48114
- **15.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:300; refs: 7eff6d37e58d44458736773c8dd09e66
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 1039fc3a78c54197beff3a651db9d9e3
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: a239b92b76aa4d4398d69c2ba3eff7a2
- **15.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:312; refs: 312e8d7e17c84158a3b339fe28b10c8d
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3874, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:3874"; player_identity_confidence=0.54; entities=[]; refs: a83d68e466d74c1886609a2cf6eeac9a
- **16.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:320; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 6 times through 17.0s; refs: f617c6913906490694ade99565445fea, 2350aae7abdb4a5da51cc87c7b7be06e, eda428e5e0cb4863abfa4e719eb7cdf9, +3 trace refs
- **16.00s | G6** Action trial completed: 552358b37a3746338ea2c6e0bcff5b47; obs=gga-1:blarglike:320; refs: 0a4d21acec52430b96a8679909f45c29
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; repeated 15 times through 18.8s; refs: d0f362ae7aa342b588f75a885b26803b, a6354d18c9fd4453a0cedbec10a7d5f2, b74e7dc147ef445a8298f502ebb556fd, +12 trace refs
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3874, identity=0.50, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:3874"; player_identity_confidence=0.5; entities=[]; refs: 5fef65da80174da5b91c4417b3c4a8c6
- **16.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:316; refs: 4462dc6a165a498f8e36916696c922f9
- **16.40s | G6** Action trial completed: 6c3a80d8209f4f1d9cd4945fe38249e0; obs=gga-1:blarglike:328; refs: 41b754fdb52a43cd9dbe7d9a9208fcc7
- **16.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:324; refs: 59fead25cd7248d3b69777ced14b7d15
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3874, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:3874"; player_identity_confidence=0.47; entities=[]; refs: adba896003f5480d882c8f5fb0aae9dc
- **16.80s | G6** Action trial completed: 24186c451e0d4cbda0afe0ea0e38e352; obs=gga-1:blarglike:336; refs: a7be7f59611e40bd83c642fd052e09c4
- **16.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:332; refs: ac33aa1680fc4accbf5ffed684063fe1
- **16.99s | G3** Tactical recommendation selected; obs=gga-1:blarglike:256; changed_cpu_decision=false; visual=unclear; repeated 3 times through 17.81136534595862s; refs: dd028236d0bb4b1384e7d8ba70f77cb0, 65a2f34f4b2e4f25971656b66b9e34aa, 5ce291e541bf4f73ac463d92c82555ad
- **17.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:344; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 6 times through 18.2s; refs: 38604f43f07b43988c7cc556c0168a72, 509c472470344676a9826666fa1f0e0a, 464f7f82e6ca4347b7773f1a43090594, +3 trace refs
- **17.20s | G6** Action trial completed: 6946df44a3bc47dca7e5ca71e0b6eb73; obs=gga-1:blarglike:344; refs: 71f07df710284d38bdabfd66ac6033e5
- **17.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:336; refs: 4d08bad0019e42cea248412f56fac2b5
- **17.60s | G6** Action trial completed: 9dadedd5bbef476daeffb61010dd7518; obs=gga-1:blarglike:352; refs: cdf9a1ff485b45cab54aceec51cf82d9
- **17.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:344; refs: 5850a7ac4b2c4396a95818772256df03
- **18.00s | G6** Action trial completed: 02ea25d52e31478abffa8ddbd4535bb6; obs=gga-1:blarglike:360; refs: ca6ab9f30d994cf0ba83c5fed32dfcbd
- **18.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:352; refs: b0e8edf49a6c45d79692012d9339818d
- **18.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:360; refs: 965d58690bdd4979946ec56e62d42f95
- **18.36s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, gather nutrients from flowers and batteries, and descend stairs before the battery runs out.', 'source': 'documented', 'evide; obs=gga-1:blarglike:8; reason="Initial screenshot is a title screen; first actionable step is to begin and inspect the active dungeon."; refs: 54b2029a05f24c438551b55ee4446aac
- **18.36s | G1** Objective validated: Traverse the turn-based dungeon, gather nutrients from flowers and batteries, and descend stairs before the battery runs out.; obs=gga-1:blarglike:8; refs: f64e8795e66346bd806c1a1cedcdeb71
- **18.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:368; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 19.0s; refs: af5bed1470904e1d82c9365e080fcefa, 608f2df9a3a1442f94ee2ed58d683334, 070a0e2294a64276898af0c6d7a47b67, +1 trace refs
- **18.40s | G6** Action trial completed: 04149f3a52034bb48f081cddd80bcc87; obs=gga-1:blarglike:368; refs: c438dab41c804bababf42dcd3187b3ec
- **18.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:364; refs: 16e0f64d7d1a46a9b0990d428b11f8de
- **18.80s | G6** Action trial completed: 519d8d71fe2841f3a0b6c10fb1c6bf1d; obs=gga-1:blarglike:376; refs: f7e2d9cbed574ad18fef182b9cb1b950
- **18.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6fe5c952a9804bd6b9311f2f1a5ad123
- **19.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:380; state="active"; refs: db44a99c61e74daa968755375aa12f48
- **19.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:380; repeated 2 times through 20.6s; refs: 1dd507f0e451480480f3ccd60a2362cb, d51bd35ea1c949409016f9b9ff678ac5
- **19.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:372; refs: 69428027157b4f2e91989f16878e77f6
- **19.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:384; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 19.8s; refs: b5ea6c057a3d4926a8c3db73ec038208, 9d04cdb1d48e4c32b90a739baa082c44, 4f11d868f2ab4906b57a4dcb4c999f75, +1 trace refs
- **19.20s | G6** Action trial ended: 679d2e5a500947d7afbbf86e94f70e38; obs=gga-1:blarglike:384; refs: 43aa4abdc7d5444e97d324f7e7da0e1f
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:384; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 34 times through 25.8s; refs: 9fc1c1be3b72498cb0268dceecb80bf4, ba3a2934c55b4d6b97c5a7027c71bd48, fd091bb5df6641d2badba58010cadb79, +31 trace refs
- **19.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:380; refs: 844333a3c6d04837ad5191739bf22b8e
- **19.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: cae47533b9b14adc9568e25895ac4afb
- **19.60s | G6** Action trial completed: 232d8a71511642eb83b684c473d31e2b; obs=gga-1:blarglike:392; refs: 24715aba6b714425bac93e194f2f2126
- **19.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:384; refs: 2ef9cc293aa841cdb12c7460a0c6941d
- **19.75s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:296; changed_cpu_decision=true; visual=unclear; repeated 12 times through 24.91773496894166s; refs: a5c780f96fde4998981bc66a80ab7b80, 2c45a103b5274e6d9a91e878ee1db730, 5a188f82675b4927920d2fa7d3b7e316, +9 trace refs
- **19.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:392; refs: 33173b88418348c096c9798e45078cd3
- **20.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:400; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 20.6s; refs: 3ea8c72ff0fb42849e0518dbe6e95792, f031a7a2129e4d3986e0429ef2983656, 962a82bf629c434bbc3560e6fdebb2c2, +1 trace refs
- **20.00s | G6** Action trial completed: bba8fcdc64f44c29a008541c520d9d0e; obs=gga-1:blarglike:400; refs: 798a2334d207471eb85008384f17c00b
- **20.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:396; refs: 0d4fac68d86849e093175f477a66938d
- **20.40s | G6** Action trial completed: 9cfdca99e4464ac59b752fd00c620aff; obs=gga-1:blarglike:408; refs: a5c244a3bb584aa39bde773e93229b77
- **20.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:404; refs: a5bc4b39829c42ddb021c781d151088b
- **20.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:416; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 21.0s; refs: 679eef77b511472eba1cac7dd283ac98, c4bfdaa235954223937fc307d97a8e03
- **20.80s | G6** Action trial completed: fd04e0504f0648959e87c63c09d7aa07; obs=gga-1:blarglike:416; refs: 5e2af4a58001414fa9767b52b0035b3f
- **20.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:408; refs: 7e1440879cb646bc92559e28389a71e5
- **21.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:416; refs: d1666d35a69f485eaa5c0a38e02886a3
- **21.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:424; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 21.8s; refs: ef33b1340379433891e381aab990eb4d, e34d153398a44185ac4fef4c76ec45d5, 1bfb21fa44264245a25a68d65bb79b6b, +1 trace refs
- **21.20s | G6** Action trial completed: d8258db80684489880193169282b6b11; obs=gga-1:blarglike:424; refs: 8a6c204842194229b59df8ed7c13efe5
- **21.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:420; refs: 6043886a56b841bf834860505b58229d
- **21.60s | G6** Action trial completed: e6e4722c8ba94d27ab7d94143c4de965; obs=gga-1:blarglike:432; refs: 6afedfc5dddc4e1888eea338a27d4cb7
- **21.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:428; refs: b3797802672e4785b801063ff40e529f
- **22.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:440; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 22.2s; refs: 891278c7f5434b01a8f4b26b5009ebf5, 9311a4d0564741b3ab79de2e0fb6e149
- **22.00s | G6** Action trial completed: cb5ee4a0374d4a4d9e6ac5be54406ab0; obs=gga-1:blarglike:440; refs: f95a1fd0f6cd4e9285b4404cb9361db2
- **22.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:432; refs: 958e4eb64d9047d6803c85cdb194b8be
- **22.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:440; refs: e4004635709f40b89b026e6ee191dfc8
- **22.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:448; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 22.6s; refs: d18f13546dbd46faae0449b9cd6fd564, cf26527bd87d479dbe67b7d8a16d8410
- **22.40s | G6** Action trial completed: 64baf7b9cd6d4507b56ab7a90c924650; obs=gga-1:blarglike:448; refs: f53392bc61ae495ba989ebd8bc80c58f
- **22.40s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:448; repeated 2 times through 39.8s; refs: 5d19cc4f90654118aa9e83c70a1c215a, 63bacf0c8cad4272978b8957c7ffedfb
- **22.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:444; refs: f6acfcd44f164c43b4fc2fc26a0b730b
- **22.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:456; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 23.0s; refs: 425ebaf1fea0406490945149ed3d227e, 24a041c8f5e44d499fe6d56c5d676fa1
- **22.80s | G6** Action trial ended: 8a25960b652e4f3ea5beff7fc3bb29e8; obs=gga-1:blarglike:456; refs: 3b0854353ae4418f80f3dae379163e54
- **22.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:452; refs: 2f9269c3580645b7970ef70f33bee23b
- **23.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:464; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 23.4s; refs: 9bf293ef827e45dbb50a89164720d701, 73febb9bdbc84cda8b4648bb920e0933
- **23.20s | G6** Action trial completed: 80d50b6f98124a5ab7c7294d0ac40cc8; obs=gga-1:blarglike:464; refs: 885d88162ac54f6f832c9526bdfa08d3
- **23.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:456; refs: 6946d2fcf50a4d34b814f0180756dbc4
- **23.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:464; refs: e8ddc3c2c85d49dca734b431a9fc6f4b
- **23.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:472; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 23.8s; refs: 8dffce367c8243a2a1e97a5f744ba7f4, 7ac868607c9246648e516444f7428040
- **23.60s | G6** Action trial completed: 686f886a1ea543feb8c62bf340ee4dff; obs=gga-1:blarglike:472; refs: 342ac4004d814ae9a0c5951579e581aa
- **23.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:468; refs: 6b0dcb2377b24cce9a7dd3d9cea746ad
- **24.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:480; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 24.2s; refs: 88b39f60c6f4490685fab73e6692bbcc, 957c59a8c75e4bedb8e14b15f75ca32f
- **24.00s | G6** Action trial completed: 84a00744a87149a2b594501791a56d2c; obs=gga-1:blarglike:480; refs: 762b8b99b0234a4cba9bdf5d98a74e74
- **24.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:472; refs: faec948e2aef4054806208bbc9dac3a0
- **24.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:484; repeated 2 times through 25.8s; refs: f0b9336751644816a46273be06ac07ea, 04772ab6e2554ca4b131c83e9632811d
- **24.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:480; refs: 78c68dddbead47e1a1a108fd86a70142
- **24.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:488; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: fc256d77aa714e17962eccb81151c9af
- **24.40s | G6** Action trial ended: 784e6c2190f04ef78e6aa434ede41c74; obs=gga-1:blarglike:488; refs: 5877b423b7b6430a839f0913e14a28e9
- **24.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:492; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 42a7497c1ae24b94bdabf799057e63f7
- **24.60s | G6** Action trial ended: 6012d3a81f304b2f9b895d0b24f72b6e; obs=gga-1:blarglike:492; refs: dee2eda22e9e4169877555ba708f8c0a
- **24.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:484; refs: bd333db9d255469caca9892b2f489d98
- **24.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:496; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 25.0s; refs: 97e411ce8dfd44e7b35e74a0a10b163d, 20b8245bad614d83962872d4686a8645
- **24.80s | G6** Action trial ended: 20ed10f20b31498383e834e1dc578530; obs=gga-1:blarglike:496; refs: e4d0fee388c240468c17481e82db1cc7
- **24.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:492; refs: 8f2599beae4c4b05b23d84edd3042fc8
- **25.00s | G6** Action trial ended: daa9e19640af41b38793d0e6484ca204; obs=gga-1:blarglike:500; refs: 35186dce09d34f68aa3560ea86f4373a
- **25.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:504; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: c1ac246baa784b7d94262729535c1010
- **25.20s | G6** Action trial ended: 647173ed5f2c4e8393c5455fa826d8c2; obs=gga-1:blarglike:504; refs: b17d66d6d4a8413387e60f4cc493e485
- **25.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:496; refs: 773f57e4a6cd40699cbd9181845cf06b
- **25.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:508; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 25.6s; refs: cd6568fb594f446db1a3d4fcf56e1db2, cd2bd3740bf54db9a3c7cce606c4166d
- **25.40s | G6** Action trial ended: 5de7fc6d63b946f39e32ffd736bd14f0; obs=gga-1:blarglike:508; refs: 4fec3b738ed24e80b5be008e7b29d30e
- **25.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:504; refs: f9f9946667804b42b1ab56fb1cae784d
- **25.60s | G6** Action trial ended: 111f959a50af422081a6ad8b5068034e; obs=gga-1:blarglike:512; refs: 28678196667e4f1f977eaee026722c40
- **25.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:516; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 22629f27b7a04bdf8479788375247c8a
- **25.80s | G6** Action trial ended: aba8355282334896802b18344f04e8b3; obs=gga-1:blarglike:516; refs: de22db538a5d4efba94b1ad0b489f734
- **25.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:508; refs: ac7b5ecd89a0422f86c9387aa2d49a42
- **26.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:520; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 6f0af38ecc664f95bfb75558228e71c7
- **26.00s | G6** Action trial ended: 29d2037e30c34b9bb5a8864db3d3b610; obs=gga-1:blarglike:520; refs: 30ca14319f3f49d2ab586c4dd61795e2
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 27.4s; refs: 3a17450043f94337b2d21f01bc262232, 99b1a6d19bea489bae947d048b843aae, 9b744ac98a6146189651bdb3cce59345, +5 trace refs
- **26.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:516; refs: 8e6e314120ff4ea1b215aa712f381d94
- **26.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: e829637749054fbf83775996fe7ecd1c
- **26.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:524; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 215ec04183904f6886bc2a18cb05461a
- **26.20s | G6** Action trial ended: b4703fb3ba024ce78e24c8ece902a5d1; obs=gga-1:blarglike:524; refs: 9fd473c9b782450aa51497be031288f8
- **26.27s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:396; changed_cpu_decision=true; visual=unclear; repeated 10 times through 29.825774134951644s; refs: 408f9c9173cb4c86b5ab0a6eff735cb2, 4238c336cdfc46cea6f24f5075b28db6, b882dd2e13e24e10a28b846002bf0fef, +7 trace refs
- **26.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:528; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: c15837ed588b408cadad510d865de625
- **26.40s | G6** Action trial ended: c49d77cdaf3c45eca101a77b7b601751; obs=gga-1:blarglike:528; refs: 9413d766a3aa4ffaba83c226670ba145
- **26.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:520; refs: 337eace78f9d4e27834f82bc909ac892
- **26.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:532; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 80c124dc76ce4fb990bfbd79b19f92e0
- **26.60s | G6** Action trial ended: 6dca8b03459d446792c6255ff18d622f; obs=gga-1:blarglike:532; refs: a7d3b827fde14ebab37ac55000ae19e4
- **26.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:528; refs: 95f1931496704d06b242dc4d2ed94ff0
- **26.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:536; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 4a3d4ff8e7bc48abab37b89f47f066ba
- **26.80s | G6** Action trial ended: 5db6dba059cf48ce91d33e7778155289; obs=gga-1:blarglike:536; refs: 31fe0dde9f7146e9a0df1b8b1fe49be7
- **27.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:540; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 27.6s; refs: a183371a196e4acda76a302744ea486f, e3e013dbdca04172bd3d13b934f6a8fd, 7b58e845e1fe45a9a430487b6824d355, +1 trace refs
- **27.00s | G6** Action trial ended: c67ab6cc62bd426784209ee5b8a158d8; obs=gga-1:blarglike:540; refs: 3804a15de5c9445e86802fb33fbd982c
- **27.20s | G6** Action trial ended: 8467aba3cb534f48a40f11c0a8dbda7a; obs=gga-1:blarglike:544; refs: 906d872aec9e40bcb4145a9e65882379
- **27.40s | G6** Action trial ended: ef625b78f85b49fcbdfb89e9f996e589; obs=gga-1:blarglike:548; refs: 9c5d0133bb9944039b7f6a1b90391cbb
- **27.60s | G6** Action trial ended: f71de71b382d4e0f928c8b00292b0fdc; obs=gga-1:blarglike:552; refs: 94dda38b0bea4ef5b3da9eb8285c748b
- **27.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:552; state="success"; refs: fc5eae88a437437ead59b3ed9d61103b
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:552; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b4be43e40abc4cc58a27ba47b47094b3
- **27.60s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:532; refs: d09c420d50f94d64b634cc34c1a05adf
- **27.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 180f32a32da443b79a6b2813a0c6a504
- **27.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:556; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 3 times through 28.2s; refs: 9a66b84b5bfa4b2bb5dbc8e73f7dc18c, 41d8fd609e914eadbe1b4c1145a73dbf, 0084b9cafb3249e3a38dac3126fe1bd0
- **27.80s | G6** Action trial ended: 6be144d4d8db43939fca5e165e4f1f1e; obs=gga-1:blarglike:556; refs: 8e6dbd775a3f4ad3bf8b8492b346d228
- **27.80s | G2** Lifecycle success; obs=gga-1:blarglike:556; state="success"; refs: 0bd2b31a601b4c4baad671299002ebc7
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:556; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 28.6s; refs: 917bb63fc89548ab9ce2e78c2028173d, e85853f1f2eb4902b19670ef184e9e7a, ab4661b286d84c62ad420841b8a3c4e1, +2 trace refs
- **27.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:552; refs: 65543e0482444217a9d1c727689f64a7
- **28.00s | G6** Action trial ended: 7c501326750d45e7b03a2a4ed7f9c178; obs=gga-1:blarglike:560; refs: d643334155d040a4b0d4ceb481b367c0
- **28.00s | G2** Lifecycle success; obs=gga-1:blarglike:560; state="success"; refs: 2ced5736635344478232b2c9f9e8d9ab
- **28.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:556; refs: 4dfb018720254da491f51693a731c8f3
- **28.20s | G6** Action trial ended: 9cfae9b30f5a410d8db5689a63d84dde; obs=gga-1:blarglike:564; refs: cac85de5ba00417e99b2b1e57cf0b724
- **28.20s | G2** Lifecycle success; obs=gga-1:blarglike:564; state="success"; repeated 3 times through 28.6s; refs: 061a1997457742dfa4d95a638da732a8, 659d532cf7bc4bd7897a53a9d062e366, 364bb63fd2f847f2a48b3da671cf3ee3
- **28.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:568; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 63ad8b3b3d1c4ddbbde22e0b0469f866
- **28.40s | G6** Action trial ended: 9e3df8d4341e489095e7f0bfcc4785e6; obs=gga-1:blarglike:568; refs: 36411bad9adf43419341fd046612a85c
- **28.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:560; refs: 80d957f6716a4339859927f14ebd2053
- **28.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:572; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 7678eb1b90844366b77c5adb63b46df4
- **28.60s | G6** Action trial ended: c3a8d85b48fb4dc6abcb4a359af225eb; obs=gga-1:blarglike:572; refs: a213ba62cc614000bd72b9ee1ece1ebd
- **28.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:576; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 9c2deaa491c04b228dbdb83105280c1f
- **28.80s | G6** Action trial ended: 2048e16b448a4762b790aff72e2ac5fc; obs=gga-1:blarglike:576; refs: 82597b80adb44469bcb64a1ed6a10ea1
- **28.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:576; state="uncertain"; refs: 422900eb0d604fa9a3a8db99bae07f58
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:576; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 13 times through 31.2s; refs: cf1cbdd466db4879b948cd21e7a456a9, cb4d69eed94b45f989fb27ca96e7fc5e, e3dece157ae3476aae30c4dbbde54353, +10 trace refs
- **28.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:568; refs: 06291cce257f4772a11c1ba71516af0d
- **29.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 13860b3c8bc94f908f6c528beae4d3f8
- **29.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:580; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 0b67f43a4a064edba91d0d427a59025c
- **29.00s | G6** Action trial ended: cf82a2f2545b4471a07c03066572a5e4; obs=gga-1:blarglike:580; refs: fc8a286381ea42b5a5c7f73a4d8b3876
- **29.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:580; state="uncertain"; refs: fb5db2c1e5694153bebd1833075be603
- **29.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+54 provisional); obs=gga-1:blarglike:580; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 88995781e35e4204a07409a27213e5c3
- **29.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:584; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 57625411835548b98107f70dcb7aac8e
- **29.20s | G6** Action trial ended: 9fccc08fd82640978bac08585c647d91; obs=gga-1:blarglike:584; refs: 1f221d26992346198138b9369f4600a0
- **29.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:584; state="uncertain"; refs: a4040bc186d845a4a7c53f00d060fa19
- **29.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:576; refs: 2ab7559ab4b44f9fa9ac6cfa0c948488
- **29.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=54 (+3 provisional); obs=gga-1:blarglike:584; player_identity_confidence=0.0; entities=[]; entity_count=54; refs: 93c2dfde71c948f388270a7f7796ba9e
- **29.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:588; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 8a8ec06c09a4488a997881388f21d2e5
- **29.40s | G6** Action trial ended: 6a0835b299f640f3a39bf3793f256bc2; obs=gga-1:blarglike:588; refs: 97f7276707e447baa8e98eb5471c0667
- **29.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:588; state="uncertain"; refs: 5af7a36169e545ef94583858123ebfcb
- **29.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:588; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: d432f825dd8c4be5b7c039b7da68454d
- **29.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:592; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 3e44855308da4b25a0a40ac378980d5c
- **29.60s | G6** Action trial ended: 4ed8f8e12fd747039042d6799e92da58; obs=gga-1:blarglike:592; refs: 1553f175d2fe45068ac6b55b37a8706b
- **29.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:592; state="uncertain"; refs: 29a1e077538c4bf7b18822608d5aa1f3
- **29.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:584; refs: 0e7e4866d40f4379bc1b8eeecd34ac97
- **29.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:592; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 71dea7b8f4164e7785efa0252a646dba
- **29.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:596; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 474ed3dc90584047a024dd67e0325ecf
- **29.80s | G6** Action trial ended: 6230cf9945634832adccdadac54cd4f2; obs=gga-1:blarglike:596; refs: b9fe615533e04056b84924b0d9704ac4
- **29.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:596; state="uncertain"; refs: 667e0207766b47cba70e964a7dcfcf6c
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9d47d19d0e994b5a988cc5e18f284646
- **30.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:600; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: f8c9e6e7c95343c18861c4db57845191
- **30.00s | G6** Action trial ended: a3606bbea04e4361b9f6a724e9714887; obs=gga-1:blarglike:600; refs: a29e771794724a958acefb5b77673e25
- **30.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:600; state="uncertain"; repeated 9 times through 31.6s; refs: 6b693f5aab6a473a9786ecdc8a5c5f21, dc17e0d5ffc9465e8b3a63904fa7e203, cc5665d05e1b4b3eb02e980986d4d9eb, +6 trace refs
- **30.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:592; refs: 96c993c396c041278525292fc050f9b7
- **30.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7927, identity=0.71, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:600; player_track_id="cpu-provisional:gga-1:blarglike:7927"; player_identity_confidence=0.71; entities=[]; refs: 207dd29ce7384b9880b4e2f3536471cb
- **30.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:604; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 30.4s; refs: 08274d06b3ae404fa2d71dc3ee15812e, 109995cee62c4df9b8c7ef2bbc24565a
- **30.20s | G6** Action trial ended: 9ef13022f9d84c47b90f15c326f403b0; obs=gga-1:blarglike:604; refs: f98ca700e5c4462b841af19c9766f861
- **30.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:600; refs: 4e6ece6665a1443d81e0b601bb01e47c
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7927, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:7927"; player_identity_confidence=0.62; entities=[]; refs: a6e4155f5fee4c8f891678dc7081ee97
- **30.36s | G3** Tactical recommendation selected; obs=gga-1:blarglike:456; changed_cpu_decision=false; visual=unclear; repeated 11 times through 34.16817734204233s; refs: 7304279297094c24b18056a42729c1ef, 0f2bf72c15814cd493836ec5f79b2e2f, 232604c2c8f84c168c1a84f113387a15, +8 trace refs
- **30.40s | G6** Action trial ended: eb25804fe6544f7db4ad634658a7e996; obs=gga-1:blarglike:608; refs: 3f8e1018e0cd420592cb72971b2a9bfc
- **30.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:612; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: a21d536f57b4438697204074a4ecba1f
- **30.60s | G6** Action trial ended: f93da38904c54a4288f6e53b74c37eb9; obs=gga-1:blarglike:612; refs: b892ba1f133f406d89290631dcb23612
- **30.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:604; refs: 476a598f8ad248fbae797fb621189a53
- **30.63s | G6** Learning update: action_sequence; obs=gga-1:blarglike:460; outcome="repeated_stagnation"; repeated 5 times through 71.18566478800494s; refs: 42efbe6fc4e443249430e72b4e57268e, 5a402da4097d4c57bae6a0125e9a2950, a723fefecbb4442bab6cb8b6c0b59aa5, +2 trace refs
- **30.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:616; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 2f8b360f786e45ffa060e51735b3b414
- **30.80s | G6** Action trial ended: b70159997cf24bd1b7b663804d1b7f88; obs=gga-1:blarglike:616; refs: 25bb799f9b99457784a56eaee86edbc6
- **31.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:620; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 907d2d5a87364f8e9c00251b5ff28459
- **31.00s | G6** Action trial ended: 49f57213aa404139b4a76e9290bc8055; obs=gga-1:blarglike:620; refs: 9e2c04ee4ba7428495468dbc14822d6d
- **31.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:612; refs: 68a1b6c3281748bb982025ea78c0ebac
- **31.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:624; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 1ef50a3ba413401598e63d06e8e1e9ee
- **31.20s | G6** Action trial ended: 9c532182b9614cb48bcca0edb7f7f2e8; obs=gga-1:blarglike:624; refs: beca0fa026764405bc01de9b7b103f54
- **31.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:620; refs: e69b7140e76540b89e7667eee932f0fc
- **31.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:628; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 31.6s; refs: cc80cda9835a44c3b12b00ffbfc2b2f5, 07405a47859e49c39a601224e7362182
- **31.40s | G6** Action trial ended: 78ebbf9b2c4a4d898280af91099c47b0; obs=gga-1:blarglike:628; refs: ac416fdbe24749359d66cb2f2d2bfbb8
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:628; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 36.6s; refs: 48efc4d0778845f796862ee914c59db6, eca29d1ed70844fd8f86260a0ab97925, ff64d1b537a844729d8e8e46ef675656, +24 trace refs
- **31.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: d3a5af185157487aaf2669357780b5cd
- **31.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:624; refs: 45ba9b59abca4d84a65e884be2e51841
- **31.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:636; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 32.0s; refs: 04476ad3fb64488fa5602ad28f70b3aa, 5dbd7804765c4ab5832d6733426b56ca
- **31.80s | G6** Action trial completed: e67210a812244622989a4c80a639d94d; obs=gga-1:blarglike:636; refs: 90051d454bcf4a31ad69ee6a7edd3634
- **31.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:636; state="active"; refs: f6cadff001be4ddbb65f22c479a5ac52
- **32.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:632; refs: 93d7f3ef5d084319ab9dc537af8d518e
- **32.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:644; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 32.4s; refs: af1fe9be71924bdeb7a070f34026045d, 6a2d3af3d90f4370b9e3c0876764fdbe
- **32.20s | G6** Action trial completed: dbbc45a29b0a427caffb3502c7ad8913; obs=gga-1:blarglike:644; refs: 2b524361908448cdbf448d52491ac777
- **32.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:640; refs: 892b83a73ba748e1b59b055d583abe28
- **32.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:648; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f301038bd74b402fa6fb2adb9180e914
- **32.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:652; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 32.8s; refs: 39d015121f494bdb90e0b796ac50c4c0, f9e40b5ba1da48b19b98ba195187fb5b
- **32.60s | G6** Action trial completed: 1c19dd87ce0540c391503626cd43efdd; obs=gga-1:blarglike:652; refs: 72d314e7914e489f99c92cb2945962d4
- **32.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:644; refs: 2b55dc0eeaf4468a982855fd842c8b6b
- **32.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:652; refs: bf9fae99fb1f4f78860732619bd2594f
- **33.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:660; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 33.6s; refs: 8946f4f8f35c4545b4b1a5721e12f78b, dbf5fcac5db644b8bad159d01b79b51c, 07b32e7bc4454c5d89ecdf84185fc8a5, +1 trace refs
- **33.00s | G6** Action trial completed: 63b04b1eb48347e8ba9dc9d891a705d8; obs=gga-1:blarglike:660; refs: 73e3f71253cf4c008fa290c131014c25
- **33.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:656; refs: 874a8237be5e42e383cb4636c4ed92de
- **33.40s | G6** Action trial completed: 0ee883d0e0a44ff2a25ff73c41e82e14; obs=gga-1:blarglike:668; refs: f02efd4c06a14948ad16a0bff51bef05
- **33.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:664; refs: bc30355b176241c38b13b6deea3bdd00
- **33.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:676; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 34.0s; refs: 0584261424ad415ea7648b58c151415e, 10a4466421eb4cbbbc1e5debd1fef426
- **33.80s | G6** Action trial completed: d5761e2888c245e89325287d5de6cf0b; obs=gga-1:blarglike:676; refs: 5201267568674a25bd14b28d00fd527e
- **33.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:668; refs: af55faefa0b944a2ade1f364c6382c6d
- **34.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:676; refs: 189dd66c3ae849e4bdd3117e910e934a
- **34.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:684; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 34.8s; refs: 4fa28aa80bb04440a4f85cd0e434206a, 6a3af785bb0c4215ab557f9231d69582, 3465423be01f46dfa3b5d50758f8cbfc, +1 trace refs
- **34.20s | G6** Action trial completed: c9a43570779841ee80af3c8997c8ef70; obs=gga-1:blarglike:684; refs: b2c9630a11d641a594d2e6107ab9645b
- **34.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:680; refs: 092edabe6a4148e9a81134322c776e40
- **34.60s | G6** Action trial completed: ecb1c4a135f24b168e25ab20fa36d7aa; obs=gga-1:blarglike:692; refs: 80564413700f45bf989f1bfb6dfcb5a0
- **34.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:688; refs: f6210a1d9be8420eb30e0a6657af6c8a
- **35.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:700; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 35.2s; refs: 228092c74d40490690e942bdc8602c2b, 60676e43c5f245ed9e7f806dba16e195
- **35.00s | G6** Action trial completed: 5f898c6104c94750afa61a6acf8c6741; obs=gga-1:blarglike:700; refs: 38b80a1cc62a47deb8017ae850d1d343
- **35.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:692; refs: 3627cdcbecfa4eb6b7654309bae8ccce
- **35.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:700; refs: 8964abd4c43a430e8fc25c4df98fd52c
- **35.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:708; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 35.6s; refs: b25d4d9b72d946c3a3e06f4c348cb1bb, 5b06685696674de189f813fe18cb2327
- **35.40s | G6** Action trial completed: 2b9d933fae64467394b3f23c9acc8774; obs=gga-1:blarglike:708; refs: 625be21ecd2145aaa2f54b36eaf10eb1
- **35.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:704; refs: c79836ccc37043e78376dff037beffb4
- **35.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:716; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 5 times through 36.6s; refs: f5e41fb5f36e401cb9c21eb6360c17c1, fdbfb44d2bcc4a3c9935fcc1a33c33d9, 29b0309dd466490f8127ded576b42010, +2 trace refs
- **35.80s | G6** Action trial completed: 912e0c381b5143be8d31a082f3af5576; obs=gga-1:blarglike:716; refs: 6ef7481cf9ca48a0bd0fe2bcc83e5fb0
- **35.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:708; refs: 648ffe31e40c44e2865774ef76e1016d
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 8c5eab2782334c4cacf7b9c57626acf0
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 97b00c21e65a43088adee74ff04fdeea
- **36.20s | G6** Action trial completed: 717347fa6a8c4df5b61d518c51aede4e; obs=gga-1:blarglike:724; refs: e7e1628504474e4e86ac2dec054d026a
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: cfaf18e01d8643888c3c94807a5687eb
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 3be2715c00954417b9067b3596723ad6
- **36.60s | G6** Action trial completed: 3786b52c19c84ef9a9063597a89840ba; obs=gga-1:blarglike:732; refs: d00baa0d9db44f38824fe48352b9c34a
- **36.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:732; repeated 2 times through 38.2s; refs: 02f4c35920064c0397a43d8bb34eb74f, e4fcc0f7b9564135936d197ba0999034
- **36.60s | G3** G3 inference context compacted 3 time(s); obs=gga-1:blarglike:716; refs: 31ee6eb4fd8649c790eee47742998b80
- **36.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:736; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 37.0s; refs: a7ba546db06a4c90b836320f757d3ba8, a5b5a7a8bb0647c7b48b85c4f48be976
- **36.80s | G6** Action trial ended: 33dc6a419ff94289b45fa85cfb2cc023; obs=gga-1:blarglike:736; refs: bac7280b02b649f38b99025fafb1658e
- **36.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:736; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 41.4s; refs: c02d64a515674b179fe80c7d44143a2e, cfaacb6158fc4adabce09bb32c7d9f92, bf514079f53046e38c374e9547c45e0d, +21 trace refs
- **36.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:736; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 599eff91c858430faf97c662ac1c65b1
- **37.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: cf51ed306fa3432e91c8add47b41ca9b
- **37.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:740; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 9b09d7729633475397cbd7f4de73d277
- **37.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:744; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 10 times through 39.0s; refs: dda87aa5a41140799798ffb05c325193, 9f55e5384dae43639e855836100a2a44, 1d86427186824f6580a4d8dab1121b2e, +7 trace refs
- **37.20s | G6** Action trial completed: 44feedca86f040cc9f67d3ef340eedd7; obs=gga-1:blarglike:744; refs: ec17f7ecc5f740dd9e7c254deddbb89d
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 475131d479a4488fa605f0d364a4612b
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 03fb094809c6415cb7fdbe47eed3187e
- **37.60s | G6** Action trial completed: db8ab7a3546b445aacfde88db73e50d6; obs=gga-1:blarglike:752; refs: 25f0362222294a4693269867a0836f59
- **37.60s | G3** G3 inference context compacted 3 time(s); obs=gga-1:blarglike:732; refs: 3e8a5b896d204482a4eef73d5456e458
- **38.00s | G6** Action trial completed: fbb8fe5b66e9495cb8e9da4b141d2548; obs=gga-1:blarglike:760; refs: 5b40ee27c656452db9a94fd124d555ec
- **38.40s | G6** Action trial completed: 81d29352a204481e81b558e4401c291d; obs=gga-1:blarglike:768; refs: 9783df8e3434415cbbb7854c4435799d
- **38.40s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:752; refs: 27cc3e6156e147518ca5b8d1cc7cc18b
- **38.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:768; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 21f8e1a298f4484c80578efdf876ff8f
- **38.58s | G3** Tactical recommendation selected; obs=gga-1:blarglike:580; changed_cpu_decision=false; visual=unclear; repeated 7 times through 41.30995945504401s; refs: 4c075bd2c7b94addaa3909220b429250, 1a127d8037d44410bf0ebb39c12d8b52, ad498f08fa1f4ae2ab0720f38afe8cac, +4 trace refs
- **38.80s | G6** Action trial completed: 422a335bf4b44b04852f173ca738b9d8; obs=gga-1:blarglike:776; refs: 916538b355bb43ba99003d7a194cbdbc
- **38.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:768; refs: a06574f4e21d4346ad19af8bd4641b70
- **39.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:776; refs: f68e813b85ca4689ab883a5ba5b104e4
- **39.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:780; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 516a49498d244e4fbd3418f1dbaa6fe5
- **39.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:784; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 6 times through 40.2s; refs: 3ff7c4ea47304194a4c774cbeffd33cd, c4da0ae677494d148e7fab400770a296, 6d5eb72859984b599fdfabb4f89a9163, +3 trace refs
- **39.20s | G6** Action trial completed: 894c15ddf4964ab3875f35a5e6455fb7; obs=gga-1:blarglike:784; refs: a9cc76bc211148be953f1f375b26f972
- **39.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:780; refs: 9a1905d14c53425091b4a8476150f1c2
- **39.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:788; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 2b9cc5f0338e4ed7904c548bd00ac053
- **39.60s | G6** Action trial completed: 7582598ce8c84d2bbc91a78fc3a1cbac; obs=gga-1:blarglike:792; refs: e7b89f87a5344bd7891834c1c70ffa19
- **39.80s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:788; refs: 830bff978af14cea8c97db24f8dbe6ec
- **40.00s | G6** Action trial completed: 57bf3802eb5e41609ce89503cc3c44fb; obs=gga-1:blarglike:800; refs: 470d44034d534bf69be45c1bc8c7d631
- **40.00s | G3** G3 inference context validated at 41% utilization; obs=gga-1:blarglike:796; refs: 2739d3a010cc4ac189aa156d73cc5d3d
- **40.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:800; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: f1561d8387af452ab77c555b1e60a852
- **40.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:808; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 11 times through 42.4s; refs: 24bc119037b0487f869e3938fbb1d283, 2cfc03d3529e430098e83f09144d3f5e, f43e1336fb674117962074f7478549d4, +8 trace refs
- **40.40s | G6** Action trial completed: 3615e7915aa745cc9df609a2053ef6ba; obs=gga-1:blarglike:808; refs: 1fdeb1d9241f49e084eda01c75ff9e5c
- **40.40s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:800; refs: c04d76530cba42e4a9b3d1a2343a6a6e
- **40.80s | G6** Action trial completed: cadd973a07ef4890be0120149287e866; obs=gga-1:blarglike:816; refs: e5e87654c1844672879672d52400449a
- **40.80s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:808; refs: c1aba578118b41c297b7747f19069e3d
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: f27f3b841e5c45bba81b00ef914597a2
- **41.20s | G6** Action trial completed: 4ec68e7fcf5842e7bed1dd13c21606d7; obs=gga-1:blarglike:824; refs: b2688935f62240d79d9c6a754c0a0bad
- **41.20s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:816; refs: bd987e903ea441269a061f68fdafa8fb
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 74f1d32928864377b521ae1737c771c5
- **41.60s | G6** Action trial completed: cbff19f289c04a969d29931a83528d40; obs=gga-1:blarglike:832; refs: 0a59c4de25814257a45ba3d48e39c7ce
- **41.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:832; state="success"; refs: a0e63439791f4b4c9eba32ffe349230c
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:832; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: d075f82170ae4da1970e677d266acc72
- **41.60s | G3** G3 inference context validated at 41% utilization; obs=gga-1:blarglike:824; refs: 6aa4723b4b984af9bebf78c2e9c65434
- **41.80s | G2** Lifecycle success; obs=gga-1:blarglike:836; state="success"; refs: a9cb8c455a2c44ca8c1b87dd6032e198
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:836; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 42.0s; refs: bad84034c17f48bfa3ee2b21e2392a78, eca1b653102a424d9ec61765e7ff268b
- **41.80s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:832; refs: eb8f166c058e44e0b9742bfddcc11e83
- **41.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:836; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5de55c5999984d248b617e92a16ebbee
- **42.00s | G2** Lifecycle success; obs=gga-1:blarglike:840; state="success"; refs: 3dd08bcb815f4c35a2c46c7370753222
- **42.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:844; state="uncertain"; refs: 44cbd717635e468693a771b0d97e2dfb
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:844; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 43.2s; refs: 6749413d6f2e4f3ea6080f3b4c4a79e1, 331d5c93c3904238a785c98d161edaf1, 0737c7fee03d4e5a834b4132223ffe48, +3 trace refs
- **42.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:836; refs: d525a4f6c9ee4cd8b80b37a216c25a8d
- **42.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:848; state="uncertain"; repeated 5 times through 43.2s; refs: b240472e32a841bd964c9cf650446e23, 4b009690788145f9a08576baecf9a600, 842ace0114e644e5b3b075b7eb9c9886, +2 trace refs
- **42.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:844; refs: 9e788f6bc9754a04bbe957d5844ff4a0
- **42.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:852; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 43.2s; refs: 67b5df36cdb24f2186e633d9fa3e56ac, bef7f3636c2c4c53be41e5ff558865cb, f435d0f924f2416f88e24fedc66a2a91, +1 trace refs
- **42.60s | G6** Action trial completed: 5c8bfe3e2227404780eee9108010e5ff; obs=gga-1:blarglike:852; refs: 543ddd795b9b466d986d6d4f4a9a19fa
- **42.67s | G3** Tactical recommendation selected; obs=gga-1:blarglike:644; changed_cpu_decision=false; visual=unclear; repeated 14 times through 47.907635109033436s; refs: 299bdfe302b34c178377744d37358ce2, 474e5713c8c94730b2f27e894b584578, 5bc704ba523445429e514c680f32a11f, +11 trace refs
- **42.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:848; refs: 0e38fcc3a0bd4681932902790e2c52d2
- **43.00s | G6** Action trial completed: 38032650da344b70928dadfa8240c765; obs=gga-1:blarglike:860; refs: 501b7f0b5cee40c1b56471565dfa8640
- **43.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:856; refs: 9ed31422db1341a3b16e5c02b5d1d8bb
- **43.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:868; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 5 times through 44.2s; refs: 74043647c58142fbbcebb29164295ae9, d6f3d228c152434d9ddd3c721af84861, 5ae6f06673614c6b9afb78f1503cfad8, +2 trace refs
- **43.40s | G6** Action trial completed: 77a131aeecc6449298b4147c267277f6; obs=gga-1:blarglike:868; refs: 2df588496b974ac39ff7b3796fdc8533
- **43.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:868; state="success"; refs: 376bb0c29c494b3d8940d3febf286026
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:868; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 39a9196999a440ec9fd99e5d4880f9c3
- **43.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:860; refs: dc13b0b669304f78aca25d333c283cda
- **43.60s | G2** Lifecycle success; obs=gga-1:blarglike:872; state="success"; refs: 0456a59dd9aa4c78a800cfbb40a0dbb3
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:872; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 43.8s; refs: 98c7a68c74d24378a5347337a712c006, a981478731c1423db49adba19e9a5e8f
- **43.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:868; refs: eab61d7ae8a34e8d950a2a58a6933621
- **43.80s | G2** Lifecycle success; obs=gga-1:blarglike:876; state="success"; refs: dabdf576936445ac8507a8520cc3793b
- **44.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:880; state="uncertain"; refs: fa86c9eb91bb4a82a2ba59409ae5c160
- **44.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:872; refs: 77f127af04ce498d9e02ab828992a9d3
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:880; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 45.0s; refs: c831a635287a4036b65718bc1d36f6f4, 04ce3ae82b7542fea7f5e7fe44901e76, 0d74ed1137fd42579414f117ea7ffd75, +3 trace refs
- **44.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:884; state="uncertain"; repeated 5 times through 45.0s; refs: 66aa8d2e932047e99b2404f5d84afbfc, 61c1f489cd5c4832bf121ef3dda626fa, dd0b2422bc0b481287a1108c195e0cfd, +2 trace refs
- **44.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:880; refs: 921c7ba735ce49fc9edf47d082973ca5
- **44.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:888; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 44.6s; refs: 896e62067dff4394991d10193882cd05, bbe4fa6d3f83419a9eadf8e14e7ff491
- **44.40s | G6** Action trial completed: e16d646f5b82499491a5dec4ee8e55cb; obs=gga-1:blarglike:888; refs: 3c4439f71f5c4aa7881965ed2e8d619a
- **44.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:884; refs: 70dfddab17f94ebaa860a879f51beeea
- **44.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:896; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 45.0s; refs: f075f772f2e44529b9dde1374971d6da, 052f4e2b97ea4b78b89c3be20a35c407
- **44.80s | G6** Action trial completed: c12f2c71431642e8bc7d62bef88ba88e; obs=gga-1:blarglike:896; refs: d5bdfc5805ea48cd92da2867a57189d4
- **44.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:888; refs: b7bdb01131dd4722a7e6326dced0157a
- **45.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:896; refs: fb1c6ba5566f4667a803df89c7fa38e1
- **45.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:904; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 7 times through 46.4s; refs: 73e3a5dafe3a4c1cbdb5647920724a48, de17fc84ed1f46a2a10e75512e92f4ab, f55a329902e7498a8ca04dfabc93ef0e, +4 trace refs
- **45.20s | G6** Action trial completed: 8281d807fdbc431296ffa72c1bd15c42; obs=gga-1:blarglike:904; refs: 4422dec2a5584d0cabc6ed3fc5c01a59
- **45.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:904; state="success"; refs: b8008d87b0a64715bfc055676a048886
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:904; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 1b5b22ca27504e40b17690e76393a3fa
- **45.40s | G2** Lifecycle success; obs=gga-1:blarglike:908; state="success"; refs: 2f1100b5fee74e99b6d1261a07cc511c
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:908; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 45.6s; refs: 54d8a03df38242128ab4f09cc09864de, 034e29b6c6ba4f08b13b8cdf1564d1bf
- **45.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:900; refs: 1dbc42e8823644fbab15c138682c455b
- **45.60s | G2** Lifecycle success; obs=gga-1:blarglike:912; state="success"; refs: bc416209e49b439e9e034c4620f0db4b
- **45.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:908; refs: 68baf1c9df51400e8d4e7f7d8d4c2689
- **45.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:916; state="uncertain"; refs: 09bd20c0d2104f94855dc1ba2fd44f83
- **45.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:916; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 71 times through 59.8s; refs: ccb7c268d48147258a22f97586bac1c8, a1f55e01c0d54071a87318f097fa2909, e06514517efc424890da81d7b94914aa, +68 trace refs
- **46.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:920; state="uncertain"; repeated 4 times through 46.6s; refs: 7401eed8af1e43289cf3ab861ba0606f, e448acc3927c423e998a9a1f757b0c3e, 142553567d2340a9ad187889df0dffeb, +1 trace refs
- **46.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:912; refs: c34b20d7228847389b26e6afd112f2eb
- **46.20s | G6** Action trial completed: c794286b1c20460a949164570273c971; obs=gga-1:blarglike:924; refs: db166ba605094feaaa728bd58aa87d5a
- **46.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:920; refs: 41068b50e4bd4d90bbfb5e8f983acd6d
- **46.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:932; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 46.8s; refs: ed3b0a5734bc454695a35a439727f530, 4fe05c828e35458b9b3b256ca0393c5f
- **46.60s | G6** Action trial completed: 18e7bbbd6d594c69bd02395fb8cf6003; obs=gga-1:blarglike:932; refs: e73f8c532b3c473ebbee8b6db83fd8cc
- **46.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:924; refs: 43f06baa093847eda35a7eca27eae4e1
- **46.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:936; state="success"; refs: 1ed481570c024bdbb6bf21583a7613d4
- **46.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:932; refs: 06bd061085464b5289a023e6393adf46
- **47.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:940; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 47.2s; refs: 812e9b4d8ff14a74b028e1c1e1bb8af5, c0382f6b048140069ef5a28f2abe2405
- **47.00s | G6** Action trial completed: 6fdd53e5accb4151aca43db9d4faeff0; obs=gga-1:blarglike:940; refs: 00bd18363bf3400b9f50b7335ddee140
- **47.00s | G2** Lifecycle success; obs=gga-1:blarglike:940; state="success"; refs: 2d07a212c2134dde9bc1faa89182bd06
- **47.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:936; refs: a0a69602c7324ffea2882927f5720522
- **47.20s | G2** Lifecycle success; obs=gga-1:blarglike:944; state="success"; refs: 2cc04c3bff1841dda3f5a53a36272f12
- **47.38s | G2** Entity state changed: resource appeared; state="appeared"; refs: 88283c841c804bd6b3f9c0b7dfba4b24
- **47.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:948; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 47.6s; refs: 342800fdb90e417c9840b0fb6153c4cd, 2509ec2849094c609587bae9fdf872a5
- **47.40s | G6** Action trial completed: fc47ecea50fd4ff8948e7d2ac475ab53; obs=gga-1:blarglike:948; refs: 3617359b733e492d83b7feacac6a77a9
- **47.40s | G2** Lifecycle success; obs=gga-1:blarglike:948; state="success"; refs: 09c9525a000643b981dcba729e654b2a
- **47.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:940; refs: 2c6cee6a784943859763df945680e0c1
- **47.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:952; state="uncertain"; refs: 442211b36c194893adcb1be0b94aa39b
- **47.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:948; refs: b7302b6ffe1d4a99b8cdf0b38b2f5d67
- **47.62s | G2** Entity state changed: resource moved; state="moved"; refs: aa4a2bfd95074c27a7fd5eee4b7f0198
- **47.62s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1cb7c55c922d4fcbaae2e0060c9284c1
- **47.62s | G2** Entity state changed: resource appeared; state="appeared"; refs: ffd4a70d9ff6410faa51e82571410353
- **47.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:956; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 49.2s; refs: dc7ad6c21bfa4e1c8d60d6009e7e1b46, 5ef864ab20c64eca858ca66db10948c8, e12a211c3a3e42e9bd2a51d6aed36cfb, +5 trace refs
- **47.80s | G6** Action trial completed: 8a6b27555dd7466f97be27f85c41539d; obs=gga-1:blarglike:956; refs: 028c88c36e2e46889b98925d63dfc785
- **47.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:956; state="uncertain"; repeated 3 times through 48.2s; refs: 5c4bed7ec5a44d99806af2aca794feba, d4c5135ea4ee401ea4f95faa6813ab2c, 8887ab5d7dbc447187f4f40f0c12a062
- **47.91s | G2** Entity state changed: resource moved; state="moved"; refs: 68b8571f268b4b879974f822bcb63b05
- **47.91s | G2** Entity state changed: resource missing; state="missing"; refs: 186a1b7a7d9040deae79e3d81db4fd51
- **47.91s | G2** Entity state changed: resource missing; state="missing"; refs: 4aa795c12f10496d8595b20ebccffcdd
- **48.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:952; refs: f5d68ed0628045ef95ee7c5b50e4acd8
- **48.18s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 91c498d0a1954ce1a92508d9e52b3294
- **48.18s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 4ef22df4553c4b0f9aae3596e74e00e0
- **48.18s | G2** Entity state changed: resource missing; state="missing"; refs: 7ab480a362db44d28d23803e960fc57e
- **48.20s | G6** Action trial completed: 4676a2d0c4b34a10ac7e4ab287773eb2; obs=gga-1:blarglike:964; refs: 700f38895eb9454da4bd895e1b2b4692
- **48.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:960; refs: 476cef4e6ca24434bf58fae6d6ce5de7
- **48.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:968; state="success"; refs: f2d02db02fae430db5101a7e4507cfac
- **48.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:964; refs: 08d218055ae14ec783734a85ff66de70
- **48.44s | G2** Entity state changed: resource moved; state="moved"; refs: b60f1bf186e14bd6b6f0b94815f68b05
- **48.44s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 68e74a7487f34338acf84484558d5af9
- **48.44s | G2** Entity state changed: resource missing; state="missing"; refs: 674f2d95bac64b29b5169d48626a894d
- **48.60s | G6** Action trial completed: d87812debf514f4692418609706f8551; obs=gga-1:blarglike:972; refs: 9acb5fde18f44ab18a516005b73264f4
- **48.60s | G2** Lifecycle success; obs=gga-1:blarglike:972; state="success"; refs: f71dbf921073481ca54e7434c8f09664
- **48.71s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 48.99294681602623s; refs: 33cfd625c89c4c32b1499142b978f281, 486aee7b069243488f4bbe6138a9806d
- **48.71s | G2** Entity state changed: resource moved; state="moved"; refs: 139f632c2ebb40c08c69ccf54b30d4dc
- **48.71s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: fbc50e41ad4545b89a100de959a38360
- **48.80s | G2** Lifecycle success; obs=gga-1:blarglike:976; state="success"; refs: 728abca20f0248ee8b8bbc201c25d0a6
- **48.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:968; refs: 590abf333be24ad59ce867abab72911f
- **48.99s | G2** Entity state changed: resource moved; state="moved"; refs: cc6065ce7b1a44639c1fa41626aba44a
- **48.99s | G2** Entity state changed: resource missing; state="missing"; refs: f6812a548af9476c8dd9ce07027ae74f
- **49.00s | G6** Action trial completed: e80f2ae520e5450c9adefc4c84dfb2b9; obs=gga-1:blarglike:980; refs: 27ad6fcffd6c4dbabe4b9f9ac8e9bc0f
- **49.00s | G2** Lifecycle success; obs=gga-1:blarglike:980; state="success"; refs: d98cfe5e5d26495b84cb5081c35302a4
- **49.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:976; refs: d78ca0812e604265a64e5051b93d9496
- **49.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:984; state="uncertain"; refs: a29d7fa078a5452996976cf4bd0ef773
- **49.27s | G2** Entity state changed: resource missing; state="missing"; refs: ae5248e279a94d798f586c9948fd33f2
- **49.27s | G2** Entity state changed: resource missing; state="missing"; refs: b87012de11ce4ca68402824b7153cd08
- **49.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:988; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 49.6s; refs: 5bb6a82c707448fc81e3a56abe6f9c05, c587754c9cf64aa8a26bcd5955806aef
- **49.40s | G6** Action trial completed: 046113aacb334af285d194e237d9ab98; obs=gga-1:blarglike:988; refs: 9a52f481499c4d0b8b036008dab6df57
- **49.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:988; state="uncertain"; repeated 3 times through 49.8s; refs: 3deca73246d440deb441f5c1a33fbe28, 6fe20928ab9e45d0adf0945d9ab70276, 417a3f2e9c4e4f84b76644fe7584de78
- **49.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:980; refs: 173724272ad24a18b62dfe9fd9c1b559
- **49.55s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5da46960e9b3406093aa914e5adc9360
- **49.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:988; refs: de1f8877a2394c7ba6d7ecf8b8b79819
- **49.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:996; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 51.2s; refs: 87649cd2be62458c935a8656d687e267, 377f376bd75b48a4936610923425ca1c, 6403c34aa27f44b2a1c1e208baee9aff, +5 trace refs
- **49.80s | G6** Action trial completed: 4984b95e86284d2a82b0e025f971ebd2; obs=gga-1:blarglike:996; refs: e44d2224b2024b07b50e8e45c3e89bd8
- **49.82s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 5bd64273bec545528a8444d40ac9fe30
- **49.82s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 88da9deddf75433f8b7e4bc0a66f1f08
- **49.82s | G2** Entity state changed: resource missing; state="missing"; refs: 3a05a7c2dfdd43b3962ef30c3978141d
- **50.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1000; state="success"; refs: 7aeae4dfc06f44e28df976baf129c9d6
- **50.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:992; refs: cb9eab760e994688ac6c12f3d6d183fe
- **50.10s | G2** Entity state changed: resource moved; state="moved"; refs: 5f11593ebb68409dba93f865739793e3
- **50.10s | G2** Entity state changed: resource missing; state="missing"; refs: 5a9b945c55694c95b3040c9531f111a4
- **50.20s | G6** Action trial completed: 612a71fc3abe40a4967d4aaeb5721aff; obs=gga-1:blarglike:1004; refs: 4ccc604aaf7e4f0d9fbc4f5f766f1754
- **50.20s | G2** Lifecycle success; obs=gga-1:blarglike:1004; state="success"; refs: 6d87470d9f144eafa44b53181714b6bc
- **50.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1000; refs: d6b85b3554c24cf5a0e431ae1ed0e391
- **50.36s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 41acf1d87f1d4b1782a7442e3051e85c
- **50.36s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 5bff230de96d42df87b229c44f0400ea
- **50.36s | G2** Entity state changed: resource missing; state="missing"; refs: 9a2b6b5e83ea4050b35520d6c3d4a78b
- **50.40s | G2** Lifecycle success; obs=gga-1:blarglike:1008; state="success"; refs: e7fb734f8c0d4905bbb81f7e222b2e28
- **50.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1004; refs: e245a0e9396d4dacbc689c0c8675ec5f
- **50.60s | G6** Action trial completed: 2416759b747643768cc249858f6f52c9; obs=gga-1:blarglike:1012; refs: 17698b3d7b08471bb08697c178399236
- **50.60s | G2** Lifecycle success; obs=gga-1:blarglike:1012; state="success"; refs: 1917c9a10e9f4a0791e87fa80d282738
- **50.63s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 547f5b2edbfa4a7d827f2465f48ff161
- **50.63s | G2** Entity state changed: resource missing; state="missing"; refs: 8d7f2a114dc642b28c51b3feb9bf6a44
- **50.63s | G2** Entity state changed: resource missing; state="missing"; refs: 6a3b43f657a24e8abd7cb09af3d57ea6
- **50.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1016; state="uncertain"; refs: cf6ecfe06f324b10a35e3e1a3a300055
- **50.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1008; refs: a74bf319bb454511ada4ef45ff7ef01c
- **50.92s | G2** Entity state changed: resource missing; state="missing"; refs: 9c0223f71b0e4bf0b76b3c427faa57bf
- **51.00s | G6** Action trial completed: 6e8d1382f8194ebb8570f2e5c2810c8a; obs=gga-1:blarglike:1020; refs: 4f97464ba1df4cd8bc8f867f146c6587
- **51.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1020; state="uncertain"; repeated 3 times through 51.4s; refs: c64108117ac542adaae2149d4908351f, 38d43f18cb5b4e82abc81633c1f99d4f, 8b375ba180974aa1bc5a5076ad869486
- **51.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1016; refs: 980ab330df874dd88e0a57b7ac826e86
- **51.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1028; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 51.6s; refs: 95c2ee8150674aff88e0e60314dee3e6, 7928baa6a4d24bddaccc49d18717a4da
- **51.40s | G6** Action trial completed: ea72fb8786ec4a489255df7871d4de47; obs=gga-1:blarglike:1028; refs: 437dd86903e44a52bb7cecbfc4950983
- **51.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1020; refs: 9a16d5e74add443f8efeed0746e53873
- **51.47s | G3** Tactical recommendation selected; obs=gga-1:blarglike:772; changed_cpu_decision=false; visual=unclear; repeated 67 times through 80.12981366994791s; refs: 2ea82ac0b3a740ec897c2099638f1bbb, 04c1bf3c6e71439aa847a9aa7f18b624, f032419111f740afab8287548ce3f1be, +64 trace refs
- **51.48s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 2a45b505614149a7a8b518900991aa75
- **51.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1032; state="success"; refs: c381df20c8c548d185559f489ec64607
- **51.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1028; refs: b04cec2a536c4b029cd0f26fb7099e15
- **51.76s | G2** Entity state changed: resource moved; state="moved"; refs: b4669d715b284cb1a374f77ad98d5056
- **51.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1036; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 52.4s; refs: 2f22cf5cd44f4da3a5e039abf3ef1cda, f3dedf87f0da4ebfb25d7a46838236b5, 343c60680b944b5aaa16db8cc6089d48, +1 trace refs
- **51.80s | G6** Action trial completed: 126bcac05bb048eba9d96e35d0229f33; obs=gga-1:blarglike:1036; refs: ed686546fd0b45d4800334306bdc793c
- **51.80s | G2** Lifecycle success; obs=gga-1:blarglike:1036; state="success"; refs: 5c546e2089b143198acb62befbc4a6d9
- **52.00s | G2** Lifecycle success; obs=gga-1:blarglike:1040; state="success"; refs: 3f1c2d04271141b580c25c7c4ffb48e0
- **52.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1032; refs: 97d28be8838f45c58c2d6571cab4e066
- **52.04s | G2** Entity state changed: resource appeared; state="appeared"; refs: 56f5feb544c14104819be9f8a1df287d
- **52.04s | G2** Entity state changed: resource missing; state="missing"; refs: 3407e3e7878a495cac148daaa106607d
- **52.20s | G6** Action trial completed: 5dc5d3c81f024a1abc0a699158168ac4; obs=gga-1:blarglike:1044; refs: 5497379304444a659f3fc845406d331f
- **52.20s | G2** Lifecycle success; obs=gga-1:blarglike:1044; state="success"; refs: be5ef8d9982441e9bf6b4f3f829e278c
- **52.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1040; refs: 7d53710d33de44a0b76cdc10d8e26dfe
- **52.31s | G2** Entity state changed: resource appeared; state="appeared"; refs: eee7db1d55694749a5b00cfbfc2d3205
- **52.31s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 2f2d8d112b6d45b780c92d4559d936ab
- **52.31s | G2** Entity state changed: resource missing; state="missing"; refs: be5a996eba5c4cf393183072f7eaf7cc
- **52.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1048; state="uncertain"; refs: 58c00cd8081145fc84c10bb859ac4e28
- **52.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1052; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 52.8s; refs: d5581783df6045fdab27e70003d0ae6d, 18b4d648441e4647b2461c8834c323a0
- **52.60s | G6** Action trial completed: 3c245bf97e744c53bee4f1d7a84b1224; obs=gga-1:blarglike:1052; refs: 73d3d1c9b31046be83cbc70779800af4
- **52.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1052; state="uncertain"; repeated 3 times through 53.0s; refs: 6a7cad8a381a4cf1b6af2034f4d2975c, 52ff4f9cd1374ea08ee75e3936a47699, 357ba272d2c94b49b9a533fb0ec54c21
- **52.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1044; refs: 758c903ee9314d6ab23b46dee0352006
- **52.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1052; refs: 3f2556a0b4f046ccb84cab39619dbba1
- **53.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1060; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 54.4s; refs: 992c7a5bbad04d3ba033d905417bf2af, 17cccc92ecad49d486bd2a4b019c9724, e521d07a5ba84f65b0a8cabc0317ed1c, +5 trace refs
- **53.00s | G6** Action trial completed: bde3185484824d1b912124bb62934f31; obs=gga-1:blarglike:1060; refs: 7adf129bc17b4d57bec4120a997755e3
- **53.12s | G2** Entity state changed: resource missing; state="missing"; refs: 3ef73b8bc15944ee878ef1074a447d31
- **53.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1064; state="success"; refs: e393d716fe4140faa60cc0bfa0c5192e
- **53.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1056; refs: 4b496c9012f147809f7caf681a40b5e9
- **53.40s | G6** Action trial completed: d639844033574e7f8ecc9ce1fc856368; obs=gga-1:blarglike:1068; refs: a75d21a208264243ac3461dfec7fa5c4
- **53.40s | G2** Lifecycle success; obs=gga-1:blarglike:1068; state="success"; refs: e2fc251cf9c240e38d02a770f5da41b4
- **53.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1064; refs: 18e54f0917c248028e3f913ea2f941a7
- **53.60s | G2** Lifecycle success; obs=gga-1:blarglike:1072; state="success"; refs: 29849d5d13bc4bc88d380a60628276e4
- **53.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1068; refs: 3c7d27028c6d427c8100d40474cab44a
- **53.80s | G6** Action trial completed: 4f0d4d2b740f4e57b972d43beb2f2500; obs=gga-1:blarglike:1076; refs: 8051d686e5ef4500b7c235884943759d
- **53.80s | G2** Lifecycle success; obs=gga-1:blarglike:1076; state="success"; refs: 8b864d02d03e4a43b99031ddbe059542
- **54.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1080; state="uncertain"; refs: b853e478d555462d935c7b43d9c7788d
- **54.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1072; refs: 3ff5e558532e4679ab3f2c8faed3ab21
- **54.20s | G6** Action trial completed: df55d500c86e4ba08f9d8235f43c13f2; obs=gga-1:blarglike:1084; refs: d6f573c68b794874910692e9d9b1b45b
- **54.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1084; state="uncertain"; repeated 4 times through 54.8s; refs: 5e892066a753499ca0af12e356ce23a3, d1a5b5fef2034ed58a59a0e52fb341c9, 8c0c7f09b0934035a6575f50a6d89bc6, +1 trace refs
- **54.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1080; refs: 73cc3a78598b4b82a2cb1e251ee5a4f1
- **54.25s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 19f40c1eb7fc4e9183c3d79a397cc88b
- **54.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1092; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 54.8s; refs: abb1f08646254988982dd0c3f99ee1cc, cedbfab317804582ac0aa48cb4c95c63
- **54.60s | G6** Action trial completed: 635cc04c54e04de59e0be726b94e6ec8; obs=gga-1:blarglike:1092; refs: 7897773af7a04f1d8d3ed049c64275f2
- **54.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1084; refs: bd4d1c1ad5f54a2f8fdb7031093102fd
- **54.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1092; refs: 04b0b04d1be54a68a2edd84812f3b522
- **55.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1100; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 56.4s; refs: c529c6d402e74a9280956a8f81f933b2, 61fcf841b8d94b6b9779916e7f81bb21, 545b605c4f3a4cbb9b0ca8f754b260bf, +5 trace refs
- **55.00s | G6** Action trial completed: d5b89416a372480ea9435f779b04ff68; obs=gga-1:blarglike:1100; refs: f098eadc3719416aa682cf998d5223a8
- **55.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1100; state="success"; refs: cecafc7b9b644fc7bb01739c0f416e46
- **55.03s | G2** Entity state changed: resource missing; state="missing"; refs: 38b63123dd4841b398839a12ff8ec97c
- **55.20s | G2** Lifecycle success; obs=gga-1:blarglike:1104; state="success"; refs: c3cdd16330fe43d3ad0d3b592c05d2ba
- **55.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1096; refs: 2411e37c7eaf4901a980cbbe026eca39
- **55.40s | G6** Action trial completed: ef4ddb3c56384c8da370c46a35734a03; obs=gga-1:blarglike:1108; refs: 14417a590ed6425e9343ff0051e5011e
- **55.40s | G2** Lifecycle success; obs=gga-1:blarglike:1108; state="success"; refs: 9855a55136f84f9585548084be8904fc
- **55.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1104; refs: 1da87def11e0475c9bf9703163db2346
- **55.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1112; state="uncertain"; refs: 125d27fcf7d142bea38665bb3661a2ac
- **55.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1108; refs: 7042702f3e86485dbc833950edabe4f3
- **55.80s | G6** Action trial completed: dfd5070657e9428ab860ec44d33aa52b; obs=gga-1:blarglike:1116; refs: 6914a25784614fdb845a04b51c44afdb
- **55.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1116; state="uncertain"; repeated 5 times through 56.6s; refs: e7a5b22c14a742648181814b5ab7b85b, b41d114674ae46dca53cb8401048587f, 1990b8730b5846e1a27029cf3ef2c134, +2 trace refs
- **56.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1112; refs: d24e674ea26e48b58f8f4f522c709e98
- **56.20s | G6** Action trial completed: eb9994b826bd4eb48245c3e9d4df5e32; obs=gga-1:blarglike:1124; refs: ce2b444ab55646dc907d67cab2b707d3
- **56.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1120; refs: 1857dbe228f74eb1a499c7b2a3599c0f
- **56.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1132; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 56.8s; refs: f2a040a00eeb45e5b6c7de18272adf0f, 00a5246353af45b9bd3d182b1f21b3ff
- **56.60s | G6** Action trial completed: 6b06c3b251f346f1a467e5cac93c2f9e; obs=gga-1:blarglike:1132; refs: 3c9bf6bd46ee4daea3cbeef6a0863412
- **56.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1124; refs: 13172db5528f4b34ab21b2c6e85b61f3
- **56.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1136; state="success"; refs: 9647404ef3dc491d9f812a27a43d649c
- **56.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1132; refs: 24f819ace44d4363a40430ed3b73de72
- **57.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1140; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 58.4s; refs: 412cfffcdf5247aca52059c186ef5db0, 11215399c5114dc3aa6622b2a5296801, 056e0ced4aa5435db978129860554539, +5 trace refs
- **57.00s | G6** Action trial completed: 75d65a6917f34ad99c53aa65a0b6377f; obs=gga-1:blarglike:1140; refs: 8b228a6615d64ac68fd4892b20af646c
- **57.00s | G2** Lifecycle success; obs=gga-1:blarglike:1140; state="success"; refs: b838a878e8664cb79dd466f307990242
- **57.20s | G2** Lifecycle success; obs=gga-1:blarglike:1144; state="success"; refs: 1ea9983012c74fbca5e27a2cf69cc80c
- **57.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1136; refs: ad955bc580074a6cb772605ce42583b4
- **57.40s | G6** Action trial completed: 25f2f8b8add64efd91715d1c76688a8c; obs=gga-1:blarglike:1148; refs: 011ba9ee4037439ca41aa8d629dc899f
- **57.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1148; state="uncertain"; refs: 15c6a6eb5d424982a51879393389b163
- **57.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1144; refs: d0275922e2e648419653c64370ea3bca
- **57.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1152; state="uncertain"; repeated 5 times through 58.4s; refs: edfc2548161d43a692a51b487826c224, 4f95d1060b3c480a87261c1373cc33d7, e53c9467d3d0490c97ca6b19108ace33, +2 trace refs
- **57.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1148; refs: fd23dc64912049acad49a73d3c8b6955
- **57.80s | G6** Action trial completed: 06de8f048b2b45d2b2843a04f72ef90f; obs=gga-1:blarglike:1156; refs: 2d8cd82e02e7407ba326d0ddeed20b65
- **58.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1152; refs: 05cf28b9b74040a9b9b9326175985500
- **58.20s | G6** Action trial completed: d255100ccc2b429aae55a6ea7c633901; obs=gga-1:blarglike:1164; refs: 097656155db84c5282eeb2b774fcdc4e
- **58.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1160; refs: ad400c079ebb4c7aa01ecbcf318ba23a
- **58.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1172; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 58.8s; refs: 1b68f1fdedeb4b2aae2b4b77fa75af79, 7f327b405ec34ffa951c422730288aff
- **58.60s | G6** Action trial completed: 977517798fb9480781660652d2a265d3; obs=gga-1:blarglike:1172; refs: 320efd714c1e44a099b6d9317f5c128c
- **58.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1172; state="success"; refs: 22ecacc574d649eaac17791172a2e5be
- **58.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1164; refs: 5a7483de8d35442c82caef3f467dd4d3
- **58.80s | G2** Lifecycle success; obs=gga-1:blarglike:1176; state="success"; refs: 3e8ecc97298d4723bb965aa927eb9129
- **58.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1172; refs: 7a43a0bd52c24e779aec947562674b94
- **59.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1180; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 5 times through 59.8s; refs: 80fd539ec5a54897b83fc27ba921e312, 3279e01829ce43af8999b585dba65fac, 59504a76008349c49eac5376eb2c402e, +2 trace refs
- **59.00s | G6** Action trial completed: 4dca0ddeee61408c82e0b31415bfd21e; obs=gga-1:blarglike:1180; refs: 68dd7bc11d724b74a8f68cc43c51a49f
- **59.00s | G2** Lifecycle success; obs=gga-1:blarglike:1180; state="success"; refs: daeff364ea804f22b71ded50040385fc
- **59.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1184; state="uncertain"; refs: d36315a25fbc44f98bb128b404fccbf2
- **59.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1176; refs: c7cfc4ce752a4418a8f4a95de3fdeaa3
- **59.40s | G6** Action trial completed: 3efcaa20547b4267b993e00654d58db7; obs=gga-1:blarglike:1188; refs: 65a5d507400d46bfbb1cffd3bbada7b0
- **59.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1188; state="uncertain"; repeated 3 times through 59.8s; refs: 35405e97ca264635a91c6fbbaa67df10, d94bb3fe6da74c23858d2226af66d3cb, 2e4cf6c2598346a8b60f66090eeb31c1
- **59.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1184; refs: c7576150b3e24568acddefffbc81983f
- **59.60s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1192; reason="lifecycle_state_not_applicable:uncertain"; refs: 72d5605e7ab84c4b9a91a63e7e02ff49
- **59.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1192; reason="lifecycle_state_not_applicable:uncertain"; refs: 6e3ceafea5824ce9aaf44a00d103aa21
- **59.60s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1192; reason="lifecycle_state_not_applicable:uncertain"; refs: db01a1b68a4e45e786ca8830bf5b5e02
- **59.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1192; reason="lifecycle_state_not_applicable:uncertain"; refs: f4abb3649424471ea9238ef3b7f3d33d
- **59.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1188; refs: 5aad499ad4ac4fadaa5fff12ed8ebea6
- **59.80s | G6** Action trial completed: 5ee6f49b31b842a89dc5f2c5d3cd6455; obs=gga-1:blarglike:1196; refs: 91f3cf187f0745cd9fa8803cacfead89
- **59.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1192; refs: 9920bb68ff664720a181dd3aaf589e2c
- **59.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1196; refs: ae95e6a89ba54c42b92c4bbc84218c21
- **81.04s | G4** Inputs released during interruption; refs: b55673b063744839a605ffd0adf2e65f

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

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `81.161s`; investigation duration this resume: `344.081s`; cumulative investigation duration: `344.081s`; per-issue limit: `200s`; new calls: `3`; recorded calls: `3`; reused results: `0`; remaining budget: `1270.098s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-IDENTITY-01 | incomplete | incomplete | 103.99 | 200.0 |  |
| V887-03 | incomplete | incomplete | 148.117 | 200.0 |  |
| V887-04 | incomplete | incomplete | 91.974 | 200.0 |  |

Codex reported 3 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


