# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.32", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 88.50533899385482, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f7a45bb1b2544ea2a364bf9252e05bf1` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ddc20d1ed93a4087a6ff3e13039a2071` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c3739f7540c64d898dc49025a10563fc` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `04317ea1d9ed4b5990efc639e57c5ac2` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1526d391c5444b64b4d9038d94589dab` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2cfe9cca59ff497d8d73eb004f1b946a` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ae16e30d2592411c8d4c0f8b964d5090` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f1521c443a364493b2a527c67f9745f5` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4294a972979949d59e3df15c57e78b3a` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4fb1598008b44b46b64455932a0eab62` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f6a359b505af4196b7f17808462a110d` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e714243576274236ab3a44b9d7028430` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 13, "motion_identity_observations": 13, "physical_input_events": 172, "semantic_identity_observations": 0, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6cbcbfbffddf49f68d6d4d98b8021090` at `16.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e156354ffddb4204ac672093087d9f64` at `16.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `28f01e1d495a4d74919630feb4072a61` at `16.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7231c45912934b5cadbec5d8c1ef3c58` at `16.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3ebbe62618934db0ac2fe1fae9ad2581` at `17.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e7bfedb0dc9a4fdcaf0785682a329bb4` at `17.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d674e6f2e674412b91449b2ac9700a67` at `17.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `698cefd13d4a4a19ae724ef8eb2d8c9c` at `17.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b8f81542786343bb87a4368d0f816af0` at `17.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `87409bd909b94767941aa266e3cfa7c7` at `18.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `922a147939d4481188add6b7db2bb6f8` at `18.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2934c9a3819b426191df1d85e03d4388` at `18.4s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_2037_r01"}]}}`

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
Value: `{"event_count": 5394, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 5, "samples": [6.281306050950661, 15.783965167007409, 28.910083775990643, 6.4323265759740025, 5.628056610934436]}, "macro_acceptance_attempts": 2, "macro_compilation_attempts": 2, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 2, "macro_typed_compilation_successes": 2, "macro_validation_attempts": 2, "macro_validation_successes": 2, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 2, "macros_interrupted": 0, "macros_rejected": 2, "model_calls": 6, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 2, "macro_scene_or_episode_invalid": 2}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2772, "prompt_tokens": 120531, "total_tokens": 123303}}, "bytes_written": 20613427, "dropped": 0, "dropped_essential": 0, "events": 5332, "finalized": true, "flush_complete": true, "flush_duration_s": 8.996902033686638e-05, "instrumentation_overhead_s": 1.1056021058466285, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.19803176377899945, "total_instrumentation_overhead_s": 1.1056021058466285, "trace_bytes": 20613427, "trace_writer": {"bytes_written": 20613427, "dropped": 0, "dropped_essential": 0, "events": 5332, "flush_complete": true, "flush_duration_s": 8.996902033686638e-05, "instrumentation_overhead_s": 1.1056021058466285, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.19803176377899945, "total_instrumentation_overhead_s": 1.1056021058466285, "trace_bytes": 20613427, "write_errors": 0, "writer_busy_s": 1.053455712273717, "writer_terminated": true, "written": 5332}, "write_errors": 0, "writer_busy_s": 1.053455712273717, "writer_terminated": true, "written": 5332}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.076484, "p95_s": 0.0871, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.0146876074863604, "p95_s": 0.017319718026556075, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.111116, "p95_s": 0.1286, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `77d5ba42feeb4fc092fc1bb4ecbc9de1` at `80.0627836160129s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.3111829509725794 s; successful requests 297/297; stage samples 1185.
Value: `{"recommendation_age_s": {"count": 294, "mean": 0.2871320358989127, "p95": 0.3111829509725794}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 294, "mean": 0.2871320358989127, "p95": 0.3111829509725794}, "inference_s": {"count": 297, "mean": 0.07366135195156352, "p95": 0.11994716292247176}, "preprocessing_s": {"count": 297, "mean": 0.03148432401979424, "p95": 0.06846946198493242}, "queue_s": {"count": 297, "mean": 0.03626874922178937, "p95": 0.07606013002805412}}, "submitted": 297, "successful": 297}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 294, "selected": 0, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 6, "responses": 6, "unmatched": 0}`

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "official_executor_teardown": {"count": 0, "samples": []}, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `{"count": 1, "samples": [{"duration_s": 21.8, "end_s": 59.8, "first_observation_id": "gga-1:blarglike:760", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1196", "lifecycle_owned": true, "preceding_execution_id": "84329c838221478c8116ac5259319ec0", "start_s": 38.0}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1e767ddac83d42ab9364aa7fb86ed47d` at `38.0s`.

### R-10 — Lifecycle ownership: FAIL
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: Prolonged gaps with valid action proposals.
Value: `{"count": 1, "samples": [{"duration_s": 21.8, "end_s": 59.8, "first_observation_id": "gga-1:blarglike:760", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1196", "lifecycle_owned": true, "preceding_execution_id": "84329c838221478c8116ac5259319ec0", "start_s": 38.0}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1e767ddac83d42ab9364aa7fb86ed47d` at `38.0s`.

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"blarglike": {"decision_count": 298, "lifecycle_samples": 298, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 172, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 298, "cpu_suppressed_by_lifecycle": 129, "dispatched_actions": 172, "effective_actions": 173, "physical_inputs": 172, "selected_action_decisions": 173, "selected_decisions": 298}}`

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
Value: `{"deadline_comparisons": 5, "games": {"blarglike": {"count": 5, "median_s": 6.432327, "p95_s": 28.910084}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 6.749744412023574}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.18518518518518515, "lifecycle_s": 59.39999999999999, "observed_s": 10.999999999999996}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.39999999999999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 1, "cues": 10, "unattributed": 1, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 6.749744412023574}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_2037_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 6.497636679909192, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.013018644996918738, "provisional_before_first_decision": true, "request_id": "28230d266d9743ee976be6bc6c55a94f", "stage_timings_s": {"commit_s": 0.20063852600287646, "eligible_wait_s": 0.0008299379842355847, "inference_s": 6.281306, "request_preparation_s": 0.0002447590231895447, "route_to_request_created_s": 0.001589193008840084, "scheduling_s": 0.011704809032380581, "validation_s": 0.00045413197949528694}, "validated_objective_delay_s": 6.496173753985204}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 89, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_2037_r01_01_blarglike_blarglike", "guidance_event_id": "423d52271ab34935974b636fe364fda2", "guidance_request_id": "28230d266d9743ee976be6bc6c55a94f", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2037_r01_01_blarglike_blarglike", "guidance_event_id": "9f53855457c449c9a6fa3067847a9da8", "guidance_request_id": "28230d266d9743ee976be6bc6c55a94f", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2037_r01_01_blarglike_blarglike", "guidance_event_id": "49e67c79eb624a57b77c4ca87718da40", "guidance_request_id": "28230d266d9743ee976be6bc6c55a94f", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2037_r01_01_blarglike_blarglike", "guidance_event_id": "705ed5e6f2a742339fddf2944119f1cb", "guidance_request_id": "28230d266d9743ee976be6bc6c55a94f", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2037_r01_01_blarglike_blarglike", "guidance_event_id": "4b7127b142944fecbd8d7f3f9787490e", "guidance_request_id": "28230d266d9743ee976be6bc6c55a94f", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `423d52271ab34935974b636fe364fda2` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9f53855457c449c9a6fa3067847a9da8` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `49e67c79eb624a57b77c4ca87718da40` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `705ed5e6f2a742339fddf2944119f1cb` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4b7127b142944fecbd8d7f3f9787490e` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c25cb8e0201c494faa8a7c2f5dfba922` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6a8a90e3080d4be6b98aeb49598ee270` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `daf8ecf2eb9245bd85cbc80afd22fc73` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d2177daed9ca4dd48e858b865263984a` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `54f69c90868e49f381079f7507dfd23f` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `085d746b0ec34b7da46c8b0fd423fad7` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `31659fede51040eabc82e20fb010d730` at `7.6s`.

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
Value: `{"context_reuses": 0, "events": 275, "malformed": 0, "scene_transitions": 0, "trial_events": 275}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 223.324 | 0.008964575962679173 / 0.011077912990003824 | 298 / 0 | 169 / 129 | 0 | 0 | 169 / 0 | 172 | 0.23484553619109225 / 0.25742384896147996 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 297 | 222.575 | 0.10611870673740666 / 0.18473941495176405 | 297 / 0 | 0 / 294 | 6 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 294 (100.0%) |
| Strategic LLM | 6 | 4.496 | 12.6071478 / 28.910084 | 5 / 0 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 6 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 172}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.008964575962679173 / 0.011077912990003824 | 298 / 0 | 169 / 129 | 169 / 0 | 172 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 297 | 0.10611870673740666 / 0.18473941495176405 | 297 / 0 | 0 / 294 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 294 (100.0%) |
| Strategic LLM | 6 | 12.6071478 / 28.910084 | 5 / 0 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 6 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/294 | 0.0% | no attributable action-effect or objective-progress evidence (288); recommendation rejected without an execution outcome (6) |
| Strategic LLM | 0/6 | 0.0% | no accepted, applicable guidance influence record (5); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 147 / 2 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 1 | 40 | 40 | 1.0 | 0 |
| 60.0–80.0630293970462 | 0 | 0 / 2 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `092a1bbdf9f142d3bc9df0655cb7e156` |
| 1.2 | 0 | 0 | 0.0 | 0 | `3d59c578a7f944bc8e1db49ac4d34a7f` |
| 2.2 | 1 | 1 | 0.0 | 1 | `32bcace8d45d42ad804ea5b40e4c3067` |
| 3.2 | 1 | 1 | 0.0 | 0 | `60937d6a09b54f3e9f67018bd6501db3` |
| 4.2 | 1 | 1 | 0.0 | 0 | `9dd6c969cdda4ce296e7cb9e7a9b8acb` |
| 5.2 | 1 | 1 | 0.0 | 0 | `531a55cb0f69496792f0d6846349dd37` |
| 6.2 | 1 | 1 | 0.0 | 0 | `44aebcf85eb24c6e82c668debf824e30` |
| 7.2 | 1 | 1 | 0.0 | 0 | `07f75914e2144055a7bb3ef97d367d14` |
| 8.2 | 1 | 1 | 0.0 | 0 | `d1014545e0a2476484dade2a9099043b` |
| 9.2 | 1 | 1 | 0.0 | 0 | `2bf46971ac154f31b0fe539c57d16fae` |
| 10.2 | 1 | 1 | 0.0 | 0 | `3aa6f338786f4ce1980c6ce2a6ff436e` |
| 11.2 | 1 | 1 | 0.0 | 0 | `2f921cc44b7a478cb408387ded703c2e` |
| 12.2 | 1 | 1 | 0.0 | 0 | `5a142294e66d4ccc8a4956aa8a7196f7` |
| 13.2 | 1 | 1 | 0.0 | 0 | `2479b948a6b5463bb0090c911b3c52ac` |
| 14.2 | 0 | 1 | 0.0 | -1 | `929c20f8be9046ed8c7c04bb2d303901` |
| 15.2 | 1 | 1 | 0.0 | 1 | `5a8506ddc267487995ed2ad86538e629` |
| 16.2 | 1 | 1 | 0.0 | 0 | `854e47b382d64c549bdf23d4ddcae770` |
| 17.2 | 1 | 1 | 0.0 | 0 | `eea5a38062ee47dbb82a6f0672e2953e` |
| 18.2 | 1 | 1 | 0.0 | 0 | `e8aefb213bda47d7a956d0d18d557da9` |
| 19.2 | 1 | 1 | 0.0 | 0 | `f8f712edf40b413c971700bfe9fec992` |
| 20.2 | 1 | 1 | 0.0 | 0 | `1f2600e7f1ef464ea157328b5a5bdf8f` |
| 21.2 | 1 | 1 | 0.0 | 0 | `cab0a543a29f41c6b42f5c2719b3e5ce` |
| 22.2 | 1 | 1 | 0.0 | 0 | `071c3b6a90074b6191d605c7d2c5a601` |
| 23.2 | 1 | 1 | 0.0 | 0 | `67dfb0ce5cee48cb970f683d1ec6a9c3` |
| 24.2 | 1 | 1 | 0.0 | 0 | `c0e10f9be59540a9b72881525fbbf1ab` |
| 25.2 | 1 | 1 | 0.0 | 0 | `e7f658d444ea461988df777ba3a7e5bf` |
| 26.2 | 0 | 1 | 0.0 | -1 | `98014778f46e47bc9d21e571dd2c5b2c` |
| 27.2 | 1 | 1 | 0.0 | 1 | `146eb14ea2b645209f724a5af9fffd37` |
| 28.2 | 1 | 1 | 0.0 | 0 | `2b36d670a62341d184048fe7ca43f0b0` |
| 29.2 | 1 | 1 | 0.0 | 0 | `54a9c61d488649bd94241afa31717d2e` |
| 30.2 | 1 | 1 | 0.0 | 0 | `9a6c9ec2f504464a9009ce61645b4011` |
| 31.2 | 1 | 1 | 0.0 | 0 | `bbcd9f3b96e04a13b7296d9e2ae132dd` |
| 32.2 | 2 | 2 | 0.0011098779134295228 | 1 | `85a096bd3bee487984b4322acbd0b333` |
| 33.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c7fcf1586b4a484f93c0bf9ccc1febf4` |
| 34.2 | 2 | 2 | 0.0011098779134295228 | 0 | `79d2a49b0e8d46f6aeeea14ae7788449` |
| 35.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e1f1b7919f2145cd9e18978ae9fd135f` |
| 36.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3cdcca2b8fbe4325ae4a8c972959bc91` |
| 37.2 | 2 | 2 | 0.0011098779134295228 | 0 | `9771045a83d24a92b963b6235dca4bde` |
| 38.2 | 2 | 2 | 0.0011098779134295228 | 0 | `49ef14dbe97047f3833a7db23f426304` |
| 39.2 | 2 | 2 | 0.0011098779134295228 | 0 | `1f0710fa0025438f8ba75806d77203b8` |
| 40.2 | 2 | 2 | 0.0011098779134295228 | 0 | `2c1bec60901b4fa2aca3d7a2b031a295` |
| 41.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7f981155265e4d48b0d06c1ae3c8f772` |
| 42.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a1981be207e341529663de7ba4cb59d4` |
| 43.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8c51e24e72574e94a49c2acd4fc435b2` |
| 44.2 | 2 | 2 | 0.0011098779134295228 | 0 | `be9982de5ea5428e9dc798ddac8d6308` |
| 45.2 | 2 | 2 | 0.0011098779134295228 | 0 | `0c7a35e106e04bf782665b8971d4cfd1` |
| 46.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8ea4711ec11545e99afbc8f4fcfd2c7c` |
| 47.2 | 2 | 2 | 0.0011098779134295228 | 0 | `6f2e85bb435b4e9db5453ddd78e0b6cf` |
| 48.2 | 2 | 2 | 0.0011098779134295228 | 0 | `9fdfa8e9fdd547008697db261fc68c1e` |
| 49.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d87b7857052b4d60b2e3b944d38aee77` |
| 50.2 | 2 | 2 | 0.0011098779134295228 | 0 | `6cabbad3410a4915acb4259d90333c70` |
| 51.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d0727dec7d8846cab0857e38715cd266` |
| 52.2 | 2 | 2 | 0.0011098779134295228 | 0 | `cafca969aa4e4722a9b7dafcb54eeb6e` |
| 53.2 | 2 | 2 | 0.0011098779134295228 | 0 | `afcc7243359d4492a53cdc950c4702ea` |
| 54.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a91917bd3f3540859cad358d5ce25ee9` |
| 55.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8712ebe299d84e62b4b8683b63ee8787` |
| 56.2 | 2 | 2 | 0.0011098779134295228 | 0 | `37aaaa967ff8481195c6a4e5497e900c` |
| 57.2 | 2 | 2 | 0.0011098779134295228 | 0 | `07971a841d884cac87c799ea7c752c05` |
| 58.2 | 2 | 2 | 0.0011098779134295228 | 0 | `223a969ec1774e439f18549543ac108c` |
| 59.2 | 2 | 2 | 0.0011098779134295228 | 0 | `da8b8b35d29d44ff959e2843d2d66a72` |
| 60.0 | 2 | 2 | 0.0011098779134295228 | 0 | `836cb33a95f44523ac9aaf2fc4af748e` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 7fafb3c61ae7491f9cf33a03896a9aea, 99ed6b9cacfb4d15a8832ad184d3e518, 744072d60134489094fa37bbd1d16a77, 95cbd64957aa4d64867230262d65735b, c70b3b39a5fb45c282108b2b607648ee / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | 7ae491c2fb254512926625444b73eb79, 10296636c45b4541bc9add9f24eeb85c, 5f651a9da557405fa299fd6520ca2212, 2b37aafe8cf74c1cbf28b6bdc0cdc10c, 6bdf8087daaf4886bb9a378109d5a864, 8d7760a649c042a8ad16f47e4110558e, 60ef661291e74f6a8c475a37e5fc82c4, bdd5fdd201a342908a98ef6eb4c14c64, 13042b78d5ac42caafb7f3e65413f77b |
| repeated_stagnation | ineffective | 0.9 | d5620ab5328f49cbbe5bc91fb2b5c944, ed19d0b85eb44c6982976af348a8eda0, f8f3e9bf44e345cb8b668e68c703ffae, e941e8425f1240bfaa992d15cd124ed9, 6393772aa1974b63963fcfaf609d1571 / action:88dec47c43791522 | 09a28316ef7f41cc9e222007698fa95d, 0bc153f96af142a08a17d0688c789baf, eaa5fc01b2a74e93b349c7f1e3d93903, 115fc80273a24a94b3079d147ebb90c7, c341e3b3a08446ae97c1f02828b8f288, 50bb3ea283a84a3db1420b2e6ca29faf, 42f7f4e8ab894af7b621bd3337d9f61c, f0966cf538794a92b6ef514214f94b5f, aea8e32d17704bd8a83f393a191f970c |
| repeated_stagnation | ineffective | 0.9 | d5620ab5328f49cbbe5bc91fb2b5c944, ed19d0b85eb44c6982976af348a8eda0, f8f3e9bf44e345cb8b668e68c703ffae, e941e8425f1240bfaa992d15cd124ed9, 6393772aa1974b63963fcfaf609d1571 / action:88dec47c43791522 | 41f523fe6ce64b97abb1d53f8ab616d5, 0bc153f96af142a08a17d0688c789baf, eaa5fc01b2a74e93b349c7f1e3d93903, 115fc80273a24a94b3079d147ebb90c7, c341e3b3a08446ae97c1f02828b8f288, 50bb3ea283a84a3db1420b2e6ca29faf, 42f7f4e8ab894af7b621bd3337d9f61c, f0966cf538794a92b6ef514214f94b5f, aea8e32d17704bd8a83f393a191f970c |
| repeated_stagnation | ineffective | 0.9 | d5620ab5328f49cbbe5bc91fb2b5c944, ed19d0b85eb44c6982976af348a8eda0, f8f3e9bf44e345cb8b668e68c703ffae, e941e8425f1240bfaa992d15cd124ed9, 6393772aa1974b63963fcfaf609d1571 / action:88dec47c43791522 | 587db633ab1a4c17b67d434940c3cf58, 0bc153f96af142a08a17d0688c789baf, eaa5fc01b2a74e93b349c7f1e3d93903, 115fc80273a24a94b3079d147ebb90c7, c341e3b3a08446ae97c1f02828b8f288, 50bb3ea283a84a3db1420b2e6ca29faf, 42f7f4e8ab894af7b621bd3337d9f61c, f0966cf538794a92b6ef514214f94b5f, aea8e32d17704bd8a83f393a191f970c |
| repeated_stagnation | ineffective | 0.9 | d5620ab5328f49cbbe5bc91fb2b5c944, ed19d0b85eb44c6982976af348a8eda0, f8f3e9bf44e345cb8b668e68c703ffae, e941e8425f1240bfaa992d15cd124ed9, 6393772aa1974b63963fcfaf609d1571 / action:88dec47c43791522 | c790678e58ac4177a09951dca7290e8f, 0bc153f96af142a08a17d0688c789baf, eaa5fc01b2a74e93b349c7f1e3d93903, 115fc80273a24a94b3079d147ebb90c7, c341e3b3a08446ae97c1f02828b8f288, 50bb3ea283a84a3db1420b2e6ca29faf, 42f7f4e8ab894af7b621bd3337d9f61c, f0966cf538794a92b6ef514214f94b5f, aea8e32d17704bd8a83f393a191f970c |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `15a101722204405cb2f349c63587fbf4` / `gga-1:blarglike:76` | 9a37307361a4496b873c5fdae490ff0e, bab0ce6ed8a748c68ee853c7439a5aa4 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `03c6aadf93a445d3b8eae657a776f33d` / `gga-1:blarglike:332` | cc0a9ca33235426f9b34a2a49b2c6f13, 8264cdd1ea084661a98bf7f8f6a0788a |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `d45a9c990bed4335945d49d15479b083` / `gga-1:blarglike:336` | b6b934142cdb47dfa1e6047ab7b844b9, 44281394fda44333870c9ab2144cede0 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `72f01d6fadca435daa099af6a090a7fc` / `gga-1:blarglike:348` | 4ed3f0e7011849008e50b3c31a479ab3, 7795c6be87254aca818d4b38af13dfc6 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `ab6fbbe18be34d3ba02ad40b5471da11` / `gga-1:blarglike:364` | 238b156a732d449696a0c35deac2b094, b3410740dc5448e1b7b95d44335a9bd9 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6a58b6e4e514481d9107149e94e3cb95` / `gga-1:blarglike:368` | 445611fc97cc48fdb9f2fe400462dcfa, 3e2941d0df52465a9334e6a4a59aa880 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | 77d5ba42feeb4fc092fc1bb4ecbc9de1 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=294
- **Strategic LLM:** insufficient_outcome_evidence=6

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 1 | 4 | 4 | 4 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=1 | 0 / 0 | 0 | 0 / 0 | 0 | 4 | 0 / 0 | 0 | measurement_applicability_or_extraction | lifecycle_state_not_applicable:success=364 | f92614f6981741308f9098a9fce62c70, faeefb48b1cb49d58eb9da77cd3a05ee, 8b5bc0ee961a46429bd352ce87e0aa85, 49a568eaefc143d99ace5beb165f366f, d1bb235e0b454414a762b32a75df9ef2, 408839d13a2f4d45a53ba868643bf467, 1104cf10d2e54957bb3a9e30297e6c41, de8ab0bd1485477984878a49c9bf5722 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 114 | 6 | 55 | available (187) | no_positive_active_gameplay_evidence=184, two_frame_activity_or_title_transition_confirmation_not_reached=184, no_confirmed_post_dispatch_gameplay_input_interval=180, feature_frame_not_fresh_valid_or_same_episode_scene=167, current_terminal_loading_or_overlay_evidence_blocks_active=120 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 2 / 35 | 10 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=18; assessment_returned_unclear=1; confirmed_execution_not_linked_to_decision=20; not_sampled_within_assessment_budget=14.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_2037_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: f5b8efd4e390404596ecca922e42105f
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 2d0ee424b3004151ae3251732238343d, f5905afe69a749a6a9ac83cd2bf27446, c53b3df9a8cb43ee96ad3e349e28e203, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 29fc73fe2c39403fb62a5deb02befddf
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 42.0s; refs: f92614f6981741308f9098a9fce62c70, 8b5bc0ee961a46429bd352ce87e0aa85, 49a568eaefc143d99ace5beb165f366f, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 314a7801030342758419563f6b80990b
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: f7a45bb1b2544ea2a364bf9252e05bf1
- **0.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 443e2e2d9e564569ba7336ee28edbf21
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 634d9988c66441459b9c006897d73a9f
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 59758aa7d0af481199be29e52f461cb2, 73058902abd34ac082a15992b68d6fc4, 2fa244b2a92244b781bf2ce3c1f3db43, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 1b96e6b707b84221ab81ea01200d57d1, 10b9d77bc6d045d99427587425f1d162, 6498f73826cb49859ebe779a6810dcde, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ddc20d1ed93a4087a6ff3e13039a2071
- **0.80s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 6fd25a6bb77b498aa8acb507a8423822
- **0.80s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:16; refs: a16551c70e78428a87c2d40cc4b12f3c
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c3739f7540c64d898dc49025a10563fc
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: fa2f9eb2b1c34c4bb149d98f88c503c0
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 04317ea1d9ed4b5990efc639e57c5ac2
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 15e4b418cc1b4f2da2c105d2bcf0af71
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: fc0782e59ecb4213833d9588be7819f2
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1526d391c5444b64b4d9038d94589dab
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 8601f045b98544e29ab27e6fb65bfc8d
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 4896f740cbd24be98598be31b8de6d95
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2cfe9cca59ff497d8d73eb004f1b946a
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: ee78515b8ff74ae7a1c7b8e8bd30578d
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 3a70a223769e4f32b2af5e49104d9a87, 8427646f61ff4b49ace3513824ae78b4
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 78c10ab12cc4405fbe1b1638794de41f
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: aa3ed44d0bee4de5ae36a57fc0b74f01
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 15c9f40f3d084090875e3ef64ce162b7
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 5d40f72154a347b9b1d23f1238625521
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.40, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.4; entities=[]; refs: f1521c443a364493b2a527c67f9745f5
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: cf69a30a5cc244b892684ba3dc80468c, df74f33f0c2d49d4a24fba943710fdb3
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 5f651a9da557405fa299fd6520ca2212
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: 3b671f5f380441cf8f86176780c679cf, 945525d4b38046979c989a8fea43c80f, 0400b7667e15452980ae5499d29e95a6, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 0ae142bf8217425fb1464df0df92ff2c, 6a55a73f76344ac7b86fd4a0d78fd4a6
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: f713c85af6ac46ea8b85615ac02616aa
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.59, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.59; entities=[]; refs: 4294a972979949d59e3df15c57e78b3a
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: fc55bbfb012941b2a188b18d8ffe4d3f
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 2f2adbd0621d4e398e1878996f645a28
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.59, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.59; entities=[]; refs: 4fb1598008b44b46b64455932a0eab62
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: a7aef4ed25034f2bb9289036eb6e1371, 3f269aa02e194b48b496ec5c1c315a72
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 649057fc359c42eea68b7f80e503bf2e
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: e600fee7fab0436784d7ac9b5c93727a, 548a46b15f744da3b682cd20e2bfc6e2
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 1e3676c6c1504f8799ca98e946019e40
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: f6a359b505af4196b7f17808462a110d
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 3340a01f24c742649f39d03453c798df
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 0825ac5e2ed7483d904ce80b614ee70e
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: e714243576274236ab3a44b9d7028430
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: c30be91209cf45cda7d0debbc5aba002, 71743cb84f7341588c0f83023011a3c2
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: 6bdf8087daaf4886bb9a378109d5a864
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 369a045963764ebd84835ab86ffcb99e
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 7.8s; refs: 98610f39536b4a7a9e0e400e3462a952, 4214159032eb40b6bfbaf743c9325a3e, ac3ea6744ce2459f82545f4f69838cf8, +23 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 4db8fe109f35479fbd81d1954b1e1c95
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: 3a649c3d919745ffb2b562f7abd1c1fa
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 2385ebb838f04f8ab76af41c7738e9e3
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 15 times through 5.8s; refs: da090561f1e84caa88b12bd7ba839a07, 8af6e27c1884497a888eb8ea90bac7ea, 2095a713ef574289a41fa3509490e859, +12 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: a58baeb2c3044c1ba2184f041373e5d6
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.39; entities=[]; refs: 8a4fce3636b14052b3f885604de62a33
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 24 times through 7.8s; refs: f681e46ada274fc986ff59367fc22bd5, b172d64cf10a40f39c5bcedec753fd50, cf6d43d52fb74c0aaeb5293acdca85a4, +21 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 5.2s; refs: a144854db12c4739a003bbc3f4f9bb24, 49335232e82f43ef82b303c1c1e22d29, f1ddfdbec7444aa3ae8ce659ca38ec2e, +3 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 895c6bcf2e8545a384299a304a5581cd
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.39; entities=[]; refs: 2ea779676ba84f1fa10584d627d7c51b
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 0a97c62099ef4d3eb21dea54c23e64fc
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:693, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:693"; player_identity_confidence=0.55; entities=[]; refs: 244d728bf51349c0b807b49dc75d4300
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 1234900254c54d94bb1028d14dd92ad8
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:693, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:693"; player_identity_confidence=0.55; entities=[]; refs: 15e0b5d1652745cc9ece9a9a7e2ec28a
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: a642d484750048d58c34e81c2cfcaa71
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:693, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:693"; player_identity_confidence=0.55; entities=[]; refs: 2f68945713af4c468aeb44c7bf3b437e
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: e9af07c0ae3a4db4b9045edac7b1fd48
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:693, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:693"; player_identity_confidence=0.55; entities=[]; refs: db97ff2e169642cc9911ff464a6e4cfc
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: d8371317e77b46fa904ac21f6daee4e7
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 6674865295614c4c96183faf9dc2826a
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:693, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:693"; player_identity_confidence=0.55; entities=[]; refs: 640f5cd2b0724562b1e1555bdc100569
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 613a3a36f8434f0ba46605d529c12c6e
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:693, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:693"; player_identity_confidence=0.55; entities=[]; refs: 3f5b03291e334bcdbaa22d7e1ac9cb59
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: e248d38e82c0465297c807e0aeef9689
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:693, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:693"; player_identity_confidence=0.55; entities=[]; refs: 8b45f49b450c426193e7b467975dbb4e
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 52680181dde64a37aff1daa48b6acfd9
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:693, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:693"; player_identity_confidence=0.55; entities=[]; refs: 44a2888592f045789c34dcb1e1f0fb3b
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 56e5d688ac574ec59db0302a3333690d
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:693, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:693"; player_identity_confidence=0.55; entities=[]; refs: 467d6b7817794c59b9e40e9cfe7a9e6b
- **5.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:108; expected_effect="produce the documented effect of ArrowUp"; refs: a97590b582cc42d4be2068a27f433479
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 0cbcaab441434c659b6decb6ee19dd86
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 05630907db9841c492f24ce0a5a75f82
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:693, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:693"; player_identity_confidence=0.55; entities=[]; refs: db4f1df4344d457f8a95daa8bcd39c19
- **5.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:116; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 7.8s; refs: 45913b777eaa4da5af883460d084f5c1, 339043e2b9d74f1d8643e667bf03f199, 91862987734a4d5fa008f62b8627e839, +3 trace refs
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 748cbe986cdf4868a65e502357e499ac
- **5.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:116; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e05a7466546a48aabaac67280ed021c4
- **6.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:120; state="active"; refs: 2c23d2f8178f474986d575476b9fae2a
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 10d79c7276e44e16983e4a186a273f1c
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: da340dead6bf40c6abb1612ef0bcd4de
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 583d222163fd4191bc9b7760d08eeacc
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 3e2208f1c7a1421dbbddc0d86d3bcf87
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 71fdd4117e6e475e94624f056c3b73f7
- **6.75s | G1/G3** Objective refined: {'primary': {'text': 'Descend through the turn-based dungeon by gathering nutrients and reaching the stairs before the battery runs out; score is floor number multiplied by nutrien; obs=gga-1:blarglike:8; reason="The documented run objective remains unchanged; the current screenshot shows the title screen, so the immediate objecti; refs: 2bf1ee58531747af983a587a265aea23
- **6.75s | G1** Objective validated: Descend through the turn-based dungeon by gathering nutrients and reaching the stairs before the battery runs out; score is floor number multiplied by nutrients gathered.; obs=gga-1:blarglike:8; refs: e57975a69cf746fda4205d6ca444292c
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 99962d382eeb48dc8b23138f7c6e19ed
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 3af616c0e5a441cda33b6f48320aafec
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 02aa7103b6814a5dacb7655bfd35df21
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 00b7878f3f4a4e15be5700523fc8b7dc
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3713112b7b4a458aa676066481a111f3
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: e33d9ed4cdd544f088c2fca9a1b8f575
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0ec37a6601fe45d3a3ac9aee251951c4
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: af8c985e64c348d39c5dff1912fc44ea
- **7.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:156; repeated 2 times through 9.6s; refs: 2f54f947c1b2429eadeb701e4d76de47, c06c92058f064db884fe422f5b76ed4d
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 11289e4f08e64c0982dff6bb9d7e0967
- **7.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2613e81e8f904c84a14cef602ec91ec8
- **8.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=inappropriate; repeated 27 times through 13.2s; refs: 4c36424e80034a21b28678f3716155ed, b9684ae03a2d44519835f76c49094f01, 7406a7a25f684d51bbd3a7b2607244d2, +24 trace refs
- **8.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:160; expected_effect="produce the documented effect of ArrowUp"; refs: 0a6ff859bbb049b794683e071a1d15e3
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:160; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=inappropriate; repeated 27 times through 13.2s; refs: 1bfc8487e6754da1b5e960e8d06f9ee9, a403c522ed0b473da227f9271b80d2c7, 9eb6796699eb43738d06803ba2a6a246, +24 trace refs
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: d3f07dd1aa9b47bc86f65f6e12eb11e1
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6d93425982c84f498181784e7a0e8866
- **8.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: d354fdc0a936460ab9a4ee31e01c776a
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 44e1788a7bb74e12ace84a341d7e0e32
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 46f36ae41b914d028bf48323d6166421
- **8.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowDown"; repeated 13 times through 13.2s; refs: 2c9f22f839e243059be15823316fa5d0, b32f2973ad91441f9c98bbf7ae0c7cfb, 3ea8a18cf5594d65979772b6449f03f5, +10 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 8088e60d0a6347bb85a73b158a10ca86
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 09e54fbcaff14094bf199b3255b59fe0
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 8dfd63d9fe5548c7946d24c40148d1f2
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 01b552a1af7e4ee9aa408e1dcea6a999
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 571fc417f877423689dcf07a95b1927b
- **8.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: feb32144f61240db9c6603ab5f31bd52
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 0bc9c321cf1445c794d0fbacc216f472
- **9.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bba86b62b58b432e9a93883b29c5e33c
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 26afe69ea3604e3e9e0f0dea526357ed
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 04b7820e22444b26acb9f7abcfb259ce
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 6214e889c9b24e5a9e414fac7dde98f4
- **9.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e00eed33cd4a4dfb94dabe2e27acdc96
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 6a95b9912682493cbefc680994283a40
- **9.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:192; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4b8812996390435188f260670cd46f3b
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: aaf24feb5afe454faecffa9e03234e0e
- **9.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:196; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cc2ed155af4f433a9cce4a25e4402ee8
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 78f0b7277f7b42df9e6d67187aeabbcf
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 94c9968c99504c6db8cac90c827bec8c
- **10.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:204; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 504b5c1caf3040669e9f5649015de8f5
- **10.22s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:160; repeated 260 times through 79.35291359305847s; refs: e8d0db581e45486d997e5622cf13a7f1, f46381252e03467e80285782a59cd98b, a1f3b8bcd83c4fbebd95c56f999c7f33, +257 trace refs
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 2d0e4eed91d849a29806b2288c9b32b3
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: d12134d57eb340dc827e62df4307eb7b
- **10.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 230c5c6a6498486a8c16fa15628e275f
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: aa47b41602364e6e8238a4875884fca1
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 505ca14b81f54984ab7925186a97a07c
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: d3f307fd3ebd4f18bc438a17e3662083
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 165fd208acef4e2e92655ac0e7c5f5f9
- **11.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:228; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cce560120bf648348c5725226a206151
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: f3d0cc1b85e74a7aa20d91fc87fd59ed
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 809178775bdf40aea1cf92ba1b39359c
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 829f9c03e88f4ec9b2fbca3ed985a66f
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: 1550db39ec0041578c1c4b57c095d4af
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 661c8b2f44e242aca487e62ce669dee5
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 741e30e6dda04d72af131158296e3f6a
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 7ec33638f6dd4be9a9ee5e7f20f9ad49
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 67a3c73fc99648c9ace105583b0461a6
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 8b537cbbd3444189b4c80b7ce93c7db2
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: a699038be56d42b781d02a92df1ee8e3
- **13.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:264; refs: d949d88ff7f74b8f8b4717f932299bd6
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 452bcb44acd94403956c85f1481bc91a
- **13.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:268; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=inappropriate; repeated 17 times through 16.6s; refs: c1cef82bf2ba4f588bdfb5f1ca974e5c, 07fdbc7461a247c5880bb5008a5af6be, 1a5e8a9c4ee348c08e42a67ad6c2372f, +14 trace refs
- **13.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:268; expected_effect="produce the documented effect of ArrowDown"; refs: 114d773502d046a5870f2670e94c52af
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:268; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=inappropriate; refs: 7b72f77590834b1abee644e3cee65cbd
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 1579cc5ce5eb4105bc707361fd8a7000
- **13.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 2e654d5eca774dee860b55b63f449ef6
- **13.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:272; state="success"; refs: cb35b4e739c14c128c3b3d6e580b13d4
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: c2944431eb0a494499e731a05accc466
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: e04d2002811d4a6ebd1265629eaa4d3d
- **13.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: c06f532622a5481f97b7f244cd7ec521
- **13.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:276; expected_effect="produce the documented effect of ArrowRight"; refs: 9ccc025e727a41f59462c12f4ac099a6
- **13.80s | G2** Lifecycle success; obs=gga-1:blarglike:276; state="success"; refs: 3a835fb134cd48a1b0f0465e5dda111a
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 14.6s; refs: 7fdd9e1bc0454fd7a1f1743adac0ec46, 49f71444c29f436ca3bc47c37d74fe7d, fdd36f279f5142b5901ec2c8a2750290, +2 trace refs
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: b12bc271376b4965b6d6f27c42f8b762
- **14.00s | G2** Lifecycle success; obs=gga-1:blarglike:280; state="success"; refs: bf7315945ad04e8782473d801a2ab65f
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 9f0e1a0542044ae98ccdc32c6a11840f
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: 5e49b24855964d59921c89cd36303563
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: b97abbd6cb0a4df6969bab462e61148c
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 334ff268f2854f109af8554acfe6d895
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; repeated 2 times through 14.6s; refs: d2667f93da7549ce8c5b66b175c96874, 617b64d854964a2a96b025e64cd43e0c
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: 5624da86f07043c5aff9b5438000b50e
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 26dec9432f8d4ebfa6ede538c1b8c29e
- **14.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:292; expected_effect="produce the documented effect of ArrowRight"; refs: 039e28ff2ecd45088935c25853de36ad
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 398f3274fe48416a88ea09134088ba39
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 56f5046d95b34f169d20c9b8027960da
- **14.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:296; state="uncertain"; refs: f390d75568194372a151f121029ee556
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 19.8s; refs: e35bc986f3864d62aacbd6377569d345, 01d4770f37b940b39fb39e6d988dac14, 915197be0c444a1db93d5893ef007703, +23 trace refs
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 333cb7a74a9a4f0e9b3767af355175bc
- **14.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 43042bac0a664d66b8c92bbf06175e71
- **15.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 7892bca489ce493d8d5245f183870eea
- **15.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:300; state="uncertain"; refs: 1178431f20f547ad861ec9c9927b2411
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 4c07df0c4879495abe90b2002ac5f421
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 96f0fd4f9989454f99c0012fa2b54df2
- **15.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:304; expected_effect="produce the documented effect of ArrowRight"; repeated 12 times through 19.6s; refs: 60ef661291e74f6a8c475a37e5fc82c4, 13042b78d5ac42caafb7f3e65413f77b, 7d153a35263040bc9ffb00978947cfcd, +9 trace refs
- **15.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: 01284c18d20a4335bcd6cd272fa1ba75
- **15.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:304; refs: ed4bef14eaf84f908332b54c6f239b2b
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f12210373e3146528b63d9f1a6b84e91
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: f7ec28afc7994fdcb94e6c87e5b67e24
- **15.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:308; refs: 78ae383d7a1147549f26738b45606a3a
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 98fbe053779b4b0ba5e931f61ebb61b0
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 8bee71938ced4d53a112d3a83eda9619
- **15.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:312; refs: 996cc644d17549459044597a1899009c
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: c5dc627b53464591a0520a9a241c9373
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 70db162e36bb44908ccd221056e8f2f9
- **15.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:316; refs: 0a87214479324a079177bc757bf4113d
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c84398b7f37c4f5e88837d0249166900
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: fa050761297d4fddbf8eda4e7c860154
- **16.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:320; refs: e2af9981dad0457db8bc7f2d42596b0b
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4297, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:4297"; player_identity_confidence=0.62; entities=[]; refs: 6cbcbfbffddf49f68d6d4d98b8021090
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; repeated 9 times through 17.8s; refs: 2017e3ea1b3d47ae8f01992f0aaae2e6, b4dad94dbec64cb7b8eea8c0e20e0fde, 2d2dd10907a14016bd9118e2fb8cbc0b, +6 trace refs
- **16.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:324; refs: 9810faca311f42a09a2d4299a09cc1c6
- **16.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4356, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_track_id="cpu-provisional:gga-1:blarglike:4356"; player_identity_confidence=0.51; entities=[]; refs: 18ae2d37f80d40959b25299f58a6a912
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: ac8dc504479b4111a9728ff491af0d3a
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4405, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:4405"; player_identity_confidence=0.62; entities=[]; refs: e156354ffddb4204ac672093087d9f64
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 7e020ae18c644dad9a3de88c64ce3ee1
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4405, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:4405"; player_identity_confidence=0.62; entities=[]; refs: 28f01e1d495a4d74919630feb4072a61
- **16.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:336; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 17.0s; refs: 9f6f5932174346209c48e38cf73098c4, 73834da631314357858506788efd46ee
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 050d8b7f11154d32a9fb000458f375ed
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4405, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4405"; player_identity_confidence=0.62; entities=[]; refs: 7231c45912934b5cadbec5d8c1ef3c58
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 3e5e27c4b5e64fbc8a6eb4444c51583b
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4405, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4405"; player_identity_confidence=0.62; entities=[]; refs: 3ebbe62618934db0ac2fe1fae9ad2581
- **17.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:344; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 18.2s; refs: 9189cdecce9249709b9cadcec7244002, 31f43cb420454d1b90fb6c3063c7d734, 8541718294e541cbab57ca7c3b8ee2ba, +3 trace refs
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 451c6d734c834f9eb75d0f7a0ca691f8
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: a11f1934abbf45b395c02966fecd31fc
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4405, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:4405"; player_identity_confidence=0.62; entities=[]; refs: d674e6f2e674412b91449b2ac9700a67
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: e8fed15c2be1439e95d810c03b279d54
- **17.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4405, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_track_id="cpu-provisional:gga-1:blarglike:4405"; player_identity_confidence=0.62; entities=[]; refs: 698cefd13d4a4a19ae724ef8eb2d8c9c
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 6d9304cc966546c0822e8ee9ae9cc430
- **17.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4405, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_track_id="cpu-provisional:gga-1:blarglike:4405"; player_identity_confidence=0.62; entities=[]; refs: b8f81542786343bb87a4368d0f816af0
- **18.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:360; state="active"; refs: 832b6c0bfc7a42fbb8c6da5fd41fc4d9
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: ac25273f62ce48d195959504a90c36b9
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 88a1e98d3f144e3b9c54c65fb0380503
- **18.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4405, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:364; player_track_id="cpu-provisional:gga-1:blarglike:4405"; player_identity_confidence=0.62; entities=[]; refs: 922a147939d4481188add6b7db2bb6f8
- **18.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:368; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 18.6s; refs: 4a5a7cfe12774ef3aeb966e5382348a9, 36d375df1c194a83abe4bc0791ea63ba
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 99c6eac465c74b5ca07cba35162326dc
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: bf82e027ff4643d1b576ab74c05a362d
- **18.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4405, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:372; player_track_id="cpu-provisional:gga-1:blarglike:4405"; player_identity_confidence=0.62; entities=[]; refs: 4b7a23d1298448528064175f8d36aff0
- **18.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:376; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 19.8s; refs: e0a2b05f02674fbd96895db08c0e8cc7, 89845a5980274dbf81344b0be07483a6, cbed68a980144ec39fec84e9130261c7, +3 trace refs
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 82d15cea7a3749ce86d9c807be5064d3
- **18.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 20ea40dd1d8a48ec95f0224ec0742e2a
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 4577f9fd308b4b10846d679451707c49
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 7167f0e9e95a4dbb84484f76917196ed
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: d87e2dc269d4495faec8380893fb4abb
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: b7753d88a11042838ec879d4aea823a5
- **19.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:396; repeated 2 times through 21.6s; refs: aa16b226a5ee45cd8800c7aa023e5c14, cdbe1668e63b4b4696aa576874466b2a
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 8afc8137aadf41bcad6b19b791b8c5cb
- **20.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:400; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 52 times through 30.2s; refs: bc388b1ee31b4d8f8cc3fc28ce3f6750, d71cf4f7d3ad4bb687cbe30fb5ab7dbd, aec7df62364341fba234fa3fd7fb053b, +49 trace refs
- **20.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:400; expected_effect="produce the documented effect of ArrowRight"; refs: eb337bbd10e74505a59163af66d902aa
- **20.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:400; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 25.4s; refs: 8295438b94734489b9915dfee63db8be, 570ccc111de9445f82485a9b819eed4e, 4a8113502d0d43809eac4208ade741c7, +25 trace refs
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: b327bbf0bcf0486992c1ed2c88710f33
- **20.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 9bf8958c30b94a7287be9a7d86c75384
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: bc7a14df2ad84a80a0f4f8b100b47877
- **20.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:408; expected_effect="produce the documented effect of ArrowLeft"; repeated 7 times through 22.8s; refs: eace5401574c42439729afdf031ae041, ccff94ffd979430ea4224b06e6936d61, b40bf559cc3744a7b95146d30450aa16, +4 trace refs
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: eeadc2e2fe7f4a3abc88934aaaca33e7
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c770f4c56f9042318ab3f9b43d33d0a4
- **20.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:412; refs: 9e2a613e52674e70b85b229803648b7f
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: b4e15268bb5a4006bff79d60523650b3
- **20.80s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:416; refs: 9ead26e348f945019a8377f17332b0c6
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: a28491913da5464486b3e64f06edb403
- **21.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:420; refs: 4df7dcba0b7f4ba68da7d36c1a3ed4b8
- **21.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:424; refs: add536413380430d8f3a0d97ea24d60e
- **21.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:428; refs: bd80fb15d31f4b7fb5f52067763a53ea
- **21.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:432; refs: 7aa5ad5f797d42c4a93952e39e56417a
- **21.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:432; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 96eba804479e4526a32f94daea0eedb3
- **21.64s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:336; repeated 4 times through 24.069040800095536s; refs: a7e69728c9d44428acac9bc66f0f93a0, 999ba8c4fe814bbc98bc553a027b7fd3, f9a7c4bc8fa54c768dd1ec14f93fe4ad, +1 trace refs
- **21.80s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:436; refs: 347d0c8584fc4d268141f5b45b691d3c
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 50feb89f536649849e129952c440a23b
- **22.00s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:440; refs: 36277fb01ed64800b56376e3b947bd61
- **22.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:444; refs: 0be0cd8d089c48b88000ecad191b3882
- **22.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:444; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: a485d21520284bbd8b946c713019b26f
- **22.40s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:448; refs: 44cc93db55b845c0a53b64e19f415896
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 59c1377ba9744948b1dd08df251a4be9
- **22.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:452; refs: d728e5c8fd4d4fcf8230ab2321dc51e3
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: edeaa076965a4c2bb39ac3b485384ec6
- **22.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:456; refs: b78ba564fe4c430cb41554be420ef745
- **23.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:460; refs: 77476bbac4d6477980f53ae8920b267f
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowLeft"; refs: b0f530ae74a041c2a417c234f07cc6f8
- **23.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:464; refs: a4d8c1f9e19443a49ea4c4bbf70340cf
- **23.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:468; refs: 57897201a19049199ebe5fb916701827
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowLeft"; repeated 5 times through 25.2s; refs: f253d5a5ec334e9b8ffc56c6e68db320, 48fd593fc5284447a12da0bd856edc5c, 1c93bd4eda4141c0a263ca838f4674f3, +2 trace refs
- **23.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:472; refs: f565033485e54d76887fa6e66d757d0d
- **23.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:476; refs: 5ce00820b21c4e60907a8edcb66092e2
- **24.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:480; refs: b5402ad51db94b75ada80de1635e6736
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: ee52fc7fa8a140c08f5878f61ff14de7
- **24.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:484; refs: e9e1dfcbb7f843eda61a8f57f1a75ddf
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: cc42311747f945f092b582ad693bdcb6
- **24.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:488; refs: 881aeae3347c48aca786706ad2075e69
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: b375bc39244c4fe3b1e0971d4162d4aa
- **24.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:492; refs: 2190b1a9b7d04bc8b0390ba08fbb328d
- **24.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:496; refs: 59cd6feac1224615b6491ea062a259be
- **25.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:500; refs: bb58ccc0da8a4e4b93b9497125fe8516
- **25.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:504; repeated 3 times through 32.0s; refs: 597e6daf59054d48ae43b810046f18d2, a119afd3884a4c89b4638c13eb37c1c4, 27357423d109470abaca8af53eef8be5
- **25.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:504; refs: 52179abd079643b68a77211bdc121785
- **25.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:508; expected_effect="produce the documented effect of ArrowLeft"; repeated 26 times through 30.4s; refs: 1fbd64ca98754cbfb060600c3c2b12f6, 1b3e6851f80f4afa93d230013042d0f0, b2b816f7586943c7943cb60bc73316d3, +23 trace refs
- **25.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:508; refs: c75227e2b6be44cbb92c3ee5ae31d5f6
- **25.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:512; state="success"; refs: 89ca21f9c6c8409aa07d973670bfaf00
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:512; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 7f517d4f33404323aea7e5b3e69bdbed
- **25.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:512; refs: 3ab0018fa2ad49c7830ad3beffc361ca
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 7a9d3113275f4ba9889fdda381ab4e86
- **25.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 3330f219b61c4985b06a7c48e62935c1
- **25.80s | G2** Lifecycle success; obs=gga-1:blarglike:516; state="success"; refs: 030718909fce4c00abfb4d9d08453166
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:516; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 26.6s; refs: 57a64d9c2d1f492aa05eb395564d9cf9, cd32f7d60f2a41d2bdf5b1fc805c6ade, 8d5e3a67bbd4421fb3878a9929641015, +2 trace refs
- **25.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:516; refs: b54548dc54874e73867421eec00b75f7
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9f305c6a25e342f5a013c40875db91bb
- **26.00s | G2** Lifecycle success; obs=gga-1:blarglike:520; state="success"; refs: b079d508ee2c4119ade7ab38a17a51fc
- **26.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:520; refs: cff9a6846d7942f3931c2fad5de19a5f
- **26.20s | G2** Lifecycle success; obs=gga-1:blarglike:524; state="success"; refs: 28210b2bc8574a3bbf6889df19fec985
- **26.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:524; refs: 03a02275381648fb9646edbb7c282079
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ab759cacf79c4588bb9bf440a3e4a18d
- **26.40s | G2** Lifecycle success; obs=gga-1:blarglike:528; state="success"; refs: 58c5c9129ffc4f2eb9be2418b2c2c0c8
- **26.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:528; refs: 47d2efa3144a4d72a969dea4978162b8
- **26.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 80b9e07fa6e6401a924088d871191ce9
- **26.50s | G2** Entity state changed: resource appeared; state="appeared"; refs: e493b1a4c8ad414ba87372906234a451
- **26.50s | G2** Entity state changed: resource appeared; state="appeared"; refs: 80871a29b3264b8bb660a5039e0fe000
- **26.50s | G2** Entity state changed: resource appeared; state="appeared"; refs: 233f49fc87534bbb9a716175e28e8836
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; refs: e3834511479c4a0bbb7b546c974ecee2
- **26.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:532; refs: 288f6967cf424697b40b05ec9974d6d2
- **26.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0151f83d59ec48cb82d7889c8f1021f8
- **26.78s | G2** Entity state changed: resource moved; state="moved"; refs: 854f4f9ffdc440a0b6f4c906c6573b23
- **26.78s | G2** Entity state changed: resource moved; state="moved"; refs: 67715a1ed8b74a56a46bf93d54a0d5d9
- **26.78s | G2** Entity state changed: resource moved; state="moved"; refs: a8ce702aa8c74a58b3ec855f8e530326
- **26.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:536; state="uncertain"; refs: 4a29e33f5ba24a9e9f43c11dae85404e
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:536; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 30.2s; refs: 14e7dca1ccdd465aa6616e9a5bd4acee, 24d7dbe18b2a4a959bdbe3b88f13c89b, 9025da042a214a62a76c3b87f7337048, +15 trace refs
- **26.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:536; refs: 9df93fd9a3644306af1b2f28cf8d8cbb
- **26.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:536; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0d2aadd8a7f94881bdca79a93caec55d
- **27.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: eeb90d82e5964547a6076b970eacc866
- **27.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:540; state="uncertain"; refs: ee9ca0dbea0646798936854bb037160b
- **27.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:540; refs: 350afd23e0c745c7a97c3df71c174a01
- **27.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+63 provisional); obs=gga-1:blarglike:540; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ce172da0d56f44dd9446de6dcb655bbf
- **27.03s | G2** Entity state changed: resource moved; state="moved"; refs: 6308be1848c94ae287582a4c01186119
- **27.03s | G2** Entity state changed: resource moved; state="moved"; refs: 969430c25f8e4640bdcda687f3924ec8
- **27.03s | G2** Entity state changed: resource moved; state="moved"; refs: dff1d29b1ce249239fb19d11502006bf
- **27.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:544; state="uncertain"; refs: ccfaf63b556e4955b15e8ec78acc838d
- **27.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:544; refs: 838b61a9bbf94cf1920e64e142d295ce
- **27.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=63 (+3 provisional); obs=gga-1:blarglike:544; player_identity_confidence=0.0; entities=[]; entity_count=63; refs: 71de06b98eee4c51a65ae89dba1f8d37
- **27.33s | G2** Entity state changed: resource moved; state="moved"; refs: 58e916b9d6fa4e68b8f895a343f69413
- **27.33s | G2** Entity state changed: resource moved; state="moved"; refs: b73177be26c64819afc9272d527b2b31
- **27.33s | G2** Entity state changed: resource moved; state="moved"; refs: 3b80e8115ce14a65b17983b1644e51ef
- **27.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: 665ab90db95545f5ab812e3586869bf4
- **27.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:548; refs: 240d230b876546d8b1b78809bde65245
- **27.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:548; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 00fb076a82c8431eaf492c396c71e089
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; refs: 10b2aa93c69146c6911e192b05eef822
- **27.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:552; refs: d4ae5803d5af4f9a85b26e49d062164d
- **27.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:552; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 0ffd0f8c2b3146b092d77b6d676860dc
- **27.62s | G2** Entity state changed: resource moved; state="moved"; refs: 00be5f26d7bd4764b735dbe77ca0c231
- **27.62s | G2** Entity state changed: resource moved; state="moved"; refs: 5c8f03e4ec4b44279a53e8c1c06e4faa
- **27.62s | G2** Entity state changed: resource moved; state="moved"; refs: 505388ded7fc4b34a2a7b5a5abd3a972
- **27.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: a27137221fc44404af3ba9bc7f1f1f9a
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: 2a612e7fc7e7460e940b78c47d1a633c
- **27.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:556; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4c17eca9aa0c4eb88b2e1d6513ed129a
- **27.90s | G2** Entity state changed: resource moved; state="moved"; refs: 7e715cb92a5a41fcb24153f4a19bb003
- **27.90s | G2** Entity state changed: resource moved; state="moved"; refs: db67e9d6b92c4afe87e4e10591a93ab9
- **27.90s | G2** Entity state changed: resource moved; state="moved"; refs: 7eb31927595b4108b87f4f03238cf258
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; repeated 2 times through 28.2s; refs: 1056e35939f1458e8e86a6efe1d0f881, e5ced6c23d2443eeb8c85ed1f07b5e36
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: be0bbfa3886644b994d179b8ca346cd2
- **28.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:560; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9ccdf2a1a2e548b4b4caf36133e8ecff
- **28.18s | G2** Entity state changed: resource moved; state="moved"; refs: cf72c49ecdcd463fb1d04b9ee7b80848
- **28.18s | G2** Entity state changed: resource moved; state="moved"; refs: 08ac4a3115e4498eb955328b10a1da39
- **28.18s | G2** Entity state changed: resource moved; state="moved"; refs: 67cabab6cfd44b74a9faeb2426f1ef28
- **28.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:564; refs: 28ea5fa9de63401a938f8725e816f07c
- **28.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6463babf39db44e580a64fe646ad9463
- **28.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:568; state="uncertain"; refs: 5893af57b0e34714a3ca7c3aed1b3494
- **28.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:568; refs: bc8a1244eab0428993050b5fb7cb75a7
- **28.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 13e0dd3e2faa41919672c67b3b59a91f
- **28.45s | G2** Entity state changed: resource moved; state="moved"; refs: 3ee80aa1ac974d0eb4f7caa5fa1f83bf
- **28.45s | G2** Entity state changed: resource moved; state="moved"; refs: 1f78baeed7924e25b7aa8f71b3d59d9e
- **28.45s | G2** Entity state changed: resource moved; state="moved"; refs: 2f40d229e2fb4d899b4b86388c87a90e
- **28.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:572; state="uncertain"; refs: 9384668319a148b08760096a3855a2d9
- **28.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:572; refs: eadc129c8b164fb78173a5fe268c7f8f
- **28.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 61459abe29a44ecb8acfd68315d3f588
- **28.74s | G2** Entity state changed: resource moved; state="moved"; refs: 39a608afdfa54777b8e327716c33937f
- **28.74s | G2** Entity state changed: resource moved; state="moved"; refs: aae760cfe5ee4672bb15650b946b3591
- **28.74s | G2** Entity state changed: resource moved; state="moved"; refs: ae2a4e04a08444f3a51e2090aadb64c4
- **28.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:576; state="uncertain"; refs: 5069196b13d2413e920dfdd21a318c7c
- **28.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:576; refs: 4740ddf91bc248c186559343612d4420
- **28.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3cbb6c7b80984de29b1e814f2faa4546
- **29.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:580; state="uncertain"; repeated 6 times through 30.0s; refs: 926cc764cf4b4fe4a9ef3112f100c993, 46f3b09ba5c8441eb7d47e52d1042333, d2459c4743b64da8b005a24ca4a98f9e, +3 trace refs
- **29.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:580; refs: d2c2e5bb59094025967d120ac39d38ce
- **29.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c6f9c9003a8a4f79a717826a63b46c27
- **29.02s | G2** Entity state changed: resource moved; state="moved"; refs: 5cf020f2524949e18b9230ccf723bee0
- **29.02s | G2** Entity state changed: resource moved; state="moved"; refs: a5d5ba071edb46ff8e951d458f2879df
- **29.02s | G2** Entity state changed: resource missing; state="missing"; refs: 1f76ddb463444feb9124105701dec4ec
- **29.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:584; refs: 5c7c8878f0f441178ca2bac102d40e78
- **29.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:584; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7389638025004c05aeab2868f3d6715e
- **29.30s | G2** Entity state changed: resource moved; state="moved"; refs: 4e4742f1757746208a3dd4c5563c8dbd
- **29.30s | G2** Entity state changed: resource moved; state="moved"; refs: dae5984fc0074fc39a221f1775c09358
- **29.30s | G2** Entity state changed: resource appeared; state="appeared"; refs: 416b3c5e51b44e619c234a426d418728
- **29.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:588; refs: d45d966ce69e4dc48760600ef07f2f30
- **29.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:588; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7db017d77f894a129393c5df83e15510
- **29.57s | G2** Entity state changed: resource moved; state="moved"; refs: dd6344edfd414a4d9908ff606a62935e
- **29.57s | G2** Entity state changed: resource moved; state="moved"; refs: d08a49cf873f4a5e8d6d5ddc16d6ecf5
- **29.57s | G2** Entity state changed: resource moved; state="moved"; refs: b5965a4f6f1d4753b84f1e83f3cfe1a2
- **29.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:592; refs: 3ada37c47a1a432fb3d46bf777d08fcc
- **29.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3f00ec3a4de54246bc6ee2b1f189d367
- **29.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:596; refs: bd1a865531644c028d07423aeafcc7e3
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5d663afb3f144ef5a5ff9ba063ee6ae8
- **29.85s | G2** Entity state changed: resource moved; state="moved"; refs: 868dafb6150042f9a2e470f32af2e9da
- **29.85s | G2** Entity state changed: resource moved; state="moved"; refs: 33004b011a8445139769cb5eb4fa516b
- **29.85s | G2** Entity state changed: resource moved; state="moved"; refs: 1121d982d0c2455094facec59a065860
- **30.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:600; refs: f026b6f92a70457285aba2bed351c5ef
- **30.13s | G6** Learning update: action_sequence; obs=gga-1:blarglike:460; outcome="repeated_stagnation"; repeated 5 times through 70.56598859699443s; refs: 7ae491c2fb254512926625444b73eb79, 09a28316ef7f41cc9e222007698fa95d, 41f523fe6ce64b97abb1d53f8ab616d5, +2 trace refs
- **30.13s | G2** Entity state changed: resource moved; state="moved"; refs: c6c5a846224847538c708b15d81a7d0b
- **30.13s | G2** Entity state changed: resource moved; state="moved"; refs: 7f2af354fe5f4b2facf6348ae12db068
- **30.13s | G2** Entity state changed: resource moved; state="moved"; refs: b78974fe5a7149b89a7ff575f03a263c
- **30.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:604; state="active"; refs: 738d27bbb68040fba9e634ae0714d110
- **30.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:604; refs: cb72da36608a480bb868e5433caf1093
- **30.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:608; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 9 times through 32.0s; refs: d64af9fef178448e843c302c45179b22, 2f338d81d1c54484bd9d341900140060, c4c7accbb3d041a0b7a3b4e2a6197480, +6 trace refs
- **30.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:608; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 32.0s; refs: 021e8816efce474d89c980b5a06e8c88, 1fa08666529441148d42f4f956df8775, 0567700efcd44154a8c7e3983a07b2b9, +6 trace refs
- **30.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:608; refs: 7767cd27c49c409893c6ad54d78926e9
- **30.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:608; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 25719afcb2af4d15aca940fb471202b3
- **30.40s | G2** Entity state changed: resource moved; state="moved"; refs: b107ab3d4fb546fb895e6f8a2ce332f8
- **30.40s | G2** Entity state changed: resource moved; state="moved"; refs: cbafe39e3a094961aa9f7befc2a9343a
- **30.40s | G2** Entity state changed: resource moved; state="moved"; refs: 243c4f6fa9754cdab0128629954634d5
- **30.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: b4d8e64e245741a8874505f0c2371091
- **30.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:612; expected_effect="produce the documented effect of ArrowDown"; repeated 9 times through 32.2s; refs: b512ff8146a04106a8e9952d91fbf5b8, 14b07dd2fcf947df883bfeccf2eedd55, 54c4ae9b225f46528330c2d68ca35e8f, +6 trace refs
- **30.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:612; refs: 17fc7df53a044b09b90101f7b246b256
- **30.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:612; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 04f77db728fe4d3db501c1777afcb149
- **30.68s | G2** Entity state changed: resource moved; state="moved"; refs: 100c288eb22c4d39a09528ce14adda1a
- **30.68s | G2** Entity state changed: resource moved; state="moved"; refs: 44b5e74bca4c42549f9d2a64ad23b190
- **30.68s | G2** Entity state changed: resource moved; state="moved"; refs: e64ba46d80ae4db7816050f622bea19a
- **30.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:616; refs: 77475c33166f4a799712ddb6174743a2
- **30.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:616; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 0147c8e930bf447ebedd0a74f21fc0b0
- **30.95s | G2** Entity state changed: resource moved; state="moved"; refs: 65589636820f4a2cbe58b9f2bc2fdb52
- **30.95s | G2** Entity state changed: resource moved; state="moved"; refs: 46b0a7edd83f4599ae1a85ee82449ed6
- **30.95s | G2** Entity state changed: resource moved; state="moved"; refs: 4e91fb7b50204467944fbc222d050815
- **31.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:620; refs: 93414890efae4eb9a4bb779fd32ff4d5
- **31.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:620; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: c7ca0864313d4ef1b5dd47e7bb15aeef
- **31.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:624; refs: 254992c2bfde4147bd175d5f1cf7e10f
- **31.22s | G2** Entity state changed: resource moved; state="moved"; refs: a455dd6b6de54349ac9461c71aa77ed1
- **31.22s | G2** Entity state changed: resource moved; state="moved"; refs: 0478dbef1bbe4c12a73579549e487946
- **31.22s | G2** Entity state changed: resource moved; state="moved"; refs: b016f5b33245496d9833f95e4ffa6eee
- **31.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:628; refs: e5918da725044611a976badb637723a8
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 77ca8cfd2c2346298ed431687bebec91
- **31.50s | G2** Entity state changed: resource moved; state="moved"; refs: 7d35429e8ca647c18eca955eb2f40625
- **31.50s | G2** Entity state changed: resource moved; state="moved"; refs: d2a5e9a74400434fb327d88263c191c6
- **31.50s | G2** Entity state changed: resource moved; state="moved"; refs: fe90fcf4ad8042bf9736c8e795a8e1d3
- **31.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:632; refs: ad8acd0888234652b07b92edc2813976
- **31.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:632; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 20927d3379024059a07010cae61c327a
- **31.78s | G2** Entity state changed: resource moved; state="moved"; refs: 18297a7b8aae4c8081fd2216147c0584
- **31.78s | G2** Entity state changed: resource moved; state="moved"; refs: 6d41262deda546af92ff40a1c66e7a56
- **31.78s | G2** Entity state changed: resource moved; state="moved"; refs: 9e70283af7d74c8eaabef9b3604676a2
- **31.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:636; refs: 35d9077860274d8b8733bf0764dbeb29
- **32.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:640; refs: 4ec45381a5ed4c2e9506ed6ab8635064
- **32.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:640; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 4c8694890c7742b7b7d416c52a7ea48b
- **32.08s | G2** Entity state changed: resource moved; state="moved"; refs: 3e8200b238134b5089f58247684f6a08
- **32.08s | G2** Entity state changed: resource moved; state="moved"; refs: 2e2e41b5b70a43868c9b18118913b7f9
- **32.08s | G2** Entity state changed: resource moved; state="moved"; refs: 20c7e087c74a40c188b13f6b482fa170
- **32.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:644; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 27 times through 37.4s; refs: c0be41b1a0654eb08dacf424635587b1, d9fb48e87b004f2f83454ddc40599a55, 0a8c92581d714735b87c0f6ec08f9c05, +24 trace refs
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:644; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 37.4s; refs: c8e465c8c1064f96ba60810eaeb557ad, c19a6b3d471941faa67d00c93fae3ce5, 92ab50e2a4024acbb8992ba461375043, +24 trace refs
- **32.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:644; refs: 3de3640cc2f14312a59230b7684f6856
- **32.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:644; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: b0f793a7abe74bf5ae03e6646a25cb10
- **32.35s | G2** Entity state changed: resource moved; state="moved"; refs: c8c4425d807b437cb25a533ef410f854
- **32.35s | G2** Entity state changed: resource moved; state="moved"; refs: c079bcb7d5e6474cba81e782b226a554
- **32.35s | G2** Entity state changed: resource moved; state="moved"; refs: b757abb4076b47f4b8a57f196335ffba
- **32.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 49851383f28a4383a29444e73e14076a
- **32.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:648; refs: fd3c41bc38ce4aba9ecdb0970dd92c95
- **32.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:648; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 17f37a2ff25742d08c1e5ad5bb9a326f
- **32.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:652; expected_effect="produce the documented effect of ArrowUp"; repeated 13 times through 37.4s; refs: 9fc0092ef2194e8387bab0e40aeb8494, 08746d74b005476486ef34b6cc45ac63, ee7b73d0238e40929049ff390623ef0c, +10 trace refs
- **32.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:652; refs: c108146926ee498b857effe3e9417611
- **32.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:652; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 7873ba6c070d4d9fbdb5152b42160b82
- **32.63s | G2** Entity state changed: resource moved; state="moved"; refs: f3501914a6a942c6a086dc6bbfc00b36
- **32.63s | G2** Entity state changed: resource moved; state="moved"; refs: 4287ee5e7fbc43d380916286e5eca732
- **32.63s | G2** Entity state changed: resource moved; state="moved"; refs: 683c3eda1f554af8ba80d314db9bcf15
- **32.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:656; refs: 7d0ce32bc6ce413796ec19b3de0b7f9a
- **32.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:656; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 12410715d5654779b0b7f0fb19757dd1
- **32.89s | G2** Entity state changed: resource moved; state="moved"; refs: 1cb296ba724246298fe444187f8a59eb
- **32.89s | G2** Entity state changed: resource moved; state="moved"; refs: 7b71115894b7493a98ffa81f7fb55435
- **32.89s | G2** Entity state changed: resource moved; state="moved"; refs: 7e1118b1f6ed400a8324b19fa13c41be
- **33.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:660; refs: 694b5da324fc4017a66b451982bde7e5
- **33.17s | G2** Entity state changed: resource moved; state="moved"; refs: 07381a5a34f84ca59cc293153211e1ec
- **33.17s | G2** Entity state changed: resource moved; state="moved"; refs: ac248206a7da4353ab2e3ab980becb8c
- **33.17s | G2** Entity state changed: resource moved; state="moved"; refs: 97f760f89ff4430aabf17f3146e2c3d8
- **33.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:664; refs: 274ae010b2534ddea3d5230cd5e78b1f
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 319ea9c3054d4dc4b9ea7a4301ebcd86
- **33.40s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:668; refs: 1905d19859e9468baa0f11cacf64dc81
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 732bc51e7af8491fbb90a2fcab192386
- **33.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:672; refs: af0a709408524e72ad9808ec04d1bb5f
- **33.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:672; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 59cd625ae28c41bd86be67ad6b4921ad
- **33.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:676; refs: cc2376a0cceb4564bc84e1e4aed06b7c
- **33.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:676; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: a0183a384d8246c7b88ff9b178493943
- **34.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:680; refs: 39be63fdbb7741e2b80d9e4322a16c89
- **34.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:684; refs: c11f12b95e084a4e8cb6555d58d558ab
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 64cb45279a344b96a45934463bfbac31
- **34.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:688; refs: 7d1baecc1aa64ed980b556c3e581ed9e
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 2c09651a2bbe44018d2344d05191b433
- **34.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:692; refs: d9b8de5b0be64d6a80a1cffaf8db9fc0
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 4e1bf34f67f14d0f891d8970da7cee46
- **34.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:696; refs: 11a9897c310b4caca753471434df01c9
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 2f12b5dea70041a58d24d88ae645aec4
- **35.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:700; refs: 2e64646be6a04d9495179f991799b3e0
- **35.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:704; refs: a8ee38bcbb13493d80cd03c0a487e287
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 42c08d9754334e7a97f078b2379998a3
- **35.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:708; refs: ca528d44574c4b8eac5b7d69cc9a085f
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 280d29df99d043d2805a7254adc5edc0
- **35.60s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:712; refs: de8a6e55a5a4492492b4e90f7324e960
- **35.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:712; refs: 34a578d7295541e6a32cdf3ae04cf46e
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 945137da464240239ccfd60f76a1ac0f
- **35.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:716; refs: 2013fa04a73c41e6bfbe039b270eec58
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 7c0fab5f0473460289d9503575a13ff2
- **36.00s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:720; refs: 155ac7198beb4504af353890f12983c2
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: e2df0889e16340a6a024a5cba5cc52a5
- **36.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:724; refs: 038c92761cbc4da8984f6d8123d041e7
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: fae969e22bc84637836502a2e2864090
- **36.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:728; refs: 96f9f4b3c1c04d89bae0825b0bc18b5a
- **36.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:732; refs: 2e0dfffbfc964a31a4e49708eeaf263e
- **36.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:736; refs: 11b9ce7b806847f08e6ad4ec8fc4dea7
- **37.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:740; refs: cc1a15463c98406b82578dda578c3d39
- **37.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:744; refs: f95e9d15bd574d2d8751fb6d1f092d43
- **37.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:748; refs: 35cbb554c273400e9aac2206ed428e34
- **37.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:748; refs: 78f3cf522ce04b4497707ad3f30f7437
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 2bad622ad3524cb89d22d93d03f6bc33
- **37.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:752; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 34 times through 44.2s; refs: ea4079aa9f87400380fd080d1d8918c0, 5bf21492786f41f19176cb70180c04c5, 88ac89dbc3374d1191e64d4893006922, +31 trace refs
- **37.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:752; expected_effect="produce the documented effect of ArrowUp"; refs: 6c0a710520aa42d6b32931a2852fbc5b
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:752; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: dfeeb55fe0444ec59977c525dc3fdbcc
- **37.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:752; refs: a65f7deb04484d7eb302cf98c46ea243
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: d967f39f206e4a9c91503e63b2e66f16
- **37.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 6d480045cc154fab9595083cd15d3776
- **37.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:756; state="success"; refs: dae83476225e41b4affeac888584570e
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:756; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 381cef9e23504a089226340e861c9ebc
- **37.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:756; refs: 8fc51368e34140b693f09b7e0bb84459
- **37.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:756; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 9db2af578b7a4db5b9205faa7fa7abd3
- **38.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:760; expected_effect="produce the documented effect of ArrowDown"; refs: 23e570865e724883aba54e68c4b55dc6
- **38.00s | G2** Lifecycle success; obs=gga-1:blarglike:760; state="success"; refs: 3699c4dfd3c749f0ba3dbd09488df5a1
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:760; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 110 times through 59.8s; refs: 1e767ddac83d42ab9364aa7fb86ed47d, d72a88192d0243e7ada12946cb39048f, 3dc6a8073a2241f0bb631b49677cd164, +107 trace refs
- **38.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:760; refs: 5e7daaffc0ba45a59f3948443105c78c
- **38.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:760; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 782d5735e210407c9b9293786ef15886
- **38.20s | G2** Lifecycle success; obs=gga-1:blarglike:764; state="success"; refs: e325b1d495e446a49d53de90e69222e2
- **38.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:764; refs: 76cf8d2888fd4d10bb26885183ec0e1b
- **38.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:764; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f7c2b56ea73f464ead83ee79c5b00eca
- **38.40s | G2** Lifecycle success; obs=gga-1:blarglike:768; state="success"; refs: 84b4cae2c4a14db08abf3baef1ada52a
- **38.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:768; refs: 5392b0c52f2e4492bfc7c38ba2c8859b
- **38.60s | G2** Lifecycle success; obs=gga-1:blarglike:772; state="success"; refs: 758c396f31a646dc9d8ff059daa60c61
- **38.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:772; refs: 069d396f6cc142bbb3546456ca0a8df1
- **38.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:776; expected_effect="produce the documented effect of ArrowDown"; repeated 8 times through 44.4s; refs: 07f6e377bb8f406eafc97f105ed43583, 14d4170b83b243fcb0d8b0f65a679b7d, 01fe9f4cc84c4df5a63220e3c4223065, +5 trace refs
- **38.80s | G2** Lifecycle success; obs=gga-1:blarglike:776; state="success"; refs: d079f8008a9e4f259623cb465a7b936f
- **38.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:776; refs: 8d362f4d38b34b3e8309b04a3d3fbf5a
- **39.00s | G2** Lifecycle success; obs=gga-1:blarglike:780; state="success"; refs: e167dfd671bd4edfad6c9b4faf5c3a04
- **39.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:780; refs: a04d99f8853040f0b3deb009bc8c2012
- **39.20s | G2** Lifecycle success; obs=gga-1:blarglike:784; state="success"; refs: 9d187e7fed7442f3bf009a74f8ba9b78
- **39.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:784; refs: 6f68cb37224d467592b4033286f1a8ca
- **39.40s | G2** Lifecycle success; obs=gga-1:blarglike:788; state="success"; refs: 6fa309d219844770b2700ef361ef8f23
- **39.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:788; refs: 72bb67b2222e4a0b8e06cdcf33074a2c
- **39.60s | G2** Lifecycle success; obs=gga-1:blarglike:792; state="success"; refs: f9aa502340404f988484f8e9fdf49b37
- **39.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:792; refs: 78ca39b6330b45f0813efcf270b078bf
- **39.80s | G2** Lifecycle success; obs=gga-1:blarglike:796; state="success"; refs: eeba9191c3ca421895e6f97dfdf82c7d
- **39.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:796; refs: a1b486dccbf14553be14d5f8703410c5
- **39.88s | G2** Entity state changed: resource moved; state="moved"; refs: 057b00c5204e4a05aa6991578dcbd432
- **39.88s | G2** Entity state changed: resource moved; state="moved"; refs: 082b689088684946a5f7fd456ead883a
- **39.88s | G2** Entity state changed: resource appeared; state="appeared"; refs: d1c193998d34459c9c77d0ab980b6d0c
- **39.88s | G2** Entity state changed: resource missing; state="missing"; refs: 4b37098e31cf4178a875c06d7403e487
- **40.00s | G2** Lifecycle success; obs=gga-1:blarglike:800; state="success"; refs: da2e09f902844c53bd1f98468a66555b
- **40.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:800; refs: c1d33ca8eef14e65876addabefc84c6a
- **40.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:800; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7d50ae19690a4c17879e7adce1088d6b
- **40.17s | G2** Entity state changed: resource moved; state="moved"; refs: 39c416edfcde495ebfcb4a1684cafd0c
- **40.17s | G2** Entity state changed: resource moved; state="moved"; refs: 4b67167e282746039743d6f0080a2695
- **40.17s | G2** Entity state changed: resource moved; state="moved"; refs: cb8bb32641dd496aa8df519540da8ee2
- **40.20s | G2** Lifecycle success; obs=gga-1:blarglike:804; state="success"; refs: b2b725d93b43455c8b807b442a27845f
- **40.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:804; refs: f3ef63dcb2db49408d1e5215a73748a7
- **40.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:804; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 32a68e52eb884ff19a7256b3db00d6b3
- **40.40s | G2** Lifecycle success; obs=gga-1:blarglike:808; state="success"; refs: 6e855f1840674c479e98eaf2b983257a
- **40.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:808; refs: 2cdf705a0b2944ef9dff735281de4e44
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7b351dd02fd6457596b2a9b953e33b77
- **40.45s | G2** Entity state changed: resource moved; state="moved"; refs: 33c60ea21a5b482c8638a8ab9d511ec0
- **40.45s | G2** Entity state changed: resource moved; state="moved"; refs: eb1f2d25635147b99b0ca0ffec6c5d52
- **40.45s | G2** Entity state changed: resource moved; state="moved"; refs: 8b7878b6ded048eeac75381a76284cfc
- **40.60s | G2** Lifecycle success; obs=gga-1:blarglike:812; state="success"; refs: 7ef94e885db1440c8bddd9faf92d10d7
- **40.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:812; refs: 0697b30b283240eaae0734ca2f8b25d0
- **40.73s | G2** Entity state changed: resource moved; state="moved"; refs: 19aa42dd03aa4cc4a7b421b61cb05040
- **40.73s | G2** Entity state changed: resource moved; state="moved"; refs: 9bd580c4efb44f3898e0d752f336422f
- **40.73s | G2** Entity state changed: resource moved; state="moved"; refs: c423378e426b40fbb43a4f3e63e2ea5f
- **40.80s | G2** Lifecycle success; obs=gga-1:blarglike:816; state="success"; refs: f13fd43161e64fc0999f5a0e50116dfa
- **40.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:816; refs: c54d4fc379e349cd9f26edc4d5e19948
- **41.00s | G2** Entity state changed: resource moved; state="moved"; refs: da52140576734fd5b8bf1f0bfd298cb6
- **41.00s | G2** Entity state changed: resource moved; state="moved"; refs: a0fd879e3c5c4573a0e8659736be83e5
- **41.00s | G2** Entity state changed: resource moved; state="moved"; refs: 2581b43268cc4920a0bd77cb716e4ead
- **41.00s | G2** Lifecycle success; obs=gga-1:blarglike:820; state="success"; refs: da7c6d84f0a4435cb1d145f51e8d43c8
- **41.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:820; refs: e7398fa099b14d3a8cce621d8c28280d
- **41.20s | G2** Lifecycle success; obs=gga-1:blarglike:824; state="success"; refs: 08f1d3a720a2498fb2fa98c168b0b058
- **41.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:824; refs: 12503102501f49f7b4b954753a0e21fe
- **41.28s | G2** Entity state changed: resource moved; state="moved"; refs: af19f9fe3e044c5591c2dd12917f1967
- **41.28s | G2** Entity state changed: resource moved; state="moved"; refs: 6511242c83b54ab486e167ed12db3ec4
- **41.28s | G2** Entity state changed: resource moved; state="moved"; refs: 2f7762681a454435bc23b82993b2fe1c
- **41.40s | G2** Lifecycle success; obs=gga-1:blarglike:828; state="success"; refs: 08984cdc54cb443fb384b90fd07932fd
- **41.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:828; refs: ea3a3147ac1c457e9c3eb24a365c0e56
- **41.56s | G2** Entity state changed: resource moved; state="moved"; refs: 4118a1873db4476a81b4bea435e5b532
- **41.56s | G2** Entity state changed: resource moved; state="moved"; refs: 8b47288dee074d3382133d93306044e7
- **41.56s | G2** Entity state changed: resource moved; state="moved"; refs: b76d53c4ab1b420fa27ce119b88373b6
- **41.60s | G2** Lifecycle success; obs=gga-1:blarglike:832; state="success"; refs: 8ac10491311442f6a02bea958c2283fa
- **41.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:832; refs: 6402f0a1ee134977bf62f0c4071c7914
- **41.80s | G2** Lifecycle success; obs=gga-1:blarglike:836; state="success"; refs: b0f1f39a7e8141f8b41cd2044a9381ae
- **41.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:836; refs: 323271a5df1a453e88b7fa736f7c8f66
- **41.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: bc21b86c73ac4a3ea29e733f3e294439
- **41.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8ba3b8777026421e822f1bc7bcb4cbf4
- **41.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: cb0e5e44b2074fffb68291fb2d70baa4
- **41.85s | G2** Entity state changed: resource missing; state="missing"; refs: 72b0a9aa855c409abecc3908f8a2cfc6
- **41.85s | G2** Entity state changed: resource missing; state="missing"; refs: 512bb4d6adfd4b7e86d3813aa10232dd
- **41.85s | G2** Entity state changed: resource missing; state="missing"; refs: 5206df76e2ff467089f660c2a6554828
- **42.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:840; reason="lifecycle_state_not_applicable:success"; refs: 1104cf10d2e54957bb3a9e30297e6c41
- **42.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:840; reason="lifecycle_state_not_applicable:success"; refs: de8ab0bd1485477984878a49c9bf5722
- **42.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:840; reason="lifecycle_state_not_applicable:success"; refs: 578ec194d2724ce598bc7852ab766e79
- **42.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:840; reason="lifecycle_state_not_applicable:success"; refs: 7ce2de2efb0b44288bd179ba987bc9c6
- **42.00s | G2** Lifecycle success; obs=gga-1:blarglike:840; state="success"; refs: 564411f692ce4d2d882a6ac2172221fa
- **42.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:840; refs: a358effdb7e44f5db62c06fcca85b02c
- **42.13s | G2** Entity state changed: resource moved; state="moved"; refs: 8481c5f61b9d4b98b635169ec8fb22c5
- **42.13s | G2** Entity state changed: resource moved; state="moved"; refs: 9402c376539540c7b2b5bb6ef15edc92
- **42.13s | G2** Entity state changed: resource moved; state="moved"; refs: e2a36bad06e549eca637a297a8bd8cb1
- **42.20s | G2** Lifecycle success; obs=gga-1:blarglike:844; state="success"; refs: 9d9601500bbc48499a3c666b01470a88
- **42.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:844; refs: dcfd169c7ec243bd8100016fbd5c337c
- **42.40s | G2** Entity state changed: resource moved; state="moved"; refs: e27e61db609a49a6b654180a32ed2ddc
- **42.40s | G2** Entity state changed: resource moved; state="moved"; refs: db7e8c17419641868bf6d8e80e4c0689
- **42.40s | G2** Entity state changed: resource moved; state="moved"; refs: b587849f38934887847dba6d395b98c5
- **42.40s | G2** Lifecycle success; obs=gga-1:blarglike:848; state="success"; refs: fc3f333e083640a681ee297f3484b187
- **42.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:848; refs: 81d392c669434c00a13a1eec2c3fcbb5
- **42.60s | G2** Lifecycle success; obs=gga-1:blarglike:852; state="success"; refs: 80f22c42518c4bc5b8d8ca5ffc97e1df
- **42.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:852; refs: ec3c28b9567d496a86297be0e60e9f18
- **42.68s | G2** Entity state changed: resource moved; state="moved"; refs: 9538a7921d4943d28cba02c2255c048f
- **42.68s | G2** Entity state changed: resource moved; state="moved"; refs: 9cfd8265328e4731be8e836e9bc52b4a
- **42.68s | G2** Entity state changed: resource moved; state="moved"; refs: 747f2b9bdfdd4bdface6e502213f8ecf
- **42.80s | G2** Lifecycle success; obs=gga-1:blarglike:856; state="success"; refs: f6c1058e32bc4ab7a93ad142c4f81cd0
- **42.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:856; refs: 3a8ea598c5ea4805a429d17e5c66e7f9
- **42.98s | G2** Entity state changed: resource moved; state="moved"; refs: 79407e16e6cb4ef1b9ec83a813f990c9
- **42.98s | G2** Entity state changed: resource moved; state="moved"; refs: 955a6b62d8904a6db6d8574fdaa63b65
- **42.98s | G2** Entity state changed: resource moved; state="moved"; refs: 98c0416a071344fc964484c33b3a3020
- **43.00s | G2** Lifecycle success; obs=gga-1:blarglike:860; state="success"; refs: d9c6118e281e4328848011ea3228f058
- **43.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:860; refs: 38dd45e3f2124c3480672bae3567b20c
- **43.20s | G2** Lifecycle success; obs=gga-1:blarglike:864; state="success"; refs: e65f386548bb41628dddaaac8669221f
- **43.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:864; refs: b9d3ab18254c4d7e9efa5777d26cbb02
- **43.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:864; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a8c529ba3a3b47a4891b9f29dab844a7
- **43.25s | G2** Entity state changed: resource moved; state="moved"; refs: 048980ac0d8c4b81a89519975da9ade4
- **43.25s | G2** Entity state changed: resource moved; state="moved"; refs: 615395bfc3c24d9ebc689898bca91d29
- **43.25s | G2** Entity state changed: resource moved; state="moved"; refs: 1cf3587e4af0406898b5a24e1aa24f58
- **43.40s | G2** Lifecycle success; obs=gga-1:blarglike:868; state="success"; refs: 7fcde37885aa41e78be8ff8d13969b0f
- **43.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:868; refs: e9ae8095fe6a45afb77771b8bbe37ca5
- **43.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:868; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 42bc4bb9078f4016987f7f1f99fd48c9
- **43.52s | G2** Entity state changed: resource moved; state="moved"; refs: 54264d635cda4aa0aa9449a789b58851
- **43.52s | G2** Entity state changed: resource moved; state="moved"; refs: ab6b3b009c644c6f89081b1db4da1ab6
- **43.52s | G2** Entity state changed: resource moved; state="moved"; refs: b5e537d8c8eb400c92408a5b0dea424c
- **43.60s | G2** Lifecycle success; obs=gga-1:blarglike:872; state="success"; refs: 9ce954b23b6f48ccbc78c16fecfb0edb
- **43.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:872; refs: 9b24e69f08d140008d681e6eda9fedfe
- **43.78s | G2** Entity state changed: resource moved; state="moved"; refs: 74c62b9fec164f1e938ce043a9f76301
- **43.78s | G2** Entity state changed: resource moved; state="moved"; refs: c47ad383f6694c92a7940e154ce7fea3
- **43.78s | G2** Entity state changed: resource missing; state="missing"; refs: 8d4e12a5427e48a7805e284f77ed1839
- **43.80s | G2** Lifecycle success; obs=gga-1:blarglike:876; state="success"; refs: 2cc087e18c824ec694505a5b3e5c2175
- **43.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:876; refs: c0df861ae00d4b808b74725d565573b0
- **44.00s | G2** Lifecycle success; obs=gga-1:blarglike:880; state="success"; refs: 6bcc0dc62ff74960a47c106139bad580
- **44.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:880; refs: 8ad952a91c6e44828946e53302ff927a
- **44.04s | G2** Entity state changed: resource moved; state="moved"; refs: 4bd1820075eb42b19ba549fbdc7a0454
- **44.04s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a9bab1d48eee43dd8b629a173d410c04
- **44.04s | G2** Entity state changed: resource moved; state="moved"; refs: b8acbf8960bf47d08f708677264ff2e7
- **44.20s | G2** Lifecycle success; obs=gga-1:blarglike:884; state="success"; refs: 5f7e26c34f534668b052fbb57473ccb8
- **44.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:884; refs: 301a4745ad8f41358e1717ce1bce06b2
- **44.31s | G2** Entity state changed: resource moved; state="moved"; refs: 35bd152515444cacac7a490a7f702d75
- **44.31s | G2** Entity state changed: resource moved; state="moved"; refs: 3ff73d85b2714abd82bdf1d7fb18fa4b
- **44.31s | G2** Entity state changed: resource moved; state="moved"; refs: d57b0d42f0eb4a05ae9996d31100a667
- **44.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:888; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 16 times through 47.4s; refs: 2c71120cb9db4a4c86dd28bdd7c5a80b, 9a034c11669d4f26bda35c3aa96e1180, 97ad6d3d5b324006a25c12cf752d98fd, +13 trace refs
- **44.40s | G2** Lifecycle success; obs=gga-1:blarglike:888; state="success"; refs: d1dbb0f850094b128595d65a10b0b9dd
- **44.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:888; refs: fe9affdea541463b8f7171d615d87a82
- **44.58s | G2** Entity state changed: resource moved; state="moved"; refs: b85ac3bd0e50465a8e6ee4f5e797a286
- **44.58s | G2** Entity state changed: resource moved; state="moved"; refs: ac11d8e5a6394eb798b6c379e64b9680
- **44.58s | G2** Entity state changed: resource moved; state="moved"; refs: baa5868ce23a42f5a38abdc9d5e5de93
- **44.60s | G2** Lifecycle success; obs=gga-1:blarglike:892; state="success"; refs: f23a8bd5ede74c3ca3c365620609c67e
- **44.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:892; refs: 73d26b8be56841f8bf05722174a92906
- **44.80s | G2** Lifecycle success; obs=gga-1:blarglike:896; state="success"; refs: 71ee8168a7af473794e2113bfbb21438
- **44.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:896; refs: 2dedf7c83c2040c0be25a9b017805c80
- **44.85s | G2** Entity state changed: resource moved; state="moved"; refs: 16af43cbd71f4b30aec216e0839dd4c6
- **44.85s | G2** Entity state changed: resource moved; state="moved"; refs: 55cbf96d664940b5be953694b72fbb37
- **44.85s | G2** Entity state changed: resource moved; state="moved"; refs: 5b9657fe0cb8498ab26cf50b962fbfc3
- **45.00s | G2** Lifecycle success; obs=gga-1:blarglike:900; state="success"; refs: b29793263d4e431aa0a73449dcf7e6b1
- **45.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:900; refs: 6a044dd600134657b1a49d850f0e2728
- **45.12s | G2** Entity state changed: resource moved; state="moved"; refs: b052b00ff0c94041ad3afafb036a3458
- **45.12s | G2** Entity state changed: resource moved; state="moved"; refs: 62050810d1e74ae8b7c1003e11a9ba0d
- **45.12s | G2** Entity state changed: resource moved; state="moved"; refs: e743b86b463d4ca08c714d45d7fd5490
- **45.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:904; expected_effect="produce the documented effect of ArrowRight"; repeated 4 times through 47.6s; refs: 8b84b0c0a8684e138febbea1af14fc94, 68f6965e0d3f461e8bf2f2bcf3786471, 09e3459844b54bc68d479249632e81b6, +1 trace refs
- **45.20s | G2** Lifecycle success; obs=gga-1:blarglike:904; state="success"; refs: 06ff86551034413b86d6ed1f0bd9437e
- **45.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:904; refs: 497a97c4015e4eaea1c063871f6bab7d
- **45.39s | G2** Entity state changed: resource moved; state="moved"; refs: 4bfc186328a04ce6af440e098568d0f1
- **45.39s | G2** Entity state changed: resource moved; state="moved"; refs: c544434909c5446cb8ff3922b2dc05dc
- **45.39s | G2** Entity state changed: resource moved; state="moved"; refs: 86bf84df43a0471b976686191e8fef3f
- **45.40s | G2** Lifecycle success; obs=gga-1:blarglike:908; state="success"; refs: 44e0c6691b67400e94990424d0519451
- **45.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:908; refs: e3cb0cf347f340c389d0c3af91bc2b9c
- **45.60s | G2** Lifecycle success; obs=gga-1:blarglike:912; state="success"; refs: 9cd9d021aa454cc49cf4e4f356b3f2d3
- **45.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:912; refs: 3d30b5f048d54c85a12dfb858c1a0b48
- **45.67s | G2** Entity state changed: resource moved; state="moved"; refs: 97a72593023c42ce9afd73b183f56d18
- **45.67s | G2** Entity state changed: resource moved; state="moved"; refs: fbdeeb612b674cc0a9b823a1daec302d
- **45.67s | G2** Entity state changed: resource moved; state="moved"; refs: f08aa9ef9fd54671bbb205e5b0ac71ba
- **45.80s | G2** Lifecycle success; obs=gga-1:blarglike:916; state="success"; refs: e2b7401fefc8465b8d6d44d286dfd9cb
- **45.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:916; refs: 6878288c74f14ce6b97e6fc08bf4845c
- **45.99s | G2** Entity state changed: resource moved; state="moved"; refs: f0b0b840dd01445fbf738436ac191822
- **45.99s | G2** Entity state changed: resource moved; state="moved"; refs: 80b45f8801ac45ffb11b2236e9edafea
- **45.99s | G2** Entity state changed: resource moved; state="moved"; refs: 680df471175843ffa6fc31ac5788d1f5
- **46.00s | G2** Lifecycle success; obs=gga-1:blarglike:920; state="success"; refs: e19065b1b4b64b709eb0503843b9b046
- **46.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:920; refs: 20a77a0abe4e4af0b3b9f140474633fe
- **46.20s | G2** Lifecycle success; obs=gga-1:blarglike:924; state="success"; refs: c8d733c0fd13480185f42d51effef007
- **46.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:924; refs: 1056d589fab54ef89878ac1e2a7962fa
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f803691edfdd41b89c58d3e5026ae730
- **46.26s | G2** Entity state changed: resource moved; state="moved"; refs: 06ad7bb1810043e8b854103d8e9ddcf2
- **46.26s | G2** Entity state changed: resource moved; state="moved"; refs: e9a9daeed23a411f8a6d17a6fbba7be8
- **46.26s | G2** Entity state changed: resource moved; state="moved"; refs: 5b0a2693d82d4b9197f721a927959d99
- **46.40s | G2** Lifecycle success; obs=gga-1:blarglike:928; state="success"; refs: 04c4baf8cdb64bd19690fdb87caa1e75
- **46.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:928; refs: 3c5b1aed9ad54cbfba47438795979df3
- **46.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:928; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8cb399fedb68417d9be6ff874f6cf0db
- **46.55s | G2** Entity state changed: resource moved; state="moved"; refs: 436d25da7987429b8310b23c8ba61e3a
- **46.55s | G2** Entity state changed: resource moved; state="moved"; refs: 9e02724e3ebd4aff80506126241c872c
- **46.55s | G2** Entity state changed: resource moved; state="moved"; refs: dee09dc2d43a443f9e3eb95e771c49d7
- **46.60s | G2** Lifecycle success; obs=gga-1:blarglike:932; state="success"; refs: 69b930a6c5a64c57a66707da70e632b1
- **46.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:932; refs: ae83434ce2eb4e5092ff467f76a592b1
- **46.80s | G2** Lifecycle success; obs=gga-1:blarglike:936; state="success"; refs: d315eaf4fac54ecca14e5d540ff0024d
- **46.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:936; refs: bb9bab2dfd0b4a67ba17fb89f8681c6f
- **46.81s | G2** Entity state changed: resource moved; state="moved"; refs: 3a27fe4fa2124f6682934c5ba3f83a2f
- **46.81s | G2** Entity state changed: resource moved; state="moved"; refs: ebb296241c2447d0acd14dbfcc9102f9
- **46.81s | G2** Entity state changed: resource moved; state="moved"; refs: 1f65137cb07c46759dbd6d092ad14d6d
- **47.00s | G2** Lifecycle success; obs=gga-1:blarglike:940; state="success"; refs: 7b44ab8a91614a18861a03c07a0de59f
- **47.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:940; refs: 42196f00562c45ad8330c3098926daf4
- **47.10s | G2** Entity state changed: resource moved; state="moved"; refs: e69499005c3e403cb3c8e9b6ecf2fb44
- **47.10s | G2** Entity state changed: resource moved; state="moved"; refs: 90410fbea85e4872b8fa5d610894b757
- **47.10s | G2** Entity state changed: resource moved; state="moved"; refs: dd8a8d3b773348dbb043ae913557a523
- **47.20s | G2** Lifecycle success; obs=gga-1:blarglike:944; state="success"; refs: 8c4f9eb770d14319ac16e2d8c3eed810
- **47.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:944; refs: 8653305bad014285b8460982551f2c17
- **47.35s | G2** Entity state changed: resource moved; state="moved"; refs: 73db3b4cd9364fa8bede4c6ebde2cd90
- **47.35s | G2** Entity state changed: resource moved; state="moved"; refs: f2c8887ba6ed4fa1b421d07a5d2f36d4
- **47.35s | G2** Entity state changed: resource missing; state="missing"; refs: 2fbde216a91e44158c102f2d8f23e5ca
- **47.40s | G2** Lifecycle success; obs=gga-1:blarglike:948; state="success"; refs: 7cd204a04407450ab79490e48f7a1f2d
- **47.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:948; refs: 0db6c956059c4c19bc428169bb8f78ad
- **47.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:952; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 49.0s; refs: 0a49be334b9244dfa2536eb1cfced707, 8871a82d8dd34600b2e693c52d70fcf6, 2783deb60ef2443f8359e6c79400c8e3, +5 trace refs
- **47.60s | G2** Lifecycle success; obs=gga-1:blarglike:952; state="success"; refs: 56c18c22a8e9435782914addbc1b55ea
- **47.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:952; refs: 8f2609e4febd4b8393ee5af821bbc3e6
- **47.62s | G2** Entity state changed: resource moved; state="moved"; refs: a86606a6c94549d5864fd6e6f4f7e132
- **47.62s | G2** Entity state changed: resource moved; state="moved"; refs: b1913a05ff4a4ccdbe043227c4cf6df2
- **47.62s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a5be3247d576417ab9657652a010d9a8
- **47.80s | G2** Lifecycle success; obs=gga-1:blarglike:956; state="success"; refs: 7509194722044cfc93a558523f5c2aaa
- **47.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:956; refs: 30e933cddd5b4f96a86964cb2ee24086
- **47.92s | G2** Entity state changed: resource moved; state="moved"; refs: 64c98fb4cbc745729177d795eedead68
- **47.92s | G2** Entity state changed: resource moved; state="moved"; refs: d738bb57b5cd424492dfd7f19a0f0c5b
- **47.92s | G2** Entity state changed: resource moved; state="moved"; refs: 718ef45c33d94bab9dd48a2047f5c483
- **48.00s | G2** Lifecycle success; obs=gga-1:blarglike:960; state="success"; refs: 5872a9de48df4a4b9832acdd02ced8dd
- **48.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:960; refs: 5022bccd2ccd404ca87f8482b99fe317
- **48.18s | G2** Entity state changed: resource moved; state="moved"; refs: 27a1c8261c3d4275a5507655886e0e5d
- **48.18s | G2** Entity state changed: resource moved; state="moved"; refs: 6f4c56cc5a9b471c8957b3510e6eb8de
- **48.18s | G2** Entity state changed: resource moved; state="moved"; refs: 22be91054193426aaeadc16053da9fc0
- **48.20s | G2** Lifecycle success; obs=gga-1:blarglike:964; state="success"; refs: 4692d26fa020428fbc1de54ec5609f94
- **48.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:964; refs: 2d02a9ea2afa4564928816996a19d4d8
- **48.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:968; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 49.2s; refs: ce469bc0394d4431a15d7f89a0129b86, 4e0e34b4fc9041f5b18b1db93ed3b3ce
- **48.40s | G2** Lifecycle success; obs=gga-1:blarglike:968; state="success"; refs: 064457aa477e4a40b04004bdccc0bc83
- **48.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:968; refs: 2ee6d4aeed25400aa1b2178014161e79
- **48.45s | G2** Entity state changed: resource moved; state="moved"; refs: 33dd0d9be51c4238852876762e5bfbc5
- **48.45s | G2** Entity state changed: resource moved; state="moved"; refs: dee55c5b096a40079b3eff62a3b49307
- **48.45s | G2** Entity state changed: resource moved; state="moved"; refs: 0dabc6c9f98f4fd29a59c846001105d4
- **48.60s | G2** Lifecycle success; obs=gga-1:blarglike:972; state="success"; refs: 983a76060ab5461ea9064c87defefa63
- **48.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:972; refs: effd03315f104d408a0b5873be1682f9
- **48.73s | G2** Entity state changed: resource moved; state="moved"; refs: 0692ed91d42f44a4ad17c54faaccf971
- **48.73s | G2** Entity state changed: resource moved; state="moved"; refs: dedac9ada441411f9cf6e27d75925397
- **48.73s | G2** Entity state changed: resource moved; state="moved"; refs: 9781c9b4b0264db383f32cba9b717d4e
- **48.80s | G2** Lifecycle success; obs=gga-1:blarglike:976; state="success"; refs: 384101442b59496cb7a3ae3f0c8ba0ae
- **48.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:976; refs: 87e051d13e9e40888ad26f543ed1b919
- **49.00s | G2** Entity state changed: resource moved; state="moved"; refs: d9db2fc995d04a10a19de00361c32f60
- **49.00s | G2** Entity state changed: resource moved; state="moved"; refs: 8d7bea12bd024c9abe6651b0b76c333b
- **49.00s | G2** Entity state changed: resource moved; state="moved"; refs: 5871ee1aabf246a2b6b99b393d436782
- **49.00s | G2** Lifecycle success; obs=gga-1:blarglike:980; state="success"; refs: 48bbaada26c64ed48c4507a5a14e9e0e
- **49.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:980; refs: eed3cd560b2442b09ccc4a285c4f77e3
- **49.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:984; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 24 times through 53.8s; refs: 7299d5d919514788b4a78c89a43da3b3, 7561862d69d3483c9c577a901863922d, cb4c8330d3e1459ba3c61730e75d4543, +21 trace refs
- **49.20s | G2** Lifecycle success; obs=gga-1:blarglike:984; state="success"; refs: 2ad8e9e58df249a98b2297269cac0092
- **49.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:984; refs: c1ce9949891243aa904e26143cdf2b85
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 58494ecd0a1d450ab596f2e24f3ca011
- **49.26s | G2** Entity state changed: resource moved; state="moved"; refs: 17e0e4489ae3423aa26a4a32cb3d6595
- **49.26s | G2** Entity state changed: resource moved; state="moved"; refs: 01765977c7e343609e15004574f3f06d
- **49.26s | G2** Entity state changed: resource moved; state="moved"; refs: e5b3faac42de4c98aeb9da33157c196f
- **49.40s | G2** Lifecycle success; obs=gga-1:blarglike:988; state="success"; refs: 78399e9f21f04d1fb4b57e8ed030e832
- **49.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:988; refs: 82245670dd5b47b0ad5d4c5a86eb7d88
- **49.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:988; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5303521b32ff4f02856e9672c4608c9f
- **49.60s | G2** Lifecycle success; obs=gga-1:blarglike:992; state="success"; refs: 9d71422f94564307a41f33e7d92dcd06
- **49.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:992; refs: 3d877b40299c46f2ac66f4e924fa72a9
- **49.80s | G2** Lifecycle success; obs=gga-1:blarglike:996; state="success"; refs: 7e574dd98a38409aafc2f42076b78746
- **49.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:996; refs: 1b146c0438c14906b2d7eeb8cbdba635
- **50.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1000; expected_effect="produce the documented effect of ArrowRight"; repeated 6 times through 54.0s; refs: 63c383f474ef4186bcf459fe9e1d58d4, 8381c60cf9d04f24885a3cd7c9a56324, 92c731119a434a2abd9049d5b2aaaf13, +3 trace refs
- **50.00s | G2** Lifecycle success; obs=gga-1:blarglike:1000; state="success"; refs: 40ad881874054071807fe4744dde1944
- **50.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1000; refs: 199330529b9448328745d994300d4ce1
- **50.20s | G2** Lifecycle success; obs=gga-1:blarglike:1004; state="success"; refs: 0b8738ad1542424cb5a9a58fb51bb720
- **50.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1004; refs: ae27151d115844659406c229f0d7b7b8
- **50.40s | G2** Lifecycle success; obs=gga-1:blarglike:1008; state="success"; refs: 5d4f959f40a84ffdacc09e0a57740747
- **50.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1008; refs: e4f877f834ca48ea8bebe2a6505d6e73
- **50.60s | G2** Lifecycle success; obs=gga-1:blarglike:1012; state="success"; refs: fae3f494e1d14996b2aad78e37ea48d3
- **50.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1012; refs: 1767e5710eae4cea9b7355b1dbbc7f63
- **50.80s | G2** Lifecycle success; obs=gga-1:blarglike:1016; state="success"; refs: a52a04714e20497a9646b8abef8ca7ee
- **50.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1016; refs: 663f499c5c8c4c42b272873a75787dec
- **51.00s | G2** Lifecycle success; obs=gga-1:blarglike:1020; state="success"; refs: 80a33396db6540ba844e3da388c5a530
- **51.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1020; refs: 0b5c01d7be58409a9d4b17dfc84dc280
- **51.20s | G2** Lifecycle success; obs=gga-1:blarglike:1024; state="success"; refs: 603bbbc956554e849b2c9ea5c2d83632
- **51.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1024; refs: 8c38af2a2cf04537812ee65f0c93f624
- **51.40s | G2** Lifecycle success; obs=gga-1:blarglike:1028; state="success"; refs: 9c176dbb57d34c159b77086b1a6f8476
- **51.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1028; refs: 54fa8bf19ff544e7ab44cab7f8d1a566
- **51.60s | G2** Lifecycle success; obs=gga-1:blarglike:1032; state="success"; refs: a725b5ca0bdd4bd484081ec767d56040
- **51.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1032; refs: ada4fd8ba73047e0b70a03ad1c00c3a8
- **51.80s | G2** Lifecycle success; obs=gga-1:blarglike:1036; state="success"; refs: 0478fd5dd1464a7688aa0b0629713029
- **51.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1036; refs: d8a65d6a95b7446c9ba12324c23cad19
- **52.00s | G2** Lifecycle success; obs=gga-1:blarglike:1040; state="success"; refs: 021e1bf496024d919a62b8c97fa8232b
- **52.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1040; refs: ac09b55bf37f4f30a097a4fb15ed3ad1
- **52.20s | G2** Lifecycle success; obs=gga-1:blarglike:1044; state="success"; refs: 2f721beaaeb943d0b68fb6e1a350f3c3
- **52.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1044; refs: 6c41249c235a45cb822d554e8fdd8172
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7d8a99d4d8974d26b56b605e11849c71
- **52.40s | G2** Lifecycle success; obs=gga-1:blarglike:1048; state="success"; refs: 1bf8fc326a014787a3dfc3f543228a47
- **52.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1048; refs: 463eba94b18d48ab87565262891b39dc
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eeb2a61b7f6e499e8107fd0313853aeb
- **52.60s | G2** Lifecycle success; obs=gga-1:blarglike:1052; state="success"; refs: 791ab4b8b3d045b9abbc28fb110ee5c1
- **52.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1052; refs: 2082b90d3647419ab0b235c4cdd13ffe
- **52.80s | G2** Lifecycle success; obs=gga-1:blarglike:1056; state="success"; refs: f809d83d59924fd2a14f8f72c20beb06
- **52.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1056; refs: 2bee7d7a996c4084b2881b6ed42de635
- **53.00s | G2** Lifecycle success; obs=gga-1:blarglike:1060; state="success"; refs: fadab99d025a407ebde7d851fd6fef50
- **53.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1060; refs: ba154d05c5ec4cab910a50a4375bd472
- **53.20s | G2** Lifecycle success; obs=gga-1:blarglike:1064; state="success"; refs: 08843382e01e4b66ade9abaab63f9a94
- **53.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1064; refs: 55203ba0037d4669b416c9e80e57c034
- **53.40s | G2** Lifecycle success; obs=gga-1:blarglike:1068; state="success"; refs: 0e2afe69b3c143818745b0f381ffd32b
- **53.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1068; refs: cdabaa986dff4b5d9b99f7f897cf3bc9
- **53.60s | G2** Lifecycle success; obs=gga-1:blarglike:1072; state="success"; refs: c7e71802ed6c4c01aec3d9ac569a1625
- **53.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1072; refs: d38439bb38b1464fa571fa58410696f0
- **53.80s | G2** Lifecycle success; obs=gga-1:blarglike:1076; state="success"; refs: 1e6ee42fb6a5431b8a1551ab740deb7a
- **53.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1076; refs: b691efe03859479a8922005b7af17b4e
- **54.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1080; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 54.6s; refs: 4e25e3c4bfdc494eb592b7e1383587f8, 6636d504017a422b847f3ca57422dbf1, 8ebf0c36953448b7b54e5d4279a5f1ec, +1 trace refs
- **54.00s | G2** Lifecycle success; obs=gga-1:blarglike:1080; state="success"; refs: 01a7025d9d4a4c8ca7a9d32fbed99999
- **54.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1080; refs: a292f6a4e29841aea2a26457ab3adac0
- **54.20s | G2** Lifecycle success; obs=gga-1:blarglike:1084; state="success"; refs: 77b0dcb73696478f84700c3a58b32731
- **54.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1084; refs: 28453477f1ff4f54b42710b385929b38
- **54.40s | G2** Lifecycle success; obs=gga-1:blarglike:1088; state="success"; refs: ecf780b9e1c549bcbe651bf159bad566
- **54.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1088; refs: 7d5b0a85ebef4387a085c67d33de47a8
- **54.60s | G2** Lifecycle success; obs=gga-1:blarglike:1092; state="success"; refs: e50ae357b09441198b1f6e80c9b1612f
- **54.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1092; refs: 3aa170f994f24a919daefaaea22f7f6a
- **54.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1096; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 55.4s; refs: 129485aae5ca46b18b32215e41eff150, 934712384dad4f909510390bfdc8ee46, e9d82e62db7c46169c0dbd7abbff30f4, +1 trace refs
- **54.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1096; expected_effect="produce the documented effect of ArrowDown"; refs: f68826a3c96a49bdae508daadbf0f31d
- **54.80s | G2** Lifecycle success; obs=gga-1:blarglike:1096; state="success"; refs: 7ef63f88b36b43478db74896cfe118a9
- **54.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1096; refs: aff5e188171a429bbef76ea0c74903d7
- **55.00s | G2** Lifecycle success; obs=gga-1:blarglike:1100; state="success"; refs: 0a38aec0bed04a6e9d7472062eb3739a
- **55.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1100; refs: 9fd56e0f5c2544839e193f19ecd23f96
- **55.20s | G2** Lifecycle success; obs=gga-1:blarglike:1104; state="success"; refs: 2ccf3c1d232242e7abec6bee97251188
- **55.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1104; refs: 21f699cc23b8456b86b8c0813d180d42
- **55.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1104; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 680d945b4ea74852beba4f6aebc6a6b8
- **55.40s | G2** Lifecycle success; obs=gga-1:blarglike:1108; state="success"; refs: 4c0d130706c64b73b7a2a9578bf5c3e0
- **55.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1108; refs: d99641199ec24e858f4a38fff1ff1561
- **55.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1108; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: faf63d4032764afc8baa4edd208f58b5
- **55.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1112; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 57.0s; refs: 4b3d06132281482d8c5f6fda29ff244f, 132917079849480cb57aeeb6192d9ba6, 52bf94858f104457bbb660c543a75b21, +5 trace refs
- **55.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1112; expected_effect="produce the documented effect of ArrowLeft"; refs: d2cdafa220a54ca086fc225c88570857
- **55.60s | G2** Lifecycle success; obs=gga-1:blarglike:1112; state="success"; refs: ebe5afbae4d44cfba15bb31d45140b75
- **55.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1112; refs: b8d692ce831847779d4b78b945d39221
- **55.80s | G2** Lifecycle success; obs=gga-1:blarglike:1116; state="success"; refs: 523094d6037945eab8da71b4b420957e
- **55.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1116; refs: ec407543f77947539526f242528e7c19
- **56.00s | G2** Lifecycle success; obs=gga-1:blarglike:1120; state="success"; refs: 6468759f5d604a5a9679586b49e1ef06
- **56.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1120; refs: 469c1955ec1b4ac38d954a7a0ae2a527
- **56.20s | G2** Lifecycle success; obs=gga-1:blarglike:1124; state="success"; refs: c500069b2ced4ecea63b65cf4062ba03
- **56.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1124; refs: e35f8e522f5147e78c12680c3f59efc9
- **56.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1128; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 57.2s; refs: b23aede2c80d4ea296b1baba044ad9ce, a4db5afbe08f46afab2723758918bd73
- **56.40s | G2** Lifecycle success; obs=gga-1:blarglike:1128; state="success"; refs: a50e6e5129fb4dae9e0f475769ce1825
- **56.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1128; refs: f64f65ea255b4bc79a10afe9ee02258b
- **56.60s | G2** Lifecycle success; obs=gga-1:blarglike:1132; state="success"; refs: 40d3a6d685db49db94418a05fc1ea4e4
- **56.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1132; refs: 2dca76cb1562474b91acd36a19c7c9c5
- **56.80s | G2** Lifecycle success; obs=gga-1:blarglike:1136; state="success"; refs: 2b8ebeab685d492cbc9c3a3234baed36
- **56.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1136; refs: 37d378021bd04345927e8647c8803a48
- **57.00s | G2** Lifecycle success; obs=gga-1:blarglike:1140; state="success"; refs: 27e05e8b34d84d57a6d1a13922259397
- **57.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1140; refs: 370ca9c9a1c44b70ab4a3c9bcdb1b520
- **57.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1144; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 57.8s; refs: d57fe0560fb440bcb005858a39c580ba, 17580a3e4df44b3781cf981a4a84d989, e8ea6b914b954df1bb4bd8eed86a00e7, +1 trace refs
- **57.20s | G2** Lifecycle success; obs=gga-1:blarglike:1144; state="success"; refs: 8a33e0bff514453d915fc28b049b4762
- **57.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1144; refs: 54f88665cd7443d7888f304bf4efffa4
- **57.40s | G2** Lifecycle success; obs=gga-1:blarglike:1148; state="success"; refs: 7066e7fd47504b51a3e74f83e21c88a0
- **57.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1148; refs: b0e37f6bc9f64a7fb2562d3e19c16913
- **57.60s | G2** Lifecycle success; obs=gga-1:blarglike:1152; state="success"; refs: 6a3321c87e2941bf87bafc0dfd302718
- **57.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1152; refs: 4cc0f8ba91304c6f977cddc6fd05935c
- **57.80s | G2** Lifecycle success; obs=gga-1:blarglike:1156; state="success"; refs: b756cba791cb4547b970b8d5519d9e08
- **57.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1156; refs: 44203f6eb86a469b92b27705feaaadd7
- **58.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 58.6s; refs: ac967f55967e413db3a98182e4caa5c0, 3d3c76cb52974ef4b9e115fd3eb846ee, 31654b8549d54a68bbc523b73bd6b742, +1 trace refs
- **58.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1160; expected_effect="produce the documented effect of ArrowRight"; refs: b9fd0f53f105464f8516759b54c02e80
- **58.00s | G2** Lifecycle success; obs=gga-1:blarglike:1160; state="success"; refs: 2ef2b746e5974c81ad00c6ff451efed6
- **58.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1160; refs: c098ce212f714ba088dc423daac1e51d
- **58.20s | G2** Lifecycle success; obs=gga-1:blarglike:1164; state="success"; refs: b1e4789aa5874c51b1e4d500701051f4
- **58.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1164; refs: e3a1e83f903942ebbcc24ae542e69912
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 40980896883841d18611f291eeb27fd7
- **58.40s | G2** Lifecycle success; obs=gga-1:blarglike:1168; state="success"; refs: 783b5665984742da9f73e273c2fc92a5
- **58.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1168; refs: 11b9c7e3429945eda947fa5afef014ed
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 321bba6a2289453fa6dfccdf2b024db5
- **58.60s | G2** Lifecycle success; obs=gga-1:blarglike:1172; state="success"; refs: 5ee807aa2ef14944a114f5134e47977c
- **58.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1172; refs: 9741b00a789248d4b506de5b5178de09
- **58.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1176; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 59.4s; refs: a4665b9117c54303bede08514f81ff89, ea73a2eb17984ef5b3880c26d0004c82, ef9a901c68a74223b1ea367202a3881d, +1 trace refs
- **58.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1176; expected_effect="produce the documented effect of ArrowLeft"; refs: 8dada594942f450a97080e2b51c769d7
- **58.80s | G2** Lifecycle success; obs=gga-1:blarglike:1176; state="success"; refs: 4f77af126aae4489bc5c20197609d6ff
- **58.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1176; refs: 5f472ed291d845e4a60b271f781a3259
- **59.00s | G2** Lifecycle success; obs=gga-1:blarglike:1180; state="success"; refs: 25165836859649009e031b1bd6df5796
- **59.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1180; refs: d43d90056bbf4dd5903e469dabe1be7d
- **59.20s | G2** Lifecycle success; obs=gga-1:blarglike:1184; state="success"; refs: 0f696b8bb4df4277802e75b8fecae420
- **59.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1184; refs: 5d5b420a53e944fcabc380b7b7a179a9
- **59.40s | G2** Lifecycle success; obs=gga-1:blarglike:1188; state="success"; refs: a269dfe5499f4bcabbfbda314b3c2434
- **59.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1188; refs: ae3a5f11722c4415afbd0e3567570b1b
- **59.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1192; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 59.8s; refs: 9119d97934244e568a8c2f07d7ea8b20, 213dcefc70ec441ba016a76ae75f9c26
- **59.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1192; expected_effect="produce the documented effect of ArrowRight"; refs: 1283c2163c9d48a3b1d20aff3c894818
- **59.60s | G2** Lifecycle success; obs=gga-1:blarglike:1192; state="success"; refs: b71d3cbc8f324d0eab4b1c46c186af50
- **59.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1192; refs: 7c9c250273f8486f994c908347f241d8
- **59.80s | G2** Lifecycle success; obs=gga-1:blarglike:1196; state="success"; refs: fbe33bfd54d84e8493154b422aae0934
- **59.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1196; refs: c41a3897cba84cb19af3f8a16c193e98
- **80.06s | G4** Inputs released during interruption; refs: cc8f38420549468ba7e6c47f871ace42

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 2 | 0 | 1 | 1 | 0 |
| blarglike | tactical_llm | 3 | 0 | 0 | 0 | 3 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | inappropriate | ineffective | 0.97 | demonstrated | `4c36424e80034a21b28678f3716155ed` / `gga-1:blarglike:160` | The paired frames show no player movement, a wall-collision message, and a one-point battery loss after the selected downward input. | CPU selection event 4c36424e80034a21b28678f3716155ed; observation gga-1:blarglike:160, Physical execution 750a81e033304bfb8aac2824fe9893d9, Post-action observation gga-1:blarglike:164, data/experiments/V10.2.32/20261208_2037/episodes/20261208_2037_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg, data/experiments/V10.2.32/20261208_2037/episodes/20261208_2037_r01_01_blarglike_blarglike/screenshots/frame-000000164.jpg |
| blarglike | cpu | inappropriate | erroneous | 0.91 | associated | `c1cef82bf2ba4f588bdfb5f1ca974e5c` / `gga-1:blarglike:268` | Both frames show the mission-success terminal overlay and battery at zero; the post-action frame shows no visible game-state change. | c1cef82bf2ba4f588bdfb5f1ca974e5c, d2c9b768153746098d6c47a8d57c7da5, 28ea853a103d47acaa684fd9925955d1, observation gga-1:blarglike:268, observation gga-1:blarglike:272, episodes/20261208_2037_r01_01_blarglike_blarglike/screenshots/frame-000000268.jpg, episodes/20261208_2037_r01_01_blarglike_blarglike/screenshots/frame-000000272.jpg |
| blarglike | tactical_llm | unclear | inconclusive | 0.95 | unresolved | `4baed3b388e243eb9f4b02ad4cf31e4d` / `gga-1:blarglike:332` | The pre/post pair depicts a changed player position and battery value, but the recommendation action and its arbitration/dispatch relationship are absent from the supplied evidence. | 4baed3b388e243eb9f4b02ad4cf31e4d, ed2b82de7c574ed79e3ac67677c51073, 676432ff16bc4315b8680c294ba34d28, observation gga-1:blarglike:332, observation gga-1:blarglike:336, episodes/20261208_2037_r01_01_blarglike_blarglike/screenshots/frame-000000332.jpg, episodes/20261208_2037_r01_01_blarglike_blarglike/screenshots/frame-000000336.jpg |
| blarglike | tactical_llm | unclear | inconclusive | 0.95 | unresolved | `9f6f5932174346209c48e38cf73098c4` / `gga-1:blarglike:336` | Images are available and show a physical game-state change, but the recommendation content and evidence of tactical selection are missing. | 9f6f5932174346209c48e38cf73098c4, a2b01fb11e9a4cfaadddcda681bf9698, 4424ffd82cc6442eb9c2a0d1c165bb0d, observation gga-1:blarglike:336, observation gga-1:blarglike:340, episodes/20261208_2037_r01_01_blarglike_blarglike/screenshots/frame-000000336.jpg, episodes/20261208_2037_r01_01_blarglike_blarglike/screenshots/frame-000000340.jpg |
| blarglike | tactical_llm | unclear | inconclusive | 0.95 | unresolved | `31f43cb420454d1b90fb6c3063c7d734` / `gga-1:blarglike:348` | The screenshot pair is retained, but the tactical recommendation content and a link from it to the physical CPU action are not supplied. | 31f43cb420454d1b90fb6c3063c7d734, 077c466b1bf5498691d379146762f8ae, 054fdf0788b34ad3a9939349be32e005, observation gga-1:blarglike:348, observation gga-1:blarglike:352, episodes/20261208_2037_r01_01_blarglike_blarglike/screenshots/frame-000000348.jpg, episodes/20261208_2037_r01_01_blarglike_blarglike/screenshots/frame-000000352.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 3; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 4, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `138.059s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `341.929s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10232-01 | deferred | None | N/A | N/A |  |
| V10232-02 | deferred | None | N/A | N/A |  |
| V887-01 | deferred | None | N/A | N/A |  |
| V10232-03 | deferred | None | N/A | N/A |  |

Codex reported 4 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


