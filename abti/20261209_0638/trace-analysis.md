# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.43", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 96.27776104025543, "source_observations_complete": true, "updates": 294}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `99b19c23ee37457e99e0b59f7c12224a` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ec2f58b8cd8743ca8420afd58ece1035` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0e6946b809354f63bc673b9d0ecc2377` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `04c3d1e6c53d413090ccc3a279fad609` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `efc8bb8798704f7ea2bbdb6976c890e2` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5a25610c00524ec79e85d834c55c5902` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2a84ad3816b340bc96a2baab1f81f9af` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7005e2f4a72e4ed6ade9ec74bc2236b5` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2fa3b317a4fe4a73909c3e982ef1cfb9` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `745b45d1ae3044abac46b86e3638c6f4` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c21d2bf5d7214b6f8918af0e5d298886` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e403362f9ade4b0db2cb7cd228f06d32` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 105, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 117, "motion_identity_observations": 90, "physical_input_events": 255, "semantic_identity_observations": 117, "spatial_updates": 294}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2f546fa8f0924be4a73dafdf354dfed5` at `26.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ca27a195eed949769fae2dd53d3d6384` at `26.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e080cfcf8e564d9ebc597ae893f8a688` at `27.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `75b9c0833bfe40c19d12adeac880e5b8` at `27.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a90c9c93aa084424bc975a3373010a1e` at `27.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `728e679ce5214b3193dfacb9de477b83` at `27.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `26f40a52f760432a864a8cefc0b88db0` at `27.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ad6cb5aa8e0649c79af36170f66b0faf` at `28.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c0e3e51069db4dae99fe06f0b93f4ae0` at `28.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8bc78ace871543a6b22088c3b272c0fb` at `28.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ec676fefe2f64728ad3c8f62e56866c1` at `28.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ca96a7b9fa664c42b04b5756e9430490` at `28.8s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261209_0638_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.42"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6337, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [9.251260266057216, 22.98836959002074, 33.218872867990285, 11.164580610929988]}, "macro_acceptance_attempts": 0, "macro_compilation_attempts": 0, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 5, "rejection_reasons": {"expired": 1, "response_parse_error:invalid situation": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3328, "prompt_tokens": 128830, "total_tokens": 132158}}, "bytes_written": 23366422, "dropped": 0, "dropped_essential": 0, "events": 6275, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00013014499563723803, "instrumentation_overhead_s": 1.3651625917991623, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 21, "saturation": 0, "serialization_s": 0.2331945134792477, "total_instrumentation_overhead_s": 1.3651625917991623, "trace_bytes": 23366422, "trace_writer": {"bytes_written": 23366422, "dropped": 0, "dropped_essential": 0, "events": 6275, "flush_complete": true, "flush_duration_s": 0.00013014499563723803, "instrumentation_overhead_s": 1.3651625917991623, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 21, "saturation": 0, "serialization_s": 0.2331945134792477, "total_instrumentation_overhead_s": 1.3651625917991623, "trace_bytes": 23366422, "write_errors": 0, "writer_busy_s": 1.2310227726120502, "writer_terminated": true, "written": 6275}, "write_errors": 0, "writer_busy_s": 1.2310227726120502, "writer_terminated": true, "written": 6275}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.074988, "p95_s": 0.0866, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 294, "mean_s": 0.016025452612072458, "p95_s": 0.021048872033134103, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.11272, "p95_s": 0.1294, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 1, "trace_errors": 1}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `046fd74f22da495898a57f0aeeb204ba` at `25.6s`.

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure or response parsing failure occurred during gameplay.
Value: `{"completed_requests": 4, "failed_requests": 1, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 5}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7f11f7c6ae0643eba8ac6fabcc5add6b` at `80.58062356489245s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.5694678069557995 s; successful requests 293/293; stage samples 1143.
Value: `{"recommendation_age_s": {"count": 264, "mean": 0.3143423561039416, "p95": 0.5694678069557995}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 264, "mean": 0.3143423561039416, "p95": 0.5694678069557995}, "inference_s": {"count": 293, "mean": 0.1063896800449385, "p95": 0.25663445703685284}, "preprocessing_s": {"count": 293, "mean": 0.03611456152328223, "p95": 0.0877319589490071}, "queue_s": {"count": 293, "mean": 0.05213158365312023, "p95": 0.13992581306956708}}, "submitted": 293, "successful": 293}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 1, "cpu_agreement": 1, "dispatched": 3, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 264, "selected": 2, "visual_view_counts": {}}`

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
Value: `{"blarglike": {"decision_count": 294, "lifecycle_samples": 294, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 241, "completed_programs": 9, "completed_without_physical_dispatch": 0, "cpu_opportunities": 278, "cpu_suppressed_by_lifecycle": 30, "dispatched_actions": 244, "effective_actions": 259, "physical_inputs": 255, "selected_action_decisions": 261, "selected_decisions": 294}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 9, "interrupted": 1, "started": 11}, "terminal_executions": 9}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 17.0764755, "p95_s": 33.218873}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 9.704509309958667}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.2558922558922559, "lifecycle_s": 59.39999999999999, "observed_s": 15.199999999999998}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.39999999999999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 4, "cues": 16, "unattributed": 4, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 9.704509309958667}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261209_0638_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 9.423279257956892, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.01561394997406751, "provisional_before_first_decision": true, "request_id": "15f9d97c9d8843c999e3caab2c39a107", "stage_timings_s": {"commit_s": 0.15349808591417968, "eligible_wait_s": 0.0010542889358475804, "inference_s": 9.25126, "request_preparation_s": 0.0003049420192837715, "route_to_request_created_s": 0.0018136739963665605, "scheduling_s": 0.013905522064305842, "validation_s": 0.00046765804290771484}, "validated_objective_delay_s": 9.421394919976592}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 78, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261209_0638_r01_01_blarglike_blarglike", "guidance_event_id": "6956ae5486a34702b5ebf552eb99792e", "guidance_request_id": "15f9d97c9d8843c999e3caab2c39a107", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0638_r01_01_blarglike_blarglike", "guidance_event_id": "903960166204489b96329d4fa519847b", "guidance_request_id": "15f9d97c9d8843c999e3caab2c39a107", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0638_r01_01_blarglike_blarglike", "guidance_event_id": "47ebb123eeef4cf9973e140311b9a57b", "guidance_request_id": "15f9d97c9d8843c999e3caab2c39a107", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0638_r01_01_blarglike_blarglike", "guidance_event_id": "e6bbe19929894a3a9301f4aa98cc1f96", "guidance_request_id": "15f9d97c9d8843c999e3caab2c39a107", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0638_r01_01_blarglike_blarglike", "guidance_event_id": "989503da2af4482dad351fd941f105c9", "guidance_request_id": "15f9d97c9d8843c999e3caab2c39a107", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6956ae5486a34702b5ebf552eb99792e` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `903960166204489b96329d4fa519847b` at `7.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `47ebb123eeef4cf9973e140311b9a57b` at `8.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e6bbe19929894a3a9301f4aa98cc1f96` at `8.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `989503da2af4482dad351fd941f105c9` at `8.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d8bc658441dc4413b4cfd91a64339574` at `8.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `aadc6b222ee54c09a18db5a819d811e0` at `8.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a171a60318e14d958823d9fbac446e1f` at `9.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d1190c24145f4a3f927f70a0b2751e48` at `9.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `755c8921226643f38da9a1586c77566a` at `9.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `29e11034de5b44dea65fca506a3a7807` at `9.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `32c95a0d58244b63978c7ee61a461a4b` at `9.8s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 103}`

### V82-03 — Indicator temporal consistency: FAIL
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 1, "reward_events": 15}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7631c78c04774a21880747226ffd231e` at `56.2s`.

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 15, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 119}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 15, "pairs": 0, "reward_events": 2, "score_samples": 61, "uncertain_measurements": 0}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 445, "malformed": 0, "scene_transitions": 0, "trial_events": 445}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 295 | 219.655 | 0.010300171304636209 / 0.014407795970328152 | 295 / 0 | 264 / 30 | 0 | 0 | 264 / 0 | 236 | 0.2350154100460612 / 0.25727547495625913 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 295 (100.0%) |
| Tactical LLM | 293 | 218.166 | 0.14374913320417354 / 0.3388663800433278 | 293 / 0 | 2 / 262 | 28 | 0 | 1 / 1 | 3 | 0.2377403217057387 / 0.23973432404454798 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 264 (100.0%) |
| Strategic LLM | 5 | 3.723 | 19.155771 / 33.218873 | 2 / 2 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 2 (40.0%) / 3 (60.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 233, "hybrid-cpu-explorer-async-vlm-v3": 3}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 295 | 0.010300171304636209 / 0.014407795970328152 | 295 / 0 | 264 / 30 | 264 / 0 | 236 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 295 (100.0%) |
| Tactical LLM | 293 | 0.14374913320417354 / 0.3388663800433278 | 293 / 0 | 2 / 262 | 1 / 1 | 3 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 264 (100.0%) |
| Strategic LLM | 5 | 19.155771 / 33.218873 | 2 / 2 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 2 (40.0%) | 3 (60.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/295 | 0.0% | no attributable action-effect or objective-progress evidence (295) |
| Tactical LLM | 0/264 | 0.0% | no attributable action-effect or objective-progress evidence (236); recommendation rejected without an execution outcome (28) |
| Strategic LLM | 2/5 | 40.0% | no accepted, applicable guidance influence record (3) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 145 | 144 / 1 | 129 | 123 | 1.0 | 0 |
| 30.0–60.0 | 149 | 149 / 1 | 126 | 110 | 0.0 | 0 |
| 60.0–80.58085584093351 | 0 | 0 / 2 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `fd1f2ed3aa8a4f8fb072e266a0d78089` |
| 1.2 | 0 | 0 | 0.0 | 0 | `5cc2de6fdb8a4dd2acdbfd1119220010` |
| 2.2 | 1 | 1 | 0.0 | 1 | `a8268eb44f08467185cf14e0575a444e` |
| 3.4 | 1 | 1 | 0.0 | 0 | `531482b0d85a4aa893595a1a96c1ba84` |
| 4.4 | 1 | 1 | 0.0 | 0 | `76f212db809148cb83bd2517689d83ea` |
| 5.4 | 1 | 1 | 0.0 | 0 | `4e491b38aef344e6825500a32cfe6563` |
| 6.4 | 1 | 1 | 0.0 | 0 | `38c72d9960ef41c6819dc9169536394e` |
| 7.4 | 1 | 1 | 0.0 | 0 | `b48267edd6594a9ca509b95de60df750` |
| 8.4 | 1 | 1 | 0.0 | 0 | `10c019420e41445cace57c21b85ce2f3` |
| 9.4 | 1 | 1 | 0.0 | 0 | `6c36246097fc4f45a68b9e1dc798e03c` |
| 10.4 | 1 | 1 | 0.0 | 0 | `d6c667cac5da47f4880a0b723abe1c56` |
| 11.4 | 1 | 1 | 0.0 | 0 | `7338cca387da4fea81613f4c16a2f49a` |
| 12.4 | 1 | 1 | 0.0 | 0 | `bf4848426ec24d889bb79b5697cf51c0` |
| 13.4 | 1 | 1 | 0.0 | 0 | `16ba0e9b17c1438db268876b4133b227` |
| 14.4 | 0 | 1 | 0.0 | -1 | `326dbcf561a8497982dbbe748c4e3a34` |
| 15.4 | 0 | 1 | 0.0 | 0 | `ad830533336b43dc9058c8aa9b7b8478` |
| 16.4 | 1 | 1 | 0.0 | 1 | `dea05654f077426d9df14fccf44adeb4` |
| 17.4 | 1 | 1 | 0.0 | 0 | `cb9630ede1dd41a2955658a0f47bde2e` |
| 18.4 | 1 | 1 | 0.0 | 0 | `f6fca63983b34e18a430b65bafcadca1` |
| 19.4 | 1 | 1 | 0.0 | 0 | `a6c0b7113cae4ed3838a473128ac00bb` |
| 20.4 | 1 | 1 | 0.0 | 0 | `7dc42867812c49cc9543edae9ca3bfe0` |
| 21.4 | 1 | 1 | 0.0 | 0 | `ff96e0bb0253435e87987e40f291c9ee` |
| 22.4 | 1 | 1 | 0.0 | 0 | `f7e5a03592504904af02a0b140072138` |
| 23.4 | 1 | 1 | 0.0 | 0 | `50039d5d8c224bf3b333730b3a91036b` |
| 24.4 | 1 | 1 | 0.0 | 0 | `d854627116a647c08df231bed04e0674` |
| 25.4 | 1 | 1 | 0.0 | 0 | `8c63d4329e2e41988928ef2e0e53bb7a` |
| 26.6 | 1 | 1 | 0.0 | 0 | `93dd6d53569140a9892b925af451db99` |
| 27.6 | 1 | 1 | 0.0 | 0 | `ba4c1eb702d7440c82a4a5f27a459485` |
| 28.6 | 0 | 1 | 0.0 | -1 | `f5d62ef55c0244d392c98fed337c61e9` |
| 29.6 | 1 | 1 | 0.0 | 1 | `34ece324db094057b78102080f800033` |
| 30.6 | 1 | 1 | 0.0 | 0 | `64c86ba592cd4125855ae079b25a4ecd` |
| 31.6 | 1 | 1 | 0.0 | 0 | `95ef6048a399453b8e8fd58eeed828a3` |
| 32.6 | 1 | 1 | 0.0 | 0 | `3868e4d4019f43908be41ab2cf802857` |
| 33.6 | 1 | 1 | 0.0 | 0 | `03357ea66d4c4aeeb1e107bcf3b8871d` |
| 34.6 | 1 | 1 | 0.0 | 0 | `959ab15c9ba14e429a1b1f11fc2229d7` |
| 35.6 | 1 | 1 | 0.0 | 0 | `99150cdf7431497082416324342dc2c4` |
| 36.6 | 1 | 1 | 0.0 | 0 | `c40e236a375549b3a225df2e3666f255` |
| 37.6 | 1 | 1 | 0.0 | 0 | `195e720af0d84d2cb88475bd11e8dc91` |
| 38.6 | 1 | 1 | 0.0 | 0 | `628c2bda65cc4a208f35ac77e1e9ed6a` |
| 39.6 | 1 | 1 | 0.0 | 0 | `e64f4dff0c8b48e78f02bdebdf508a2a` |
| 40.6 | 1 | 1 | 0.0 | 0 | `4eae15ecd8fc485d9d1c7ff73fe6b84b` |
| 41.6 | 1 | 1 | 0.0 | 0 | `4b232d79955d4ee0b1ebf985a340d4f7` |
| 42.6 | 0 | 1 | 0.0 | -1 | `11e896004fe64697812aae35e91f7ae2` |
| 43.6 | 1 | 1 | 0.0 | 1 | `82e6441bd4cd49bf89916ac4673c2265` |
| 44.6 | 1 | 1 | 0.0 | 0 | `dc0f230cb3c14faaa7cefd8a9c7e8993` |
| 45.6 | 1 | 1 | 0.0 | 0 | `8bd3d46c27f04359b8175107036dc89b` |
| 46.6 | 1 | 1 | 0.0 | 0 | `d6d93cf09a464f2bb0634dec404ca348` |
| 47.6 | 1 | 1 | 0.0 | 0 | `bcb287f5d559486a9dfbd4082aecf3f7` |
| 48.6 | 1 | 1 | 0.0 | 0 | `7857a38ee08f429c943a07a5c14cb6ef` |
| 49.6 | 1 | 1 | 0.0 | 0 | `41a0405899b24f28865f64eede529424` |
| 50.6 | 1 | 1 | 0.0 | 0 | `a64410a99e634c61a534e13bc5e57485` |
| 51.8 | 1 | 1 | 0.0 | 0 | `acf3bd9e45e149398c7ce1d5edfcade8` |
| 52.8 | 1 | 1 | 0.0 | 0 | `af32fdcef8ae43d4bd119d166b076306` |
| 53.8 | 1 | 1 | 0.0 | 0 | `eb5af2fc8df24d05b10bb2e84e0cdc0e` |
| 54.8 | 1 | 1 | 0.0 | 0 | `cffb8e166f4c492ea850984314a5bbdf` |
| 55.8 | 1 | 1 | 0.0 | 0 | `406d3a9d03394245bc76d01b0bca80fa` |
| 56.8 | 0 | 1 | 0.0 | -1 | `643bad99111e4e13a78ce895a130c3f1` |
| 57.8 | 1 | 1 | 0.0 | 1 | `d3fc6b5ca6d24c70ab7cacec106b744d` |
| 58.8 | 1 | 1 | 0.0 | 0 | `03527c796c2144538ac8dee4183f6c28` |
| 59.8 | 1 | 1 | 0.0 | 0 | `4708ac841cbf46cd96b3f319a1ff5c40` |
| 60.0 | 1 | 1 | 0.0 | 0 | `c7f9a6c721794d3ab9d9296e88eab471` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 8b1fd3c1e79649358459c0fb9c9826f9, a88019af5e884d5d915b7afb61195a6e, b7fdb06c58484108b5046ae7c41c3738, 18ad5b8c13dd45439ead6898d9b7c4d1, cbb8a5edf21945879e6a926456597a56 / action:0d44223ff9a2d01f | 78d32a1aa2294cdf943edf19aa08441d, 1384680070b04170ad08c14492fe2688, 307cebc8812b4be4b933c9e4d0bce4ec, 40d3b7e95bb944a582e32bae34746595, 0faa0edd24c44f98b4f993f497d95127, 1995fd8924b0496fb9b9410d7fb43c25, f79742dd37574cbabac633f49122946e, bd9169b6f5dd41d69afffc99d709b104, dbf6591cd20244889545931138ee83e8 |
| repeated_stagnation | ineffective | 0.9 | a88019af5e884d5d915b7afb61195a6e, b7fdb06c58484108b5046ae7c41c3738, 18ad5b8c13dd45439ead6898d9b7c4d1, cbb8a5edf21945879e6a926456597a56, d470351108de42649e6eeec89106f287 / action:0d44223ff9a2d01f | cea298d021584dc380bd3964f43be979, 40d3b7e95bb944a582e32bae34746595, 0faa0edd24c44f98b4f993f497d95127, 1995fd8924b0496fb9b9410d7fb43c25, f79742dd37574cbabac633f49122946e, bd9169b6f5dd41d69afffc99d709b104, dbf6591cd20244889545931138ee83e8, d19639eaf43b47c281b61f5ba82f973a, daf9e4a71bac46efb615999f897e2053 |
| repeated_stagnation | ineffective | 0.9 | 0b588ea01f81435cb7bf99aa12b37447, fe615f77d1ff403a9982974fdbcd9a08, d0c1b24dfa3c4ca1badf398b33446ea7, 850808586afe4b22954d8c0e7b896a83, d3203aeeb93048fab0e9111eb473524d / action:2ddac5e22c8f2383 | 99f2632956474d51b2fa462088330069, 91db1ff73fb54a54a49493881294023b, 727485fc91b74acead5048afb4388145, 6c57415369e64a40bd0c5cf861bf68ec, 64f3031677474c6bb66ecf1570dd6fc0, 9fb6edd973c546af8e51b669a4f2664e, 57cebb7a3e044659af6170dd5eb19db2, e51544f8f54c497189bc0d4795c6a16b, 039f309082c54a6ba0c0248817daa427 |
| repeated_stagnation | ineffective | 0.9 | 0b588ea01f81435cb7bf99aa12b37447, fe615f77d1ff403a9982974fdbcd9a08, d0c1b24dfa3c4ca1badf398b33446ea7, 850808586afe4b22954d8c0e7b896a83, d3203aeeb93048fab0e9111eb473524d / action:2ddac5e22c8f2383 | ef3c728236bb4244adf8b1666967c266, 91db1ff73fb54a54a49493881294023b, 727485fc91b74acead5048afb4388145, 6c57415369e64a40bd0c5cf861bf68ec, 64f3031677474c6bb66ecf1570dd6fc0, 9fb6edd973c546af8e51b669a4f2664e, 57cebb7a3e044659af6170dd5eb19db2, e51544f8f54c497189bc0d4795c6a16b, 039f309082c54a6ba0c0248817daa427 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `d860c05c50004c8d9d35e09cfb968ef7` / `gga-1:blarglike:80` | 865f80861f844162b1a57585ae019bf5, 4d30f7a471d84205bb9bed35298f3b34 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b5e554d5d4eb4c4894041b2494794012` / `gga-1:blarglike:356` | 54970f98c9c541a3a04b10af83469334, 206bca558d7b403c8af1fd156df293e4 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `08cc82dd5b8e410a85afcfb6b61c728e` / `gga-1:blarglike:472` | da4b73e79aba4a3a93be2acfcaef767a, 35578cba25d8495799106b5749f4cea8 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6c535b6c9d374718a5a39060bdcc2d4d` / `gga-1:blarglike:476` | 0189fffa3df24a48a48aca7b87081da9, 5f6a423f5c7c418dbf66605068e922cc |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6630cc1a23634278835dcd5026d5daa2` / `gga-1:blarglike:480` | 7aaa66fc15a846448ecf16e3841e95ff, 47cdfb2cabe54d19bec62bd2efe46c92 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b18c7af08ea4445fa99117bcfccf7397` / `gga-1:blarglike:488` | 741736afda534387ab009ab17ec1cfaf, a03e1629a90e4bf1810792553a632996 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `66b3f26b7d9342beb0a77beabc867fd7` / `gga-1:blarglike:500` | 4eb388bacd47422eb19a3facd2932800, 27b94a3a7750484dae7f3c0b69324b36 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `30f98e721be54eda82b5eaa1879b02f7` / `gga-1:blarglike:504` | f3008aeed4984aa28da79e40b351450e, bc8fcca196304c118c7eca550e59bb5d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `10370c2f7be4497890c23f95ba267056` / `gga-1:blarglike:512` | 8cc60575ba544cf9ae2227e427847671, bf4a34e59f9d409cb2b74ce67f5848b5 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `94c5f06d3c2142a795a2920d9e02a8ed` / `gga-1:blarglike:520` | 73dcf546130c48be9d5609686d2cf2b4, 27d479e2fc8a46bba21b7482e5908e6d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2e48d27f1bfa4240aa5b97efdd0f4d93` / `gga-1:blarglike:524` | 5874f1f571c74c838aa5c9be33bdd490, 8268b4e799c747b4bde372a2a4cd32d7 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `78783889fc884ab99903b1f99981d606` / `gga-1:blarglike:532` | b0c0e289cfac45e7a03d43a9b86f3c80, f02e395f125d463f862aeb9a88592fa7 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 5 | trace_explicit_signal | 4708fd54ba9a41f18adabce2993dcba8, c1f1f4ab25a04121af05aa081b9e207b, fb1e426dc0ba40e4b25459930fddf5b8, d3043e9715f447ff90edf967d5e9fe01, 5692ba90bd124492b3f9e24990dc5877 |
| learning_failures | 15 | trace_explicit_signal | 218f3cc5d4ac49208d90fb09e90a0f57, fa92329c27484b37a8b106473316c15e, 3c8f3b540b964e0d9c16742c6cecc6ca, c9e4af5cff234814ab514c65dd735ea1, fe2621df4ae74f7d80f409e75ac59530, 633841a01f1b4caca2440e6fd566b155, e603504e003c4104b163bc9cc759d549, 230cbca6acdf4850be535ca39254bb62 |
| objective_misalignment | 5 | trace_explicit_signal | 4708fd54ba9a41f18adabce2993dcba8, c1f1f4ab25a04121af05aa081b9e207b, fb1e426dc0ba40e4b25459930fddf5b8, d3043e9715f447ff90edf967d5e9fe01, 5692ba90bd124492b3f9e24990dc5877 |
| stale_guidance | 1 | trace_explicit_signal | 7f11f7c6ae0643eba8ac6fabcc5add6b |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=295
- **Tactical LLM:** insufficient_outcome_evidence=264
- **Strategic LLM:** insufficient_outcome_evidence=3, invalid_or_erroneous_recommendation=2

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 1 | 10 | 5 | 5 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=1, registered_indicators_healthy=1 | 103 / 103 | 83 | 16 / 0 | 4 | 15 | 0 / 15 | 0 | action_trial_or_execution_attribution | lifecycle_state_not_applicable:active=27, no_compatible_confirmed_baseline=4, repeat_observation_required=1, unchanged_within_tolerance=83, change_met_confidence_or_repeat_threshold=15, lifecycle_epoch_or_applicability_changed=10, lifecycle_state_not_applicable:success=28, lifecycle_epoch_changed=4, explicit_event_value_seen_without_applicable_absence_baseline=1, lifecycle_state_not_applicable:uncertain=75, reward_has_no_action_execution_or_trial_link=1 | a9cccbd4efdc4f1f93b978b522490925, 1624a7bb0c554f3d96a8b8807f045e15, 4dad67db5c4a48939e23a088e80437ba, ca46e5d108fd40dbacd4a5ccf5565177, 2b331f16fe3d4b56aa7702b2596e98d6, 1774c445844c401db51ee4e642c8fcd3, 9ff95a734ac0405eb166cf352a226a40, d452d56f904449449b31d92c8d6efe10 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 188 | 6 | 76 | available (110) | no_positive_active_gameplay_evidence=106, two_frame_activity_or_title_transition_confirmation_not_reached=106, no_confirmed_post_dispatch_gameplay_input_interval=104, feature_frame_not_fresh_valid_or_same_episode_scene=83, current_terminal_loading_or_overlay_evidence_blocks_active=19 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 170 | 33 | 31 | 96 | 0 | 5 / 106 | 19 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=18; confirmed_execution_not_linked_to_decision=10; not_sampled_within_assessment_budget=83.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261209_0638_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 165ee3a831b248598c182dfeb638985a
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: f8002e7e7f6e4ff29ac75f85753228aa, 1d2d65325d8e4afbb5a752f5409ab9c0, 4edbca65fae24f339392297ed68a0751, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: e856eac0ca2840668246c772863a5630
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 59.0s; refs: a9cccbd4efdc4f1f93b978b522490925, 4dad67db5c4a48939e23a088e80437ba, 2b331f16fe3d4b56aa7702b2596e98d6, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: ca6a4fa55d544acc987066af05764b3e
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 99b19c23ee37457e99e0b59f7c12224a
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; repeated 2 times through 1.8s; refs: caf526c2725940dc88a38c5c9119039d, d2f25b8297724f8c9512802eaa1f8d8d
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7bf9f8afc0d14eb5b79c04b7418ed1bb
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 5a9e5377234c4d708d5c1ca5dbc0d83c, 57d10ecfbc914581b64187e6a3fba38c, 695744a50cb9455db94aa9e599c03cb3, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 8e3d627afa324bc0bb629752df5c51ed, d089436555534982b6a47a5bb0ef1be7, 925b29a04a6f43e582fa6d55f93e7bc6, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ec2f58b8cd8743ca8420afd58ece1035
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0e6946b809354f63bc673b9d0ecc2377
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 767f49955cd248b9aae8f3f37acca83a
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: fb0ca54c4d994b5c9363f4e70ba2fca2
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 04c3d1e6c53d413090ccc3a279fad609
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: c595df1cd6994d66bb3304d998762713
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 724234301a3d4b00835dd96568ac7d39
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: efc8bb8798704f7ea2bbdb6976c890e2
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: a108c8ae1ae445d2a362032bd9e1f574
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: e9374a6096574325b7bee16351b9867e
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5a25610c00524ec79e85d834c55c5902
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 11047ee106cb4cef8da275bb46fe39ea
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 06298d14cfc74c3b93982304c69d13bb, 3031268af66c4b7caf7be33f40e4f23e
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 7912552e6bde46b1a49bed9b2003346a
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 84c8a05c9df84b6ab69acb7b75db971e
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 2800bf2b9851407c82bcab4f7408cb92
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7005e2f4a72e4ed6ade9ec74bc2236b5
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: ffa4f594c8574b3bb54ad97dd9c0dd88, 1e8d02a1b68d4ccda5b9e8e65d1cd852
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 307cebc8812b4be4b933c9e4d0bce4ec
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 12 times through 4.4s; refs: 56bbd5d66e244b1483e145a3c12d6cbc, bf15a0f600844da28cf61916b6e6ddc8, 15b685133e074d47b8ece2d1226e43bc, +9 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: c6d1d1f4fc6d4a449b1f97314f551e9e, 14e3043aaad4499c9df9089e7efaf918
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 526aa5a2997a4858b18ce1b6c5ddb456
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.46, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.46; entities=[]; refs: 2fa3b317a4fe4a73909c3e982ef1cfb9
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: f1f23ae5d9084f6bb7837a09a63a2640
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: e2f4bfd3a0f04d0d9b7154b34f3c2ebb
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.46, position=unknown, entities=4 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.46; entities=[]; refs: 745b45d1ae3044abac46b86e3638c6f4
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: ca4e43301010425c9e698802eb43dbcf, 584f63e15d8240e48db1fd84ea4e5b1c
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: ab36cc7f008345d6b9b55097e32fc963
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 30241e42dbd84f4ba3a3c9eb8631ee5e, 52544ba6cf1742edb0d813379a7ad8a3
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 2a8b2cd6e1cf4261a759422a26250de1
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.31, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.31; entities=[]; refs: c21d2bf5d7214b6f8918af0e5d298886
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: af9e5c13236b4e87bf8c9625a6d031be
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: d6032ea82ba34723939f35dc12c6058a
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.31, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.31; entities=[]; refs: e403362f9ade4b0db2cb7cd228f06d32
- **3.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:60; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.2s; refs: e9285346a129416eb1fafaedaa198f3e, 8e0ce2c33173443bbed35049f0b620a4
- **3.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:60; expected_effect="produce the documented effect of ArrowRight"; refs: 166bcf94fa8b42ca8869a103a46b06d7
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:60; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 8.2s; refs: 0b1576125d2b47088c2fb8f7a065160b, a5ce9361c3404fba9f1e8f69b1dcd6cb, 49381194285d4ec2b5dafaf8921c1774, +24 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: b256cdb7c7b74d0cac53207abea183b4
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.31, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.31; entities=[]; refs: 49a6d4a25d224f07b6f6eecbaf8ab433
- **3.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: bda1802b37644045895fb588fd211338
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 90577b8a04504eb2b23d771f392200ff
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.0; entities=[]; refs: 03e15a4a41ea4f3c81685a5ccc20ccf8
- **3.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:68; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 25 times through 8.2s; refs: b773d8b712854c45bebc2f04ad680517, ae5819f7cdbc4eb182934bccafb49986, 6bbf2b068cbd4ec2af63d8da9ab71d06, +22 trace refs
- **3.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:68; expected_effect="produce the documented effect of ArrowUp"; repeated 11 times through 7.4s; refs: 580aa142219342f6986d4d02d73fd826, 3a42252e65d440e6a04666f8a273080a, d73a0f918cd44388a1fbdfef30ebb8d3, +8 trace refs
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 4d07c30cd1d04ef4802a863921f9bc43
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.0; entities=[]; refs: 2c7c77c4391a479c8075f2a6df8db933
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 938cad648fe8490fb52f56ba914892d8
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.51; entities=[]; refs: b9b13df313da4913984e34a79a305128
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: e49c02a0155d4d919450424e737610b1
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.51, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.51; entities=[]; refs: 8cc0826db0b34cb988decda0b7599960
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 7cbec473c27e430ca9ee79c19e5024f4
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.51; entities=[]; refs: 62bcafc8fae043a88c67f50cb59f3dcb
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: f7e5b64a1e22487585b36d5dd22c28bf
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.51; entities=[]; refs: e05a30bcd72d4a579d9d650d20987812
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: d6ee2bc2ae81496aac86d6189cf26179
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.51; entities=[]; refs: 59b99368471042ca88e56b8845e3f433
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: c37c9daf4d90407983b59942dc2c30c1
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 2ae81b42bde34434902cb68f6ee17644
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.51; entities=[]; refs: c0113212b2cb4a79becef10eb6a1cee6
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 59dc570b3a1e4509bfcd8067ffd3cf52
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.51; entities=[]; refs: 0394aa3b0b014db497545d69946afcdb
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 8bad46a4821b48e6b4fd947de7dd8840
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.51; entities=[]; refs: 56e087b1bd054a9c96fb73ae67737e2b
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 64f2987f035942fbaa9e4d0bb4cbce4a
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.51; entities=[]; refs: 534b2acabeca414b8d7e637a5b6bbba9
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 0d08f921bc9b4891bfa7e4b3be7d97af
- **5.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:108; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.51; entities=[]; refs: 6f6e979ae1d14cdaa7c67bd624570a09
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 1bd73d08a2d64d79a3fd6971498c4051
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: a0cdbf8e2ec2487ab55b9b15a82ce713
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: c84994bacb2949eb9a60e8144dbfe054
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0f2a1b16eb2f44f9afdbf44e09a7b3c8
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: ee06fd8e38ed4aa98ffad86be4a34a08
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: e17465d80f75447cab01fe485b72832e
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: f92e987ed7a04eee973e42f538468c3b
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: d287873953e544e29d8a0263f3473dc8
- **6.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:136; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 72fcc069dd2349a2b769e6141c7f1174
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: d8966d278a0f44be96088e4d51519224
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6da5238556094bc6991795f2a1c9ebba
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: e30628e3ce734a068ed18b6179f187a8
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: edbea34fa4de4ebe985f96a574e15bf3
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: 17d468f258c94c129d649e6698868d75
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 55636bc8af734456a92b4d4e0d4c1a60
- **7.60s | G1/G3** Objective refined: unavailable; obs=gga-1:blarglike:152; reason="verified_lifecycle_transition_completed_entry_objective"; refs: 98a7832599df4f0ea95454e591e686b3
- **7.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:152; expected_effect="produce the documented effect of ArrowUp"; refs: e46f836f66004010a208a2c32147f1cc
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 266c9c1f75ad4dc3aae955268c7ae1c5
- **7.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:152; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d2f84f1f01ae485c84cf438177668be9
- **7.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:156; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 8.2s; refs: 7f65e732027145f1bbcebfe633dc8879, 420ec580516e483699aa3b76da8d0915, 888c3d8759e94fa4bd47a79bbb4e9108
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: cb858db7e59145b18e38048f7486dc3b
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 1b8cce84227140859f0cb343378f5ab1
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2aa10b2a06db4daaab42f0042277a3dd
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.2s; refs: cc1b1916496348bbbccb6b8d360de1d4, 2850570686714e0d998cb6e66c9f055d
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 45a110372b844586b07197ccaced28ab
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d97d4011337b43caa2731e83b20a11d6
- **8.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 28 times through 13.8s; refs: 94f86519452846d7a1b21589b5d32c0f, c8c78ba1c11c410ab3c5a978db426a69, 751701243ded4619b2a6d4694a537051, +25 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: 95f6e14934cc44a785269502bca8f5a1
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 13.8s; refs: 94340674a1b84d2ca3e6c30b59ed1445, 1f3ff283d8d8427ea49b39dac3f6a86d, 6f46f7b6d3194e5bb0fbb46d94ab824a, +25 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 6b9061a241e149239acaca6970e3d208
- **8.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 4c92a82bf2934ec7895789c4621306fc
- **8.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:172; expected_effect="produce the documented effect of ArrowLeft"; repeated 27 times through 13.8s; refs: 08233064042643c8a6e8f86db2faa0e7, 60d1f39d05ba4851b24b628a8e19b0dc, 9918394212b2461a9df449ad29739ff4, +24 trace refs
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: ec43d4bcb0444eee96aa06f1ff001b34
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 03ea4cd5a4cd4830a1ffff3269db3292
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 22d39a145dc74f12922f9855c448bf44
- **8.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f510fba0c92642eaa01c8fd25ec8e305
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 0379bc405c6f4f08a5dbac09aa064aa3
- **9.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e4e14b64afee41d4957521696dd25e53
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: dc2b1b46658d4cd7a6fc76841aa17bf2
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: af48f451e7f14c5d9dbf3242df39c920
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 2eab3a7971e74ea1a5eccc006275ad65
- **9.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3ec787d677354efc937d5319534065f1
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 798c9e0ef08d4adeb28528907f08a659
- **9.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:192; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 979fbbf087004e58b852a7280b49b089
- **9.70s | G1/G3** Objective refined: {'primary': {'text': 'Gather nutrients from flowers and batteries, then descend the stairs before the battery runs out; score is floor number × nutrients gathered.', 'source': 'doc; obs=gga-1:blarglike:8; reason="The public instructions establish the run objective; the screenshot is at the start prompt, so beginning is the immedia; refs: 815b5ead1c9644019812b1935d642322
- **9.70s | G1** Objective validated: Gather nutrients from flowers and batteries, then descend the stairs before the battery runs out; score is floor number × nutrients gathered.; obs=gga-1:blarglike:8; refs: fb1965454f744a94bce2bbc7fd80814f
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 3c30e315a0e84b6ebc3ffffd207c5405
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 10d2b1bb648e4f48adb7137e353502e0
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: ac31df4b69ed452f950e96fd245cb62f
- **10.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:204; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ce78ef05f5534ae3866e33caff678642
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 5ee7d3044b044b1990719576d80f9dc0
- **10.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:208; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4d9eceec57d74c09b0dc5f4d0f0452ef
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: b52307123ca7437fa194559274745dad
- **10.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8a73cfae014b443e97a0d2b86572b50c
- **10.79s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 256 times through 79.76544479897711s; refs: 3ad290c88abd4cb480227469911f4efe, 0e530728b0544324a5067be66d42f336, 2afd628dbeb14d4a847b70d63ad43a6d, +253 trace refs
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: a1f8c2f9311a41bbb3309931ed06295a
- **10.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9d398ba36cfc4a9188d8f588981149ab
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: c727b2f081e446bbb4a0144a934c1bdd
- **11.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:220; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a8f7dca59f7a40d9a16ebe26da0b9c58
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: d53c3be7f0d544659734e893aef5971f
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 568676784fe44a989565170a74641243
- **11.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:228; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: be0f9e5a313d42e5bb15a5abed102cf1
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: ecb75fb260494063a1947d6a8f0369b8
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ec17829d4bba4364b3a2ae2be1b0e775
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 9f4fc677d5b5474cbedb62633a6a59a5
- **11.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e1d0bf17b3bb44abb800f8dbc68d2810
- **12.00s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:240; repeated 7 times through 55.4s; refs: e52825de4f654c81b398d15cb19e75bf, 254c30ba8d3b4cb1beeb93c162211929, 87b685543a934a838e1887ff98e83015, +4 trace refs
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: 2e3c6611509640f598df772597c23c96
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: af1c365220af4ddb83f4fa49d89b1ad7
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 69af6400ae874b519cad4b8e5c98dd7f
- **12.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:244; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4d7e12c6febe40b7a233cca1cbf0ae36
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: c4538c8b50864fbfb989c32da7d45451
- **12.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7c18987a81fb49a788e4083f0ec43929
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: b81ab275a6db4fa29e79494f7eb9b511
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1eccc45733b547c0b431d7f8da3daac4
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: a7f99fc4c3344f4a9e6f8c79612f92ec
- **12.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 071814136f8f4bea9e416e4f1a070823
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 9221939275e24215815749c7ecff443e
- **13.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 547c92ee5ba64acf8c7914552c9bb98c
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 34af15dbf9c1461ca19de8f714103757
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 1f3eff4866294053a58097b0d0c79df2
- **13.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7a9028aaeff145289c34660836bf2274
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: 6d23dc0691904e48a7566f34c627aded
- **13.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c9663853f9f24764826e712bca835047
- **13.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:276; refs: f7328595ec0f496ab2a8b8dcaea551c1
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 1a34c41af65c4dbe8b51d961e8ba21f1
- **14.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:280; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 12 times through 16.2s; refs: 608974c1dd9a44ff8d7e56292c79afb7, 5652086a6f3a47dc8b18965bea0d7ad2, dbffd62642634ae8aa916d94ba9dcb64, +9 trace refs
- **14.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:280; expected_effect="produce the documented effect of ArrowLeft"; refs: 22b1e8bea5df438bb5ea7211d7354706
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 635e4b75bc28405f8d1194ba0c978e5a
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 8e1b0a6f1c2d4f019b0c176d41d5b5fa
- **14.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 115aebf190d64d68962f022463360bed
- **14.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:284; expected_effect="produce the documented effect of ArrowDown"; repeated 12 times through 16.4s; refs: 9096c621169c42df801238e739853d9c, af75f5fcb1ed4d97b5af3bfc1f4fce20, b4164413883f495cb5dfe4c6aa20cabd, +9 trace refs
- **14.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:284; state="success"; refs: 10d239b951bb4ca7b0d21048e9364904
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: ff788cfb4c8e4f1b9aa403f0955e088a
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 70e4f06792054b0992d6ca3a82315a12
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b97fcf86bc6141ce9b3419d66d3a33b2
- **14.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: c9cd787f9a45481d9c8dd180c9e23e97
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: fc8b9b5b049c41b58edf639eed46d1ea
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:288; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.2s; refs: d2fc76da8c384c5ead985cbfbf43d28a, 6625483b32b1449fa4255a333c017829, f30c2dedb4b54352b0949672b74caa3b, +2 trace refs
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: af7817346c104a49aa90138851f41743
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 102a040daca842c8a079ec3c47a5dc95
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: 366cd61ab25348be921144c75154146b
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 83aec3312b784236a7f8b7c0475a658f
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; refs: 99037fb8b3924002a0c595ff83002959
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 70f331dd56514cf09ce8072e6b538227
- **14.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c20f602743dc40538cf993d1b090476e
- **15.00s | G2** Lifecycle success; obs=gga-1:blarglike:300; state="success"; refs: 3b811a9ab2e24074b1e88809292221b7
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 478b9daa09cb4c00b76b6efdde49f453
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d11b7c03b4ff4f7daf345ead25f16423
- **15.20s | G2** Lifecycle success; obs=gga-1:blarglike:304; state="success"; refs: d996c86c3adb466c8439156d8cd4da39
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 25b0d406258443e6a7c02ccae0fa06b0
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4990fcc87cf44df1847099a584033585
- **15.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 839b7e5714254caeb2fe84ef63191a8f
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:308; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 16.2s; refs: 3d136e8669bf4f9e9041dc61364e0780, 7feaf58ea1784e32bddfd6e85bea9aa9, 10f4869c6e014156a52633fd376a9a63, +2 trace refs
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 4f4fbf77f1894351a85241b4f45a0401
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 30145f52f84a41f7a8cb726922ee8cc7
- **15.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: d5042f1f3bba44e58afd119bbb459ee9
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: c5901ac1517f40f1ab768af78983b863
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 4198378629a842e499b2614fbc29e903
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0be8d93e01e844ecb7ed14e236df753c
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 29c06bf5ceae4109aa0c8252cb15252e
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 9039798135c544e993ab40d5a95dba64
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 733f5613a2764a68bb073042e05b3ff7
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: b335dc28b37b42d69a0c0bfd556c56ba
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: 1104df70893c409e9604806510419875
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 9809d1eb0c4e4a40aa05b1c5df5078f5
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: 2de12b44ef3142ce9845fff165fdfe86
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: aeaecdc3eb3c41dd94f82292988d1133
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 6fc1e83e9f05447482965b8d8025f1ae
- **16.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:328; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 17.4s; refs: e1c0836b9ebc4d73b133da5246b2eccb, dd739bd2d3d940549bf6268e8700a95a, 8484ffcee0d447c0961d05658c986256, +3 trace refs
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; refs: 1c921eeec7b74c9fae0954a35344cda9
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:328; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 17.4s; refs: f4a13cbca13941b7a23b7a8184ed0b35, e6608ef550ab4dcf9f4d829d9562400f, 154a290a77b74ddc8d541bf4e70f5c3e, +3 trace refs
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 69d0374d83c748b882228a2fcc1e9a61
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 50a893593f5648aa8a77d79ae31302bd
- **16.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: a43c03498dfc4069bbd8da89ff9a1fb0
- **16.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:332; expected_effect="produce the documented effect of ArrowRight"; repeated 6 times through 17.6s; refs: 39f94a83bb4246e388176892bd2e7a62, 9d861709ae5a43eb82690962d31cfb2e, 778ef33d77f843459925b14ff99ed1f5, +3 trace refs
- **16.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:332; state="uncertain"; repeated 9 times through 18.2s; refs: 2e1136fca0a7456d97d3a0858e28a2a7, 147a80be037244de82751f6c508fb2c5, 272f949d9a464112aae51e3021e8cd05, +6 trace refs
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: eca0e50981ac4d6a8d98968aca7d49a2
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c5d164dfc4b64d408e450c6eb4483dfa
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 942c08eff87048f4814bed6714b3d341
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4469, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4469"; player_identity_confidence=0.54; entities=[]; refs: 08716dad9f0c476aa071d88f873b596e
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: db6fcbbb9c1e42e19fce76db1a51b7a1
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.48; entities=[]; refs: 800dfaf46fb24c2485479a4a3e2f1ee1
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 0deda72f5581469ba025746b08e96bf6
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.48; entities=[]; refs: 5acf0267ccac4711b1d002e6a80e7819
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 7002124ed6914c69a6ffed281562f583
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.45; entities=[]; refs: 3f03f06d7c534ea7ab650c54bd1b9971
- **17.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:352; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: ef3c9561e2b3427f877cb149c0b604d5
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:352; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 22.0s; refs: ee863c38ad0e4d25aa61492513939edd, 92f27b9579574ac58592ba8e0aeca9fc, 01055a967b0a4ef38bba4ebb47d05225, +20 trace refs
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: f04b41f635bb4fee9d40fcb44b49624f
- **17.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.45; entities=[]; refs: 9f0e7179f6604a18a3b3646d97b4a7ae
- **17.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: b70bca62481542fcb097698cb8550bed
- **17.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:356; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 21cedaaad41541e38f4333efef69742b
- **17.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:356; expected_effect="produce the documented effect of ArrowDown"; repeated 22 times through 22.0s; refs: 015818b3d8884cfea527fb4122748317, b95a342729a04e618f533a437c977a1c, f642aa691f3142cea15029e3589bb233, +19 trace refs
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: a363d76d11f3499e927c3c187d905b26
- **17.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:726, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_track_id="cpu-provisional:gga-1:blarglike:726"; player_identity_confidence=0.45; entities=[]; refs: 8d3280817f014e0caa201a6c5ac9d673
- **18.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:360; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 21 times through 22.0s; refs: 78c0021c261f4f81bd328259b91fe7d6, e7a8e6faf45a4f5a90efa81d84ee8fb9, f88b9035fa7b4e80ac9da3546d4ae154, +18 trace refs
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: ac26a6e403534ddaaff11f5bfc7c2fdf
- **18.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4457, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:360; player_track_id="cpu-provisional:gga-1:blarglike:4457"; player_identity_confidence=0.53; entities=[]; refs: 1d98cc963bc5443a9ae68c39eed6a8cc
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: c80c581875a24ed3a2adc534fa14ecf8
- **18.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4457, identity=0.53, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:364; player_track_id="cpu-provisional:gga-1:blarglike:4457"; player_identity_confidence=0.53; entities=[]; refs: a25edf182d0e443699d9167b3693e0f4
- **18.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:368; state="active"; refs: c1610b224c5c413e9e37bedb9fba24ba
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 67b46c361fe441df86236bbf77d5118d
- **18.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4457, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:368; player_track_id="cpu-provisional:gga-1:blarglike:4457"; player_identity_confidence=0.53; entities=[]; refs: cda485a53f404bef96d6ed8d81bf1105
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 5a5ccac40fd34c50bb2b50461968edbf
- **18.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4457, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:372; player_track_id="cpu-provisional:gga-1:blarglike:4457"; player_identity_confidence=0.53; entities=[]; refs: 67fd41ad26764f99b26188fe5da84097
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: cbe7de12e4d846e08aaa7144eb647a66
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 8d50d739b8324c43bb8bd22694ba72f3
- **19.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4457, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_track_id="cpu-provisional:gga-1:blarglike:4457"; player_identity_confidence=0.53; entities=[]; refs: fa04c69ab30244ffbafb0600923f5b24
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 41d0380fe162492b8056901502b52b38
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: cff1a50dfa91498e891ac60cf11a063b
- **19.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4457, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_track_id="cpu-provisional:gga-1:blarglike:4457"; player_identity_confidence=0.53; entities=[]; refs: 810fc82eb700441d9e0b43ba3bf800aa
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 0dd5dc88cf8d4a62845de24d74e1748e
- **19.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4457, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:392; player_track_id="cpu-provisional:gga-1:blarglike:4457"; player_identity_confidence=0.53; entities=[]; refs: 058628b9e0d546c7978f9446f0fea289
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 54f2a2ce7206450b92c7692d56e2a7b3
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 1a01ab3462a5492e995c7cf3bae358bc
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: 4197ae9e29db47729490ae2c434744e5
- **20.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4457, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:404; player_track_id="cpu-provisional:gga-1:blarglike:4457"; player_identity_confidence=0.53; entities=[]; refs: ac47ff247cda4adba27e5dbd9ef03896
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 852f26ae6fae46d5a0233c83fc8254eb
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a62b1ecb932a4709b984995ff1ffe4f0
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 13f1c0719a244960bc7fe6fc2bd0d4f1
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 039751c604b34fe4b74ca8deb85906e7
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: 641d7cb149b74680abfa634a3bad2afa
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ac8106fb2a39447f90660310984985cc
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: bb0b87c29d9e442a854eb55bfb58fabe
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a09672fdfe314187b25162049fb6820c
- **21.02s | G6** Learning update: action_sequence; obs=gga-1:blarglike:324; outcome="repeated_stagnation"; repeated 4 times through 71.69179000996519s; refs: 78d32a1aa2294cdf943edf19aa08441d, cea298d021584dc380bd3964f43be979, 99f2632956474d51b2fa462088330069, +1 trace refs
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: b8e3a5e0f6f848deb2af581a1173a251
- **21.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:424; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0055e7b76d9d41c1b8109ae883f4b0b9
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: c05893c668d44c3b9e4e2b166132e338
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 226f5237aba944179b31c7d779892554
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: aed39a301fec4e0795a2aaa877bd465b
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6bbc0adf91814711a7f5b4161a05cae4
- **22.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:440; repeated 2 times through 23.8s; refs: 9e348fec8c77408aa2bb4bfbec273da7, 0281f01476e2467bbf640c68ad7dd6c0
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 90b4dbe0adf94b9eae01a28da0bb3df0
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6601f621fd644c569672c47cd6f9b485
- **22.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:444; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 7 times through 23.4s; refs: 31655e34f3104d58baa77f5b301aa1b9, eb870982c61e46ad9c21b1a8b04ae387, 850352b1135a4ed59563b1ca475f5c16, +4 trace refs
- **22.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:444; expected_effect="produce the documented effect of ArrowDown"; refs: 31db63523a1b4ad5aeebb4a8216f9a19
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:444; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 26.6s; refs: f2379abd8bdb4950b24067c79d7d965a, 822ab92e99524aaa80c8bf7c21fff8c6, bde5b2fe4d0e46bd9a92377aacd74695, +18 trace refs
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: cd1eca94ae144d428797f8829825a351
- **22.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:444; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e3829e3707eb4a478552810b67a74529
- **22.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: b5b0ac9921dc448993b11af1e9ee627c
- **22.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:448; expected_effect="produce the documented effect of ArrowRight"; repeated 4 times through 23.0s; refs: 0344fbfe6a964ff2b0f1a4cc2942ae05, a526694923a34117b842a61c6d1e5722, ed5403e3db0d4a32aecfb2d73dde39bb, +1 trace refs
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: 6a3bfb2430fe4515b59dd90113d4992f
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 97188799903d46cd87a25096a25ca5b4
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: e66701b0051d4761b7fc74b423887213
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3a5087c24e9741c09d503114559712d7
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: f0a5278663fe4eecbb25f198460bc9cf
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 860ef8fab69343d181b79b65cfbd9206
- **22.82s | G3** Tactical recommendation selected; obs=gga-1:blarglike:352; changed_cpu_decision=false; visual=unclear; refs: 4b4b1dbedf7b44f9a3b008f6ff7cfbaa
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: 76bbc4ad0d864de3b8bd8f94e15255db
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0443e1b7409e4c8e8bda86283ade2e40
- **23.08s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:356; repeated 25 times through 66.87896551995073s; refs: 05400f3eaa4e4bcbbffd51c4b9b82505, ecd921044493457ebed20837dd2e7c25, ae7c5ca0f10641268377c1a1824c8499, +22 trace refs
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowRight"; refs: ab789db18bba4c6ca6354e7b2a03c11d
- **23.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:464; refs: e0c4af13fcda4a27b6df6735b21a3abc
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1ef3f4fdbf104ebf8fb87661d4b0011a
- **23.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:468; refs: 6b2772a7cd2642cfa5220cd7f880cd2f
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4aabd7245b9d47578c7193bb60e3a9db
- **23.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:472; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 24.6s; refs: 8ca07410c17c4050acdc4b582f5135f6, c1dd43e625a34cfb902c9c148c3dec22, 73f021b14dfc46f8a66bad2b75c6d646, +3 trace refs
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowRight"; repeated 8 times through 26.8s; refs: aeca88e7e38642d0b7c2d1cd43015da6, 5b1963a6d1a94509a73a4465e7e113f3, 60294b6ebd5b4140b1913d7e714d793c, +5 trace refs
- **23.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:472; refs: 42ff6af34e764fa98b18ad5c68fbb1a0
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6d31347fe9344a15bc993b38d21037b4
- **23.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:476; refs: 3be726f2c7d04990bee52543e872a482
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dd248fb45a434010a962bb54a5694805
- **24.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:480; refs: fa6b2640b3204858b9e35e122ff9a1e0
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 221d6c10bea04b93a0b155e2c6a5f4bc
- **24.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:484; refs: 3e1a67aa167a402ca7bc6bf81a56702d
- **24.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:488; refs: eb689f5d01c94fc3a76bd29075fc0eff
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ca5b1c90ecce4033b31084d6251a2b52
- **24.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:492; refs: bef3280b1c334ae5879fd2c72399c3f2
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fbf279d2e37b4670ad057581a4142879
- **24.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:496; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 25.0s; refs: 2d618725ea1241e68f54a450e935aec3, 2e73fb03a31040b281245874193067a4
- **24.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:496; refs: 35bae760faf4439cb2f643f04501d498
- **25.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:500; refs: b076ad8fc84646ac9acac4a7469088ca
- **25.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:504; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 25.4s; refs: 8d5982868b874cd182a6e69acf12e716, 42abbd05ac954a5598cca141f095c8fa
- **25.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:504; refs: 9fecc47d553e416ba41648cd9c1cc897
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4cc8c0af194547c9af397b07885fef8a
- **25.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:508; refs: ec53c2361ffc495691a82362f3cdf467
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3f83b27ebf1c4deb92e2ee1d0801bc66
- **25.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:512; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 26.2s; refs: 6342600deb3e4a0aba76744ea0c1b460, 5b1a66412b324f819b2e23b35788c5a6, 4bb7b6db600e493fb9c2cdc8b64223c4
- **25.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:512; refs: 8151365016e24485b963d5cd405a7619
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 278ffe2d3bba4d4dac0bf6ace8aa8054
- **26.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:520; refs: 188ae48b324144d4bea6816abd5888ad
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 12c245d9825c48fab77b740fd43c6605
- **26.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:524; refs: 8c635b467dc6485d9d92645f5ad1a55d
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9bb61a0db79c4e1f8a3a35e9c7e0b2b2
- **26.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:528; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 26.6s; refs: 3f6389782f1b432f8391066a5e4ed549, 7ca294936bb446db9cde4de070f77f8d
- **26.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:528; refs: 561f07413a884edaae4ce5eebfb30729
- **26.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0d439933d71146bc9c7a6f5d649e062e
- **26.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:532; refs: ed7b243293cf4e08909e13ea0b95f14c
- **26.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:532; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: 2f546fa8f0924be4a73dafdf354dfed5
- **26.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:536; behavior="follow target:orange battery:primary:entity:1e675e5a64:orange battery:2"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:1e675e5a64:orange_battery:2"; visual=inappropriate; refs: c7e534cd251a4c2c88965d5af87c796c
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=inappropriate; refs: f450c4aa91554a608475d106e44212e7
- **26.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.87, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:536; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: ca27a195eed949769fae2dd53d3d6384
- **27.00s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; refs: 1a3018412ea34071b52e0d7c9278e206
- **27.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e73b05279f5241029d644dcc1421a43f
- **27.00s | G3** CPU selected press_keys; obs=gga-1:blarglike:540; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; expected_effect="advance the active objective"; visual=unclear; refs: b7681aa747af404eaaede0d3fb1ab2d7
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 18f7edfdc76840e6ae00d94677b02950
- **27.00s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:536; refs: 3df1d7db425e43ff9bb0af73131f4ed6
- **27.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:540; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: e080cfcf8e564d9ebc597ae893f8a688
- **27.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 74b3f0ef554a4d09b861a4e9f8436af5
- **27.20s | G3** CPU selected wait; obs=gga-1:blarglike:544; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:3"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:3"; visual=unclear; refs: b8d4c83af815461dafe67691617da3ff
- **27.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:544; expected_effect="follow target:orange battery:primary:entity:1e675e5a64:orange battery:2"; refs: 7dbbb959de704f7587762cd5f57281f3
- **27.20s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:540; refs: 08e95a1cb3854bc8871d5261b73a142b
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:544; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 92a0d55777c64a3d85141719e55a5429
- **27.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:544; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 75b9c0833bfe40c19d12adeac880e5b8
- **27.40s | G3** CPU selected press_keys; obs=gga-1:blarglike:548; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; expected_effect="advance the active objective"; visual=inappropriate; repeated 2 times through 27.6s; refs: 693163a2e1874f58a2671dd2282780b1, 36e8189c18ad439f93dd61413af1bd28
- **27.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:548; expected_effect="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:3"; refs: 6e656cbe652d436597c8971bd8afe876
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=inappropriate; refs: da83d9ca40f14f8a88fe4ccb5ed22a71
- **27.40s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:544; refs: a0eeaa41d03c4a6d898cb1a9f64312f1
- **27.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:548; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: a90c9c93aa084424bc975a3373010a1e
- **27.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dec27fe38951446f9c39a17925ec094e
- **27.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:552; refs: b2c470e2e4ec4d659d75a9f57f0b84a9
- **27.60s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:548; refs: b035c3cb6c7445e69e224e6086e7660f
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 82c6c4a49e85484fbdc657bec7df5727
- **27.60s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:552; refs: f079d27c4aa145ebb4e260c57ff6102e
- **27.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38f35724da4d4c9d878dc1837f34a722
- **27.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:556; behavior="follow target:orange battery:primary:entity:1e675e5a64:orange battery:3"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:1e675e5a64:orange_battery:3"; visual=unclear; repeated 2 times through 28.0s; refs: a69e593333054dec8784fabce4a8466f, 7b7907dc62af4bafacfefe8b1619920c
- **27.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:556; expected_effect="follow path:region:primary:general"; refs: 53e141f58fd143d9aa5881f211eb2f6d
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowDown"]}, {"buttons": [], "duration; visual=unclear; refs: fd06d900917b42b38d72c0c4030df91d
- **27.80s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:556; refs: b61c2fdbeb904bc8b981099d9101459e
- **28.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 143c68d6b88743dd83361002bf180181
- **28.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:560; state="success"; refs: ed7183b0e3284f19b7b2f8277e309bab
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:560; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: afef96c2fe954c00bb4d549ce86fb97c
- **28.00s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:560; refs: 43506db5d5024f268c08753172745e7f
- **28.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: aeb8c2d84a704760b2c454e20583ce5f
- **28.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bbcbbe0679444c528ad5e3207870930e
- **28.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:564; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 4a976d1b957441f2873dfe1d392b366b
- **28.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:564; expected_effect="follow target:orange battery:primary:entity:1e675e5a64:orange battery:3"; refs: 0f66ae3f770e49d284a6430d1afa14fa
- **28.20s | G2** Lifecycle success; obs=gga-1:blarglike:564; state="success"; refs: 4f56785c3404431cb1437ea7de6bdb09
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:564; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 29.0s; refs: a283c322b2d942119ad921cf05f80eff, 98c7d6c7071440929539cdd8b0ebb31a, a8c1c8f2d7554ef781cb4e8dfc2d7646, +2 trace refs
- **28.20s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:564; refs: f8bfad7e7f754f68930d7623388e5cc0
- **28.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: c0e3e51069db4dae99fe06f0b93f4ae0
- **28.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:568; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 3 times through 28.8s; refs: 6fd066c2cb564e21b95555d077c1e7a6, acd79965cabc43af9f517fd401e58255, f6389cb30ff8484eb97129a717fad7b5
- **28.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:568; expected_effect="produce the documented effect of ArrowLeft"; repeated 23 times through 32.8s; refs: 9744155c91bb4ea68bd3584b4ba1dc2a, 41afb1bf712343519885fdb6451128f3, a2341495bedb4a32856198629b7c8df5, +20 trace refs
- **28.40s | G2** Lifecycle success; obs=gga-1:blarglike:568; state="success"; refs: f20878588d794dc5931f6644b5e9c839
- **28.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:568; refs: e956a4cdcf0f4e38863ec644bb3a9149
- **28.60s | G2** Lifecycle success; obs=gga-1:blarglike:572; state="success"; refs: 16e07ccace5449c88c8f8b421737ff0e
- **28.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:572; refs: cd1813c36da54f9c9ee942e7f7eb4b1f
- **28.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: ec676fefe2f64728ad3c8f62e56866c1
- **28.80s | G2** Lifecycle success; obs=gga-1:blarglike:576; state="success"; refs: b66485520df8448ab87d3d3f517c6518
- **28.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:576; refs: 13c764f952d3438084393012e548865c
- **28.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: ca96a7b9fa664c42b04b5756e9430490
- **29.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:580; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 19 times through 32.6s; refs: 3a4129136b894b22919bc6de1e7d4213, 9e3c1dafe7314b3887bcf7d8f0dca5a4, 4c4aa4e1bcdd4fc983b5b2e75db4ac47, +16 trace refs
- **29.00s | G2** Lifecycle success; obs=gga-1:blarglike:580; state="success"; refs: 13a8784e65694e5a8bad063fdcb4998f
- **29.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:580; refs: 4a2f6aae7bb04e38a7bd429a45b41148
- **29.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: d70c572061774b599b6dd8cbb15516de
- **29.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:584; state="uncertain"; refs: 1353f63dc7e147328c68de2ea288af9f
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:584; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 32.6s; refs: 072e31492ef541b788fff6363a70f712, ebc04d9ded21406293e0b84656cda0ae, d4aadff63f134b47ac64647a14591d4b, +15 trace refs
- **29.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:584; refs: 82c19053b1f341ada8e7bf2f6a306c7e
- **29.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:584; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: f9b99524e2804547b89acb73ce48c698
- **29.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: ddfee54e69f0464fb57bc08a2eb68898
- **29.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:588; state="uncertain"; refs: a6364dc0fe0546f59037c9c367700c4a
- **29.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:588; refs: 3e9b1054229f4fc7b2849def0820d640
- **29.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=64 (+54 provisional); obs=gga-1:blarglike:588; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 9cc7690b2e4248489e901eccdc0e8740
- **29.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:592; state="uncertain"; refs: b5e016986fb048f89a300cca1546198f
- **29.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:592; refs: 2ecbd231468246318d8889effc45308d
- **29.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=55 (+3 provisional); obs=gga-1:blarglike:592; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 0525934dbcde4562bd5856628c0374e4
- **29.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:596; state="uncertain"; refs: 6cab45181ef34b3c8efef21daeb39693
- **29.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:596; refs: 21b257c5e0134a82ba3b53fb026a2399
- **29.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:596; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 02184403fecf47be8735ec944d7a6594
- **30.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:600; state="uncertain"; refs: 9e34355dae4143e9ab82ea74ddf2df75
- **30.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:600; refs: 3ff4980852f94fa0ba47d1a3c3a2f0bf
- **30.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:600; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: faa555ed115a45bb968801d2900f715f
- **30.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:604; state="uncertain"; refs: baf48c09efd1490ea6b86b6a556c13f5
- **30.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:604; refs: 041df2ed00074c2bb4e21fc595aa2ad8
- **30.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 702b0d27a3264e1584a81dafca426fa4
- **30.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:608; state="uncertain"; repeated 10 times through 32.2s; refs: 148a92a295c04e39b44ccf7b49b12371, 465ea2c1d9754577a7cd7195ab23b221, 5ee7d8d86fa84de1aa12b8b7b1295acf, +7 trace refs
- **30.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:608; refs: 82d977ddc6a445aa87a8dca2c83298e2
- **30.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: de67ee3a8773433d80907da0ea15a5a6
- **30.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:612; refs: f79fd1b472d04540826af683548645da
- **30.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 2ccb16227d09496f913ebdf20bcf1453
- **30.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:616; refs: e1a8bdb10b7f4aacac0eec8fef3f78b0
- **30.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 967e6919b1da4f3981f14906e86ec4ba
- **31.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:620; refs: bf82903e2a4a4fc78fcf1acdd45ebe6e
- **31.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 058e19f3bfb84a5dae8f95e26459fca8
- **31.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:624; refs: 4a5f94b8847c474e9136b16cf4a04a11
- **31.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 732f7e7ece094bb3b44473ac4c776802
- **31.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:628; refs: 7a4b0781798c4aadae5f034c9f5d04bd
- **31.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:628; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 58c86168d68a4206b4cc27bd1f91106e
- **31.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:632; refs: a72c2a41e1f549f08748bc747e5b1b53
- **31.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:632; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: bbff57b6515546a7b3292a2ca24e919d
- **31.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:636; refs: 15bd50cdf56c401c892e4ca68c4de795
- **31.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:636; player_track_id="entity:52a8d955bb:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: ccf7edc68e2b4724bbaf86d3bcf4aba5
- **32.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:640; refs: c3b49b14329d443fa624b7a7ed980696
- **32.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:640; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 74231e6fc21841a095097ffa799bfddf
- **32.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:644; refs: 911a0072d2ce4f58825be5387b65da64
- **32.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:644; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 8e78b4ab0eeb45d1b622b599252dd178
- **32.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:648; state="active"; refs: 72cbffaac718497ea38ef1166eaeaea7
- **32.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:648; refs: 066261932d4c4ec290c2025d9f351a22
- **32.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:648; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 167fcae1b1e444e592b5ea7a439ed4b8
- **32.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:652; refs: 405fb290ca91447baebf2c6285613e8d
- **32.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:652; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: e0261d111395448d9756a3d53bbf4b21
- **32.80s | G3** CPU selected wait; obs=gga-1:blarglike:656; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:5"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:5"; visual=unclear; refs: 3838583c05df4b53a559f2993301d5cb
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:656; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 5 times through 33.6s; refs: def10ab72aaf416eadf48dbfbbd64100, 1cced2c22fa34bbbb57430ae359f0fb9, eadd779f987748148e50ee559267876e, +2 trace refs
- **32.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:656; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: f05486c359cd4a5bb4d47b35965e4fcb
- **33.00s | G3** CPU selected wait; obs=gga-1:blarglike:660; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:5"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:5"; visual=unclear; refs: 74655da9202d4e998f8368e44eb13c57
- **33.00s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:656; refs: 81db5daee294493e9ad523bff09d0bd0
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=71; refs: 6965afcf03ff4395aaf4744612300642
- **33.20s | G3** CPU selected wait; obs=gga-1:blarglike:664; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:1"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:1"; visual=unclear; refs: ec69740c8d494819b3a5ebd4655af573
- **33.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:664; expected_effect="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:5"; refs: 90462c8249044f019ac4fc604d1fab19
- **33.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:660; refs: b488c642b0fb46a99f214a1b6e4184c1
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 718952f14ed54d6db9b060a8341208f6
- **33.40s | G3** CPU selected wait; obs=gga-1:blarglike:668; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:1"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:1"; visual=unclear; refs: c72911295ba64ec7b8b92927a309db49
- **33.40s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:664; refs: bd37fe0f1214407c82c77d3d9d0c22e7
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=71; refs: 9b9b4cab69fa48b693d757a15f454c7c
- **33.60s | G3** CPU selected wait; obs=gga-1:blarglike:672; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:4"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:4"; visual=unclear; refs: 6d448a8010144937a418a033f673dd08
- **33.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:672; expected_effect="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:1"; refs: 8cff627469284338a0cf2d2c6bfccec6
- **33.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:668; refs: 1ad433a67bb34974b4809208b48b9454
- **33.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:672; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: f8e8054ddf12481981226466f6b525d0
- **33.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:676; behavior="follow target:orange battery:primary:entity:1e675e5a64:orange battery:1"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:1e675e5a64:orange_battery:1"; visual=unclear; refs: c5d8fb4ee88443588afae25d2fd1fb8b
- **33.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:676; expected_effect="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:4"; refs: 3af65e9bb70e4f04992293ade0d9b369
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 52194be903da4275b19ae70a70eff085
- **33.80s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:672; refs: e6b8e317329145f2a84ef2687bbbd883
- **34.00s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; refs: 0cbde659f054457eb4560d18648ba390
- **34.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b2380cba1ac045c1be9afe5d75e604e6
- **34.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:680; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 34.2s; refs: fc626aba172c4cea8c26df2fa216a367, c862f9ad427a417ba883f8709dff3131
- **34.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:680; expected_effect="follow target:orange battery:primary:entity:1e675e5a64:orange battery:1"; refs: 24e829f154cc42e49f75c04b77f0e864
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:680; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 969db803769248b5ab49b5dee7680466
- **34.00s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:676; refs: bcb9ca742d264e6094865404c9296852
- **34.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:680; refs: a5e985a60940471c89fb1b2d4aa1d19a
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 5e5480c8168848bfa208bf721fb74e79
- **34.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: fcec180d12814077ae41c5a6aef362fd
- **34.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4b52b7b3f8c34f388df077c1b41fa580
- **34.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:684; refs: 691f1a7b6709483a922514862b2aba85
- **34.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2dae2e0af7944bb2afa8d572fd9fe5d9
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=71; refs: 93ee89cd0f694217bd4f4ec87ef3a8ef
- **34.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac1be37de333482088c8102a71853137
- **34.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:688; behavior="evade tracked threat"; action={"_entity_semantic_role": "threat", "_entity_track_id": "entity:9e24542afe:pink_drone:1", "_entity_type": "pink_drone", ; target_id="entity:9e24542afe:pink_drone:1"; visual=unclear; refs: 1bccb6f49d1b4eb5935825c97ae75a6b
- **34.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:688; expected_effect="produce the documented effect of ArrowUp"; refs: fb406caa63784d87a6c9b17452de215b
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:688; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 363de5a3961446b7a6a1c6dde9a6ad87
- **34.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:684; refs: c6ee21a7a80e4139af04276bf6772a68
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: da1384f0074f4f3caadcd9c65af0a5b2
- **34.60s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "threat", "_entity_track_id": "entity:9e24542afe:pink_drone:1", "_entity_type": "pink_drone", ; refs: 3ae95a5706db4259b5fdd01bb865d9aa
- **34.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fb4214b32c6e456a8244986816cf4b2c
- **34.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:692; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 14 times through 37.2s; refs: 9f071371b395477bb8b81126f9ea862f, 6e4b573cd5d34024a5c75b6ee5f945f2, dcba742fba5d491096afbc09bd88fccd, +11 trace refs
- **34.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:692; expected_effect="increase distance from the tracked threat"; refs: 7c3fa10c3c044c4180395190ea8293d0
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:692; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 14 times through 37.2s; refs: 43474309672a44618e3c835a5c457f84, 07ecf353f3e849b5b03acd4a1241b3bd, 597d7622481143a98c07eaee8473a6ab, +11 trace refs
- **34.60s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:688; refs: 7f696efbf77d4a0590e24a4a49d799d7
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: d848256b09874869bab215a7afac619e
- **34.71s | G2** Entity state changed: player appeared; state="appeared"; refs: d9da454a3734487fbb962f487cdeb503
- **34.71s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8cc9ec44803f49f2ab9aa60a08c930f7
- **34.71s | G2** Entity state changed: resource appeared; state="appeared"; refs: d48f4954bb7345bda73429256528c36b
- **34.71s | G2** Entity state changed: resource appeared; state="appeared"; refs: 160566b7a9ff485f8bf0d59ece34b8a7
- **34.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 140f3b77c53745a3988ce2cca49f6136
- **34.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:692; refs: 1cf8a337a6e64a69aa2bafd114425114
- **34.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:696; refs: 18c28c5ea8f1488083033cc582188ad7
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d8bb4b3e2217427fa31b01165f81ca8a
- **35.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:700; expected_effect="produce the documented effect of ArrowUp"; repeated 7 times through 37.4s; refs: d8033d828e6f484aa3cdeb40d0cfbdfc, e5d03c67469c45d69e9918c9298c8114, e28dda1b18c3461b89945e76b768510a, +4 trace refs
- **35.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:700; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f71f304dbbfe4da58d1d8cc941bbcc6c
- **35.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:700; refs: 5d9c4863c7a74adabc7dac0dbd1fb96b
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 80527c4102db4e928e729b4e9312ea46
- **35.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:704; refs: 13c9fc29d7304f6fa759dc84a7e23b56
- **35.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:708; refs: a27da6cc752b408a9f102e87c61f3f20
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: d50d8a390c0f4baf867fdaa0c102df03
- **35.50s | G2** Entity state changed: threat appeared; state="appeared"; refs: 36405122152e4e21818c36b8686025bf
- **35.50s | G2** Entity state changed: threat appeared; state="appeared"; refs: ec6eac660b204417b2285ea5923e7df5
- **35.50s | G2** Entity state changed: threat appeared; state="appeared"; refs: 5bd2245bf4864e46a09613acaf4a9f41
- **35.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:712; refs: 0167b56a80ac440293e54ea5fdf5f531
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 53bd3a4752c8410cb01a6b722f5a38b0
- **35.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:716; refs: 3f3b1970efff44a586ba0252e7038a60
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e0f60243491c4018b7a63c6f2f48c18e
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 49a01c6518944167828c1c17e9158251
- **36.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:720; refs: c7600460f9254f46b488951a9422acca
- **36.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:724; refs: 4ad385b3147d4ed1a95cee9c5324170f
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 60154367435548c2a8b53bd3dddf769d
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 339598dcb48e425ab11f0aa941aa438d
- **36.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:728; refs: 1ef4bd205e6b4f1587500424ff6b61d4
- **36.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:732; refs: cfbe4c8d0b9d4e008dfb53a2cd8cf8ea
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: de9ffd3ab1784faabedf4db5f941971e
- **36.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:736; refs: d90d91146ce542ec8eb2b3bfc2d28333
- **36.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:736; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f7a27c66c2914dcf841257e69ae96e67
- **37.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:740; refs: d9ba1e29d5cc481ea15892603f246b60
- **37.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:740; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: 68bf7e1101fa4fb5af1ccec8ac538e36
- **37.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:744; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: 4d652e52807e448d9dd3ab93a37fa87f
- **37.40s | G3** CPU selected wait; obs=gga-1:blarglike:748; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": 218.19110524112; expected_effect="advance the active objective"; visual=unclear; refs: 4ff4016f4c1740bd88a91b839d7d5db0
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:748; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 8f11ef1835d64a869ff71a19b8825b6d
- **37.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:744; refs: 1c316276d77a480c8effff4e1ac66a3f
- **37.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:748; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: 23d91abe15ef439980e6f077307955f5
- **37.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:752; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 37.8s; refs: 0660aaa198dc4d799e09c315cb47ecd7, 769e35c12fd745e9bf608acecd8e37f8
- **37.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:752; expected_effect="advance the active objective"; refs: 1d95397c282a4c7a866a2ae7fe4cb2c2
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:752; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 37.8s; refs: 2b75999a900746b79550224c1d23acfe, 59858ad4a6bf41f780c37479ebaf9aad
- **37.60s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:748; refs: 55be05fc3e2d47a1a9a200b8b90eafb5
- **37.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:752; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: c981d067741e4ba18c1d3b85c7085c47
- **37.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:752; refs: f90cf9e3ae94469eab9b4ea1eac459df
- **37.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:756; refs: d07454d906354432832ec1b91145ce98
- **37.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:756; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: be3ff02318ba4510b29b0dd939758f22
- **38.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:760; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": 161.86412871282; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 6d8af95a20dd45ffb519dc7e117ce4b7
- **38.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:760; expected_effect="produce the documented effect of ArrowUp"; refs: 43a0809c792a4a3e908d42cbbfb34683
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:760; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: af52ce6315714053898af9068400a204
- **38.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:760; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: cb9fca12089c4aea8110a48090652d6c
- **38.20s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": 161.86412871282; refs: 4b3d7238d8bf4504aec45a6775251f19
- **38.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:764; behavior="navigate right"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: fe8c84d45ee94fe19dc3d8c80c81b95b
- **38.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:764; expected_effect="produce the documented effect of ArrowDown"; refs: c590349d03e041298c50b020e8f869ea
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:764; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 47bedd1bd46b4fb6b559febdcd9c2c4b
- **38.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:760; refs: a397ee79fdf44cc9af79bc8b974323da
- **38.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:764; refs: 932928d20b734ebd838afefcd9dcd6f1
- **38.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:764; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: d3bd360e944f46b999065d97a9de0632
- **38.40s | G4** Physical input dispatched: ArrowRight; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; refs: b444b29a2d0141d4b28caff0a28db519
- **38.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:768; behavior="evade tracked threat"; action={"_entity_semantic_role": "threat", "_entity_track_id": "entity:9e24542afe:pink_drone:4", "_entity_type": "pink_drone", ; target_id="entity:9e24542afe:pink_drone:4"; visual=unclear; refs: bb6d5e535384471bbb5ded7e6ac5cf2f
- **38.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:768; expected_effect="produce the documented effect of ArrowRight"; refs: 0b2d449e826243e091d0299ee93af780
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:768; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 5b3fd7ea31cc45119705b1b91ee5df10
- **38.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:768; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: 10fe05e432844265b84f7ea89f3d1e16
- **38.60s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "threat", "_entity_track_id": "entity:9e24542afe:pink_drone:4", "_entity_type": "pink_drone", ; refs: 337ab35c30ed49cd811fa990d4b0d1c9
- **38.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:772; behavior="evade tracked threat"; action={"_entity_semantic_role": "threat", "_entity_track_id": "entity:9e24542afe:pink_drone:5", "_entity_type": "pink_drone", ; target_id="entity:9e24542afe:pink_drone:5"; visual=unclear; repeated 2 times through 38.8s; refs: e116e1ef9ad04054a28d389443122136, 3c8a13f208f648429362b6a56690fe29
- **38.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:772; expected_effect="increase distance from the tracked threat"; refs: 74aa22dc79b547798df403ef7b3e4b12
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:772; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 38.8s; refs: f4085cd1b79e4ea8a4e2d2b5ee06ed6b, cac2a3a1c4964b7b8c33b1cbea8e7fe0
- **38.60s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:768; refs: aedce6b2cce9412d98e4778b07f20b79
- **38.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:772; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: 05b62ebb63d94794b0e2f05e186f846a
- **38.80s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "threat", "_entity_track_id": "entity:9e24542afe:pink_drone:5", "_entity_type": "pink_drone", ; refs: 056d71cca8d34297bc8a91dbdb4e84ee
- **38.80s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:772; refs: b376c591a7a44e3495a0828bf24f9a62
- **38.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:776; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: cc16c26b43c547d3b90895cd96d039a2
- **38.90s | G2** Entity state changed: player missing; state="missing"; refs: 4a3bac37a4f54a0e96d2ea99828833d7
- **39.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:780; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:1e675e5a64:orange_battery:1", "_entity_type": "orange_; target_id="entity:1e675e5a64:orange_battery:1"; visual=unclear; refs: bd378017d66241cdb6c9c402736ca377
- **39.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:780; expected_effect="increase distance from the tracked threat"; refs: a8f21eb12379480f9670630a5428b9d0
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:780; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 1f885325f0eb4494bdc07914330bfb77
- **39.00s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:776; refs: 5e2483271fbd49a1b1040ae72696d082
- **39.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:780; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: 66d707c52b0242b2a8de75fe46ae306c
- **39.20s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:1e675e5a64:orange_battery:1", "_entity_type": "orange_; refs: fd6cb09377c34f2bbbda65385b2af56b
- **39.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:784; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 5 times through 40.0s; refs: e6d38cf985034039aac21ec2c56f9789, 7abee1ab1b27459aaf2846e97ca85a03, f6f38fcbc5ba436e9034b2a182e91b35, +2 trace refs
- **39.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:784; expected_effect="reduce distance to the tracked target"; refs: edd09a37fecf45b6b01117617921d866
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:784; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 40.0s; refs: 91aae54295da4b8593005850ae4ab7a4, 8f86347c20df4ed092c03bf0474b7d23, 664a6c5605344149bc0a725522b2cb41, +2 trace refs
- **39.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:780; refs: 21824825589e488f91f919abef2f84dc
- **39.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:784; refs: bff346af8db945dbafed784abffc7ba7
- **39.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:784; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: 833949f30be6453995413852bdc30fac
- **39.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: dbd77cfb6f464a87a5c6a3bc3cca57fe
- **39.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:788; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: c5a5dd9f89be409d9df726b64245a89f
- **39.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:792; expected_effect="produce the documented effect of ArrowUp"; refs: 15109eddd2e443799cf3831773e8a633
- **39.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:792; refs: 08c8d57329f94ce1adb3f8143c6ab7f1
- **39.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:788; refs: 867c4c4c51aa4bfba985e9f24ddfad31
- **39.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:792; refs: 98f661803cd04b15adee59a485517324
- **39.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:792; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: 25d7c11907834ebcbe207b4da4f5b0b2
- **39.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:796; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 40.2s; refs: e7fdb32462344848bb8a3c5446291d0b, b6f0198d38544103927098205e1adf65, c60ccaf1323c43f085d46fab5b41f572
- **39.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:796; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: 33513957b93343c8ac612816c14cef33
- **39.80s | G2** Entity state changed: player appeared; state="appeared"; refs: 2a1f12ae7d2649799cd23fdd14d8ae0f
- **40.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:796; refs: 513f5efcc47042b288f04a635489cfb9
- **40.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:800; refs: f0312e8435734c6ba24708875dac10e9
- **40.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:800; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: 5d2d41f1edb147fdb4961a49455de1ca
- **40.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:804; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:1e675e5a64:orange_battery:2", "_entity_type": "orange_; target_id="entity:1e675e5a64:orange_battery:2"; visual=unclear; refs: 9b15f8d0611e43df9a2e8052198637f2
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:804; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: b22a7b95f0704a8b98dd5533ce94548c
- **40.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:804; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: 0cfc2aa5cfd44752a43547dd1d264f2a
- **40.40s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:1e675e5a64:orange_battery:2", "_entity_type": "orange_; refs: 131bae8d0f464298a6bf880c49f36f5a
- **40.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:808; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: d658869042e04730a503ed0c7fac7143
- **40.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:808; expected_effect="reduce distance to the tracked target"; refs: d95fd5a2b3194fff95c5e1df47b1fc28
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:808; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 1b29fa9ee14c476b9139e95e2bbd0f10
- **40.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:804; refs: 3393b3e8acce415ab7afa610095e4dec
- **40.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:808; refs: 48dc6341f8724e89816bb4290d6f8a32
- **40.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:2, identity=0.94, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:808; player_track_id="entity:52a8d955bb:yellow_robot:2"; player_identity_confidence=0.94; entities=[]; refs: 5374c4ab7c544d78a440356ad0647836
- **40.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 21aa3ace8a2443c482434e5532ba0c27
- **40.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:812; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:1e675e5a64:orange_battery:3", "_entity_type": "orange_; target_id="entity:1e675e5a64:orange_battery:3"; visual=unclear; refs: 283f9953dcad417b800f792ca10e7e22
- **40.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:812; expected_effect="produce the documented effect of ArrowRight"; refs: 0b89eb837f6a47cdb9573fd8c06bd9c3
- **40.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:812; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 242cf64a1e234dd19aa8110490509dec
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=71; refs: d9be9fc97bd4482c890167f61958fb10
- **40.80s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:1e675e5a64:orange_battery:3", "_entity_type": "orange_; refs: 6d585a2e8fc140f6858582092a3c98d8
- **40.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:816; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: ce08d4b76a4440258a9f0005c710fb6b
- **40.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:816; expected_effect="reduce distance to the tracked target"; refs: 6abbb21683254088af82aca24bf9d21d
- **40.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:816; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: cf004ecdecb24648979a672ba379bc8e
- **40.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:812; refs: c0d4ca4d07e744bc8569d1553eab0b68
- **40.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:816; refs: 8bbdce7a31c94c41bb17ef7f4da25195
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: a460b3bcec6a424286daa6fdb63a509f
- **41.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 5d88cd93837f427285b0b5388e78e0e4
- **41.00s | G3** CPU selected wait; obs=gga-1:blarglike:820; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:4"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:4"; visual=unclear; refs: 3d2081c0c32747e2b432889ff33129ac
- **41.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:820; expected_effect="produce the documented effect of ArrowRight"; refs: a876548a5ff94bfbac6619a632feaf51
- **41.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:820; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 4839c588f8b040c2bc16ae3a58e94a21
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=71; refs: 2dd292fe775a4e08af2eb2b932b45492
- **41.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:824; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: d6aa108110034282b22ebc088d2b1430
- **41.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:824; expected_effect="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:4"; refs: f6eedf7a28d44ef0b17534b4de6d02c3
- **41.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:824; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: ce7cb60bb07f4bc5a2dc93a80bbca7d0
- **41.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:820; refs: f6143e9ab4dd4280805aa6b655dae23f
- **41.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:824; refs: f9e27d4b1cbe46599441c3fb35a46420
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 3366d1e3fd06432b953ddb3791e269ce
- **41.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: f67b86c6ad484f9aac421aae75f57f27
- **41.40s | G3** CPU selected wait; obs=gga-1:blarglike:828; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:1"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:1"; visual=unclear; refs: aabc048e8d6643bf9cd42fda6520c86c
- **41.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:828; expected_effect="produce the documented effect of ArrowUp"; refs: 12ac9953d66d4767acb1ae5b091a95cf
- **41.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:828; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 9b08815f39004d35abebedcfb22e4b3d
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=71; refs: 03a65529c5384b589e0179b6d7a2b82d
- **41.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:832; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 0c5e58036cf848d4963fed24e9d4e667
- **41.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:832; expected_effect="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:1"; refs: ac38322ed9f14b81aa011e24a5cf49d5
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:832; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 76ae8df121834fc7b2d2aa431b572fab
- **41.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:828; refs: 50fe5e992c1a416185036518f212c54a
- **41.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:832; refs: 99bd7b5a3f404793a38ec7e56e5defe9
- **41.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:832; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 55613e83055d498994d64343a3ac0c43
- **41.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:836; behavior="follow target:orange battery:primary:entity:1e675e5a64:orange battery:1"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:1e675e5a64:orange_battery:1"; visual=unclear; refs: 840435f689f64867a12975794578e939
- **41.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:836; expected_effect="produce the documented effect of ArrowUp"; refs: f945cd3e339144cc9102cf9f0fd04169
- **41.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:836; state="success"; refs: 478ca7bdcbde479c9282926d263b52fc
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:836; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 2f0354924afa43d4945b3b022a8bdf9c
- **41.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:836; refs: 76f1f714f2f34cb1b3cbc4dfc053cdd7
- **41.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:836; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: e0057b061ac74d23a89a63ea62aaa0b9
- **42.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 18766bb73c7d4f8fb48f428f2f4a2e4b
- **42.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:840; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: a2e4778e2dba4da69f7b0adb78654d2b
- **42.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:840; expected_effect="follow target:orange battery:primary:entity:1e675e5a64:orange battery:1"; refs: 77741d79ec6c4bfe9244f02c7ce6af36
- **42.00s | G2** Lifecycle success; obs=gga-1:blarglike:840; state="success"; refs: f781f3fc48c94698bf112ccc2a85f664
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:840; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 42.8s; refs: 944bce116f66422daf0c7f1a830c28e3, ff8b6bca75754a8fb815671cb8a64c6e, f3abc4324a37442aada91e5cd548061d, +2 trace refs
- **42.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:840; refs: 154bdc77c7b24028a468694d8934dc83
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 41a57112ec6047f5baad0bd376012d12
- **42.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:844; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 10 times through 44.0s; refs: 0a15253f8348441cb0be7779ba30d70d, 6c4ced60cf0c465a95fb6ab5d9b19f3d, c5bb924f9c0b46209b608d2d26406700, +7 trace refs
- **42.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:844; expected_effect="produce the documented effect of ArrowRight"; repeated 22 times through 46.4s; refs: d9708ec7979c49d8a71ca7d446c44b78, 8564e043d0b747ad97b0363980ff2b8f, 397b4fb5ed8f4a4ab9358a6c23131b80, +19 trace refs
- **42.20s | G2** Lifecycle success; obs=gga-1:blarglike:844; state="success"; refs: b030b35278184c1ab44414274273b8fb
- **42.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:844; refs: 7cae98c115044b96881e551ece1fc9e6
- **42.40s | G2** Lifecycle success; obs=gga-1:blarglike:848; state="success"; refs: 7e7702558dce42fd8aee2369c464830f
- **42.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:848; refs: 3289b8692f364f0387a67bace7ab3dff
- **42.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:848; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 236f479cb92e43db8784977caafc3044
- **42.60s | G2** Lifecycle success; obs=gga-1:blarglike:852; state="success"; repeated 2 times through 42.8s; refs: 2689e9377a724f429a49b5631c3e1284, c27556efdd994b1cb3362a8a5a71c5d8
- **42.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:852; refs: d0d8b6ac8b234128ae1ebaa14c6f04af
- **42.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a022517c527f48108b3a47a68dd42713
- **42.75s | G2** Entity state changed: threat moved; state="moved"; refs: e27ec5b149034f829935d6984e5eb86b
- **42.75s | G2** Entity state changed: threat appeared; state="appeared"; refs: 0b3b673233b248c7aaa1e537ff7ccc85
- **42.75s | G2** Entity state changed: threat appeared; state="appeared"; refs: 22fd89fc82984f0d8d45caccfe8a6589
- **42.75s | G2** Entity state changed: threat missing; state="missing"; refs: fc9b500e8b234dcfa35d0c243a34760d
- **42.75s | G2** Entity state changed: threat missing; state="missing"; refs: 401bd5cd2c6e4e5bb077c1534810ca4a
- **42.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:856; refs: 00f43c348878413b82f74128ac6ae37d
- **42.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:856; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 935096a9ae6d4729b4998c49c2e25158
- **43.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:860; state="uncertain"; refs: d2e076c45edd4c599850648374dfb4e1
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:860; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 17 times through 46.2s; refs: 5f2de0dfa7214cdd924f24a95e40e1a8, 7df49bfe6ed64e8c809a3a10f7731e49, 916663853c9d4dd8ba40c923cd1b605b, +14 trace refs
- **43.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:860; refs: dc8612bd2465447d9050ffd9f5e956f0
- **43.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:860; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dc642a2b4a07403399ab4ae549822679
- **43.03s | G2** Entity state changed: threat moved; state="moved"; refs: 10d8bca492024eb0a34341136c024926
- **43.03s | G2** Entity state changed: threat moved; state="moved"; refs: 0c1fb933cb514dd7ac070a2afd9f2356
- **43.03s | G2** Entity state changed: threat moved; state="moved"; refs: 1b7ece759c664332965b018b9822ed54
- **43.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: cb52dce685fa42329086f4824f6af1a3
- **43.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:864; state="uncertain"; refs: 1ae0d6271f1c48a8b5b4e94bebc4ee9f
- **43.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:864; refs: 8a79315775fd473ab4de9dd609e5a9d1
- **43.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:864; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7f490d42838744b18d612489c1b1f52d
- **43.32s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: cccbbb1077e44b79ac64a97278693cf2
- **43.32s | G2** Entity state changed: threat moved; state="moved"; refs: f7708adbb13b4ce2ac1372a04b9e1935
- **43.32s | G2** Entity state changed: threat moved; state="moved"; refs: 56312815a4744afa80411126d2d0fdd2
- **43.32s | G2** Entity state changed: threat missing; state="missing"; refs: d287d3d396d542acbd56576bbed0decf
- **43.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:868; state="uncertain"; refs: 2ca56a6f1ee2483498dd01bf65bb3681
- **43.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:868; refs: c08e31d169ad4f52ac68920bf9d437c9
- **43.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:868; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ef5cafb6e0d14566bf08a9cfb07ac8f0
- **43.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:872; state="uncertain"; refs: fa20aea246eb4f3a94fb4ec0189ec195
- **43.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:872; refs: e80558ebe19142d59f509fc186e1f098
- **43.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:872; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: df509312769a403dbd58543d9671bf91
- **43.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:876; state="uncertain"; refs: e9f8c28de4d241c7946d905b0305c8a1
- **43.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:876; refs: 5b118c130fb74ecd8e75159f1df4ea73
- **43.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:876; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: f997b53b40d9409ab0354a6628c749a2
- **44.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:880; state="uncertain"; refs: c2679294936249a1ac69603aaf6c30cc
- **44.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:880; refs: 11223fde315d4a7caad63f15c1a88f0e
- **44.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:880; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ad07f22056a14ac2b957716b51b74252
- **44.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:884; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 749dee34204e46acb11e7748e74e5e13
- **44.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:884; state="uncertain"; repeated 10 times through 46.0s; refs: 2ee982990b4c4b47842532d1f2894909, 1fbbfd59182e4d85a89afb329344ee74, 69e60a45ac9f40bfac5295480e70e52c, +7 trace refs
- **44.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:884; refs: 9dac2d50bb454816addd8f952d63eeba
- **44.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:884; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 07e161026d2d4d0199abcb5bf8cc183a
- **44.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:888; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 5 times through 45.2s; refs: 08a2150284054d2e8f9e16aa668f60a7, 5528772423814676b6d2d30c3be69f17, f49bd5bd57d2461eae3fa6cc382cad9c, +2 trace refs
- **44.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:888; refs: 7f13b8d298bd4299abb20eb7792667cb
- **44.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:888; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 22262a9cbd2a4cce88e05efd05b7209e
- **44.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:892; refs: 8613035993f64dec8abd00c265d4ef8d
- **44.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:892; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 23001d60428144efb7c55e7083338d30
- **44.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:896; refs: fe549ef3d4f24b43bee33712162ce6c1
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 2d8b287c4b744c88aa6db534dcb43958
- **44.97s | G2** Entity state changed: player moved; state="moved"; refs: 86d66d8e8c87421b963fafb9d6d9e074
- **45.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:900; refs: db08e00dcc0b4be4a116988c89a1d0e4
- **45.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:900; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: a53dead34313466aaab66342d4879970
- **45.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:904; refs: 721a3b41dfc04efba00133d1a67cf972
- **45.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:904; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.96; entities=[]; refs: 050fdb23858a40e193ba1e149dbf0249
- **45.24s | G2** Entity state changed: threat moved; state="moved"; refs: e366cb8b23b443fb831465198766b118
- **45.24s | G2** Entity state changed: player missing; state="missing"; refs: 92e87c6704d74488adea3ce3c845f163
- **45.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:908; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 55e30cb12cb4444787aae35ed9f60900
- **45.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:908; refs: ae57bb97c652413e98d3f2577618c0be
- **45.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:908; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.97; entities=[]; refs: 6292b4e9f4e647899536e55e10f80a0f
- **45.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:912; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 46.2s; refs: 7ba87f3ac09f4c888db40abd4b0a4cad, f83bd858a07c441da3d4a2592caad46a, 6b26d076c8ed4ecfbace66f186238255, +1 trace refs
- **45.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:912; refs: f0a6bcb7d7734a2797e33a932b452f64
- **45.79s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 46.616678129998036s; refs: 7d1850f45a7b44558486b054ff2af6e4, a406c23fba484ffca000663cadb85bc8
- **45.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:916; refs: c4818e5b1e204525a715c04df7e74b18
- **46.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:920; refs: 85f6586d711d49db9b66d9fb5d68f346
- **46.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:920; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.97; entities=[]; refs: b7fb7d1678804dbfa09452e978a2366b
- **46.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:924; state="active"; refs: d131c904e5e4481c8d59b6148341f4ea
- **46.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:924; refs: 58a2c7714e184f9b94c08676c08ddb8b
- **46.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:924; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.97; entities=[]; refs: 27dba535e5184ed9bf3604801567cac4
- **46.35s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 747fdba74e6a47e594acebdfbdee251b
- **46.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:928; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 46.6s; refs: 614ac934a6e34b6ea06c966bb365b9c1, d49a87ac3b304e599f1addd2b0f6bbbd
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:928; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 46.6s; refs: ecc01c4ef95d48e08d51d958b3eec096, 7045ff2170aa464ea4a8895c923eba7a
- **46.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:928; refs: 1c1460aeb9624560a1ed1368579ba04a
- **46.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 6161207ca49b485dbccb6101bc287dfd
- **46.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:932; refs: d39bbb6cad664124937051d0ad19d248
- **46.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:932; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.97; entities=[]; refs: 0dbe65c8effc4370a6c4f41e1738a61b
- **46.62s | G2** Entity state changed: threat moved; state="moved"; refs: 7e4b26d24bf04ef8962b57341451ce32
- **46.62s | G2** Entity state changed: threat moved; state="moved"; refs: ad4e92ec8a4e45c782326cbcdc195479
- **46.80s | G3** CPU selected wait; obs=gga-1:blarglike:936; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:7"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:7"; visual=unclear; refs: a512d02c24724fe3b8ea7f14a9cfe619
- **46.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:936; expected_effect="produce the documented effect of ArrowDown"; refs: 0db3b96074bd4d6f947497604eba716d
- **46.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:936; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 695f2ae3e62c44aeb12439c6ee5fdd2d
- **46.80s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:936; refs: b25c241f85a842f884f8417b8b1390dd
- **46.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.97, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:936; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.97; entities=[]; refs: af5576ad80a14fb7b8448ad1e566862c
- **46.92s | G2** Entity state changed: player missing; state="missing"; refs: 83aee2006931403b98a0bed22e2e5495
- **47.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:940; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: dedf137762384bb4b3f83727a223e6de
- **47.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:940; expected_effect="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:7"; refs: 4a1d77c45551452aab48ed530385d6bb
- **47.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:940; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: e0aa7d92fcf147c3a4916169cdbcac05
- **47.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:940; refs: 11bfca28e2634937bd6acb5413cba5d2
- **47.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:940; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.98; entities=[]; refs: 3624db1a855e4a4d890679a0840f71a0
- **47.16s | G2** Entity state changed: threat moved; state="moved"; refs: 22abf1bc76e54aeca479677c5a4aa42c
- **47.16s | G2** Entity state changed: threat moved; state="moved"; refs: 32f67e349b1c42178eaf91aa3272f2c7
- **47.16s | G2** Entity state changed: threat moved; state="moved"; refs: 1134e1fe7c3648f7a6e065c91a1b2a95
- **47.20s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; refs: 7c610aeeb4ae455dab3160f511e87ed6
- **47.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:944; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 38fc868d0f5f4412ad01fe7749e9e2f0
- **47.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:944; expected_effect="produce the documented effect of ArrowUp"; refs: 0766c87581ca4ad88a1fb8d94477bb45
- **47.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:944; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 47.4s; refs: e6faab64607344f0be72366797371888, 7882cae0922c4f7791fd31dc411d1fee
- **47.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.98, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:944; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.98; entities=[]; refs: a67c301e6e8242f1a664208ff8f21e42
- **47.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: a526d3726aad4aa38029581775865b90
- **47.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:948; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: c826619630734390aabea3ff7a5a3f25
- **47.40s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:944; refs: db2cfae9e73e4e609f8024fde63ef527
- **47.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:948; refs: b861c2bd2d9448d59ef9119c8a53e619
- **47.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:948; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 758dc0e308d34ede8253f7957ac332c2
- **47.60s | G3** CPU selected wait; obs=gga-1:blarglike:952; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:6"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:6"; visual=unclear; refs: 53a406992906402cb826b75c0e56208b
- **47.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:952; expected_effect="produce the documented effect of ArrowDown"; refs: 78fd7788fd9645ecb947ec06f96069cb
- **47.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:952; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: a01c6586ea004aa4bea3d9b8407ebabc
- **47.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.98, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:952; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.98; entities=[]; refs: 8bd5fa55887941e6a73b16723e9ecece
- **47.71s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 1dc8356cfbc34ffabbed7c32b66a461f
- **47.71s | G2** Entity state changed: threat moved; state="moved"; refs: bfd3db66e7e94b34bfd408f28b602073
- **47.71s | G2** Entity state changed: threat moved; state="moved"; refs: 3659f95fdb0f4da2b6b4f656f35b7342
- **47.71s | G2** Entity state changed: threat moved; state="moved"; refs: 30c7bed83edf4fc3897dc9e9c5d17abc
- **47.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:956; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; expected_effect="advance the active objective"; visual=unclear; refs: 529c575cd7994f46b7763423e8a24fc2
- **47.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:956; expected_effect="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:6"; refs: cca732ca5e314e88a50d207e763fb51b
- **47.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 7d5edd2316bb44fabd9bb00753cff220
- **47.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:952; refs: eaa4de3d88174ee08faebb13ae530d0a
- **47.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:956; refs: 0170f29d71ef4d368f970e283f28c146
- **47.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:956; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: c9bdcf0bc4a7469a8ff3fa25ecfe4025
- **48.00s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; refs: 4a92de8fcf984cf6a7ff28a114e68d25
- **48.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a302e0a40da4c54968c725319997664
- **48.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:960; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": 286.72509305460; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: bb637eb864c74a72a24e51a3eb9c84ba
- **48.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:960; expected_effect="follow path:region:primary:general"; refs: d31a1ff2a7f44051b2f02aebce826b73
- **48.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:960; refs: 89bb61e6de8c4beca79683c3e179739a
- **48.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:960; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 9175946fdb484bda8f1e0226c25c5a95
- **48.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:960; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 82d0a0ff0df7443b97c020db6d51b178
- **48.20s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": 286.72509305460; refs: bc999adb10154fcca98faf14bfe44873
- **48.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5719eb8a66ee475eb7c6634b172aee96
- **48.20s | G3** CPU selected press_keys; obs=gga-1:blarglike:964; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; expected_effect="advance the active objective"; visual=unclear; refs: b183da2980754275b925a6aa6dc4d55e
- **48.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:964; expected_effect="produce the documented effect of ArrowLeft"; refs: 8cbd232ce9304de3a10ca9f484644a2a
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 4bdca715e8a9403792bffc475d79f306
- **48.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:960; refs: e468fa90726646bd9c7e55b28afbd0db
- **48.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:964; refs: 466b352d87274e359037e69ad69abdc5
- **48.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:964; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 74fa8fe1577c4dbf88a545aa84c360f1
- **48.26s | G2** Entity state changed: player moved; state="moved"; refs: 5b2455c4ea7045c2827a387324140101
- **48.40s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; refs: a893407cf8e54510ba718939cc4ed6db
- **48.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8c361bacc66d49398ac5dbd4d65a84b1
- **48.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:968; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 48.6s; refs: e0b22252ca3e4556b1bd346cc298ce67, 8f541776b7154d3281d690e5cf73cab1
- **48.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:968; expected_effect="follow path:region:primary:general"; refs: c8e3c7e66a054bf0a10f7a3aefd9c558
- **48.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:968; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 78354ecfb413439e8fce60d645e11b1a
- **48.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:968; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 1d0c355633f04e8480f244b6490daae2
- **48.56s | G2** Entity state changed: threat moved; state="moved"; refs: ed601556efc5439dab9628936caacc95
- **48.56s | G2** Entity state changed: player moved; state="moved"; refs: 3c4a83224deb49eb92dd426f50fe271e
- **48.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 38637bdc6b81434ea83f60b6d77056ea
- **48.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 52d3274c328d42c7abbd40fc5fd43c9f
- **48.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:972; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5343777d1d304d62b8c0826568f7ea5d
- **48.60s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:968; refs: 36d3805462a04a859f7b9f4dba452ef8
- **48.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:972; refs: 4ca55bfcaadd4089a8cc4bb433b3215e
- **48.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:972; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 4510435acc514d51a402312fc73f931a
- **48.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c6125826de849818bd3810108d94f2f
- **48.80s | G3** CPU selected wait; obs=gga-1:blarglike:976; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:5"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:5"; visual=unclear; refs: 71eb56e991674b589e9ee73d8bb614a0
- **48.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:976; expected_effect="produce the documented effect of ArrowDown"; refs: 1951293bfbf543eebbdcbd5620bd2dfd
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:976; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 77533e7bc9bc4ef38ec058bd3724da9b
- **48.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:976; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 771bbe5d5e9e4a46b38734ffdcaf2d00
- **48.83s | G2** Entity state changed: threat moved; state="moved"; refs: 6328d3f0863b48009e543ee36bbb0489
- **48.83s | G2** Entity state changed: threat moved; state="moved"; refs: d7f06cd325954465842b10cc6a654fa2
- **48.83s | G2** Entity state changed: threat moved; state="moved"; refs: 34e90aa41b89484eba6414a53e364691
- **49.00s | G3** CPU selected press_keys; obs=gga-1:blarglike:980; behavior="follow target:orange battery:primary:entity:1e675e5a64:orange battery:1"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:1e675e5a64:orange_battery:1"; visual=appropriate; refs: 90981f5906944cda93c1a736b38bc231
- **49.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:980; expected_effect="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:5"; refs: 457c382cb3634601b67b59ade2243dd2
- **49.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=appropriate; refs: 49bbdd53fa9e4a87a98182d2aedb368b
- **49.00s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:976; refs: 0117b54fca494e0da4965bb633fff169
- **49.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:980; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 749c334708c54d93b1bce32d5d706772
- **49.20s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; refs: 17b8dec34c304c64b29c09a79d567bf3
- **49.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8c2da6a76be941d197c494fdb766efd0
- **49.20s | G3** CPU selected press_keys; obs=gga-1:blarglike:984; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; expected_effect="advance the active objective"; visual=unclear; refs: d909a7064a56497b933be3e1222b6aca
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a925e57042e146daa295d24f6f734a56
- **49.20s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:980; refs: 5639ae2cd921480a99b5828e7ba95fac
- **49.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:984; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 67e026c2eb1a41a5afb4a580e0e796d3
- **49.37s | G2** Entity state changed: threat moved; state="moved"; refs: 2dca5991f5bc4736b5964bc26795aaa4
- **49.37s | G2** Entity state changed: threat moved; state="moved"; refs: 195b033564a3491982e7b08afb5aefe2
- **49.37s | G2** Entity state changed: threat moved; state="moved"; refs: 66558cff9c0e4855a556a9be2d6ec3d0
- **49.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 28ab57300c8c4a87b5f2a0dc56738194
- **49.40s | G3** CPU selected press_keys; obs=gga-1:blarglike:988; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; expected_effect="advance the active objective"; visual=unclear; refs: 12272a9326e2492abf28c1d4d506cc4f
- **49.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:988; expected_effect="follow target:orange battery:primary:entity:1e675e5a64:orange battery:1"; refs: 6604c013aa0b45288ba785c790a7e35a
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: bb26d678c8914a80b215b72e2f66ce11
- **49.40s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:984; refs: 91a87ab0b89d49099adc81d66a3c08a6
- **49.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:988; refs: 0f4b90e2c80341c7a3df80153fbc83e0
- **49.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:988; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 95a4d41703184e2abc87640e98a3de8b
- **49.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17497d65d8504a1a90abf95652ac546e
- **49.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:992; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": 93.497566614710; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: e83d06c5ea0d40549d3d9d6a21ed6313
- **49.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:992; expected_effect="follow path:region:primary:general"; refs: d3cd081d56ab41ce81b3b91335d56826
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:992; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 4b348fb54010411286e9200c692af21d
- **49.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:992; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: b3df900ae913479cb95169ca877e4153
- **49.80s | G4** Physical input dispatched: ArrowRight; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": 93.497566614710; refs: 30693b302d2242929037f7fff05e7140
- **49.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: eab54a95c1c74aa3a3d5c2f7b42d8fdb
- **49.80s | G3** CPU selected wait; obs=gga-1:blarglike:996; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:1"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:1"; visual=unclear; repeated 2 times through 50.0s; refs: 752878265a344b25846ac8aa53bf06bf, 5608b369ee2646c991dce123b75c6a23
- **49.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:996; expected_effect="produce the documented effect of ArrowRight"; refs: 9849806dc02641c6b6add6226e0f6965
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:996; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 50.2s; refs: 815cd5c677454f07a41f4359c1ea69bc, 3b1dc1e4c5c54e6696340c1db0da676e, 51e89952a0664ce4932d77ecc610ba00
- **49.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:992; refs: cacd398cbd7a4dc6ad8def56cdea4a98
- **49.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:996; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 1ba28b2531ec43d9b3857d71e25aea53
- **49.93s | G2** Entity state changed: threat moved; state="moved"; refs: 870a308834574327ad32e9bbf978242d
- **50.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:996; refs: 174a3e4449f84435943706ca219f5bb3
- **50.20s | G3** CPU selected wait; obs=gga-1:blarglike:1004; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:1"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:1"; visual=unclear; refs: f80dfcb26e5f41b4b915d1669b41f8ec
- **50.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1004; expected_effect="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:1"; refs: 7e8fb118aaa94463b71296733efb1b92
- **50.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:1000; refs: 887ec6257a194dc0b9605149688b91c1
- **50.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1004; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 4c4a4364db8a45e5b7d7fd84813924fd
- **50.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1008; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:1"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:1"; visual=inappropriate; refs: 19869de634534261be507ae67ee7fafd
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1008; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=inappropriate; refs: 677bdfba9de543b8a68acb95917239cf
- **50.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:1004; refs: fa2e4fdb9bb843d7878bddba18234b40
- **50.49s | G2** Entity state changed: threat moved; state="moved"; refs: 3be96ecf3e574f6090098601c893b6db
- **50.49s | G2** Entity state changed: threat moved; state="moved"; refs: 4387a49736a64f5c8f14822ee104d1c6
- **50.49s | G2** Entity state changed: threat moved; state="moved"; refs: 572b23b314944b0cb40ac8573df68080
- **50.60s | G4** Physical input dispatched: ArrowDown; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; refs: ce5cb5c7d0c949ff8b78e319ddf91265
- **50.60s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1012; reason="lifecycle_state_not_applicable:active"; refs: d452d56f904449449b31d92c8d6efe10
- **50.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1012; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 51.4s; refs: 3123284b824c4309823766249100c7ad, 0a83afe24c9b4e54937bd75b7dffa540, 937f26e1c6104cfe9c54d363c9b2ba04, +1 trace refs
- **50.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1012; expected_effect="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:1"; refs: dc50024d21ae4291b50f45d074b100e4
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1012; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 51.4s; refs: 31fd0184ba8c4ad6ac45196b469d8ac3, e0b988871b10499f8c41bfffa018226b, 5ec7f9fcd8a34f39a2226710fbda61f4, +1 trace refs
- **50.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1008; refs: fbdbf43833384aabbcf2bdbe08218163
- **50.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1012; refs: 0e3d7d3330de44e1bc3c5517cb68065f
- **50.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 1fcf8235e91e4af09f5a89c06fb84b70
- **50.76s | G2** Entity state changed: player appeared; state="appeared"; refs: 41a673d590cb4a97ba23cdf9660c8aa6
- **50.76s | G2** Entity state changed: player missing; state="missing"; refs: b60eecf3387f4aa8b7c3040773718722
- **50.76s | G2** Entity state changed: threat moved; state="moved"; refs: de3500cab68d4740aa4f2ac22443482e
- **50.76s | G2** Entity state changed: threat moved; state="moved"; refs: 7ae4315679d5433589aefde15f418353
- **51.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1012; valid=true; value=18.0; refs: 204b34c5f0f547f899543a5dcba0dc6f
- **51.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: 51bc7ef9b5ed4975a998273366efdc32
- **51.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: f9851301caa34630a483b9322573359a
- **51.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: b01fe4b6d3f04c9cb89df6a1beb1e9e5
- **51.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1020; refs: 187ee73f76d044d4af7c205ac819b2ac
- **51.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1020; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 9523e58eb1294e668dbe6d3c667730d9
- **51.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1020; valid=true; value=17.0; refs: 7c20e978cd754f8bbc6eef0774f28981
- **51.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: 47e701b739f94f23a12f7af67e05836b
- **51.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: f4a5da974045401298ed9befb21cf814
- **51.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: af3d6236d73e46b9ae1386415eb3f5c2
- **51.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1024; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 51.6s; refs: b836a08dc7164504b8ee18cd1bb8060e, 825af9705d964a6aa61b61329d44021e
- **51.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1024; refs: 59310b9f887f4b9dafdf71165a1a8605
- **51.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1024; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 097ae785f48e4bcbb7f52ebf51824544
- **51.31s | G2** Entity state changed: threat moved; state="moved"; refs: 2ff1862903ad4a09a23ec7340dd3df5d
- **51.31s | G2** Entity state changed: threat moved; state="moved"; refs: dd8dc4d64e5b44a48285b174c3cef69f
- **51.31s | G2** Entity state changed: threat moved; state="moved"; refs: e569be89074645d8b569a477b0a546f6
- **51.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1024; valid=true; value=16.0; refs: dd892a81504848a2ae135c2b0e9d90f3
- **51.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: e95edebf466f4decb4f981d8cd9d45d4
- **51.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: 9cded1fd5e5d4cb1a6ae36637ef9ac74
- **51.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: 9b73833d6d804a5cb899317f1415eeef
- **51.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1024; reward=0.0; repeated 13 times through 54.2s; refs: 218f3cc5d4ac49208d90fb09e90a0f57, fa92329c27484b37a8b106473316c15e, 3c8f3b540b964e0d9c16742c6cecc6ca, +10 trace refs
- **51.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1028; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: ce7c7acc26aa4152b7fe7ffeb103ba1a
- **51.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1028; valid=true; value=15.0; refs: f6003c658c144b8bb519c44bfd43fac0
- **51.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1028; valid=true; value=1.0; refs: 2a5a14f6b03b4db9b5db799f6d64ffa1
- **51.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1028; valid=true; value=1.0; refs: b27ddc635c48434c8ca468af8672ed3c
- **51.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1028; valid=true; value=1.0; refs: 90a1ea0963074f5bbd2a70c8b9d712f8
- **51.60s | G3** CPU selected press_keys; obs=gga-1:blarglike:1032; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; expected_effect="advance the active objective"; visual=unclear; refs: f68fb9c922a74be49f48649136bbf6d9
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 3fba972093ad450c984385d7483af1dc
- **51.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1028; refs: 68682e0909c04cb594ab151fce1ab0de
- **51.60s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:1032; refs: 9e256e137c3246dbbc4f520ec68e28e2
- **51.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1032; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 3fd476aebaa441cebad4488326acd25e
- **51.80s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; refs: ddf7d632ba9f4c2393ec26c75bf8a9b5
- **51.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 725c2ac3cf8c49519ca9ab75dc421c55
- **51.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1032; valid=true; value=14.0; refs: e462f19daf66404d866c7d6e14d1b08f
- **51.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1032; valid=true; value=1.0; refs: 67c9a0bc78e849c1a8e0c0449b4e0fdd
- **51.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1032; valid=true; value=1.0; refs: e2f949b809a54ef384fd86e59650aacf
- **51.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1032; valid=true; value=1.0; refs: 22fcc916bc974a02a8feba1a468fc924
- **51.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1036; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 53.2s; refs: 6a5fee26da014b51bf96119d947729d2, 20fbfd337ee4495b9d7d233bbf4a7cc8, 9d8ab002b2fa44ae9fe2cd7d9b6cc50b, +5 trace refs
- **51.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1036; expected_effect="follow path:region:primary:general"; refs: 954234ea433c48dbb4271e5f1299b0b9
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1036; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 138459aade5e4970ae0927264074202d
- **51.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1036; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 194e03d24edf4d2c925f3814ef759ca1
- **51.86s | G2** Entity state changed: threat moved; state="moved"; refs: 83e4686539504494b1d43a83dc79905a
- **51.86s | G2** Entity state changed: threat moved; state="moved"; refs: f2ad4dcaeac244ae8423a6172fbf7214
- **52.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: a5d78d50e0a1411b9200232d058ae80f
- **52.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c5ef2a38d4c746d5a2f3038fe2c9e7a0
- **52.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1036; valid=true; value=13.0; refs: 5d45db24b9c0401abd5de84d3e4bac61
- **52.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1036; valid=true; value=1.0; refs: cc6f21ca89a24ca68ecb4b13d058da94
- **52.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1036; valid=true; value=1.0; refs: b1d316e0ec8047bcae1ec69ea250c934
- **52.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1036; valid=true; value=1.0; refs: bd0dcabd96b847bebadc79615e6e748e
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6f51366128ff449099fa16eefc826a22
- **52.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1036; refs: 4482472c6b2647e7be54bd4c63956c20
- **52.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1040; refs: c7955ac81ea04240b1af70e778b741bc
- **52.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1040; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 718c962ad72d4250a0f7fe5b5d76242e
- **52.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cfb632bf6996473b8bf60c52fec2691c
- **52.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1040; valid=true; value=11.0; refs: eb3a4bb7ca334093a6b08f51bb3eeb1c
- **52.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1040; valid=true; value=1.0; refs: 7dfd961292a5476f8a45bd3aee8c747b
- **52.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1040; valid=true; value=1.0; refs: eb160c2f973647cba5f6f49df38e6ef0
- **52.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1040; valid=true; value=1.0; refs: a0abd54fbf2e4920b92fbdf764f2053b
- **52.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1044; expected_effect="produce the documented effect of ArrowDown"; repeated 4 times through 53.4s; refs: 4b10828700c44e808493318d65bc98f0, 360b789cafe0431d92a503bc89988585, 49ff2de84cb2406388d4652df39e311e, +1 trace refs
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1044; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 53.2s; refs: a7538b7412ad4afda3db105a575a7635, 71c76ac3e1e448618d9131aae949ea94, 3780e41465a44cf1b1ee8be534c15758, +3 trace refs
- **52.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1044; refs: d527ff4c9c914a7cb393111e8da74f36
- **52.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1044; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 5195a4cd057a4f1f92492ecc7e34a362
- **52.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2b025866211a4321a252b89546468abc
- **52.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1044; valid=true; value=10.0; refs: 7cc0e0e0b0534f5184bd6aed1fa8ece6
- **52.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1044; valid=true; value=1.0; refs: 9ec1da6d970b4ea189819ac73620f9e0
- **52.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1044; valid=true; value=1.0; refs: 680bb020ddd14510a84da8c16a7af07d
- **52.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1044; valid=true; value=1.0; refs: 6635ef2ef2414863a3899159d944d4da
- **52.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1048; refs: f880bafc25b64ecc94e9bbe1cb50ead2
- **52.41s | G2** Entity state changed: threat moved; state="moved"; refs: f483b41f7d6242128550d3b74d113f8d
- **52.41s | G2** Entity state changed: threat moved; state="moved"; refs: 0e5a79033c834f3abaf5b51f54294730
- **52.41s | G2** Entity state changed: threat moved; state="moved"; refs: fb15723ddcbd4f1382f5bbced9466de8
- **52.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1048; valid=true; value=10.0; refs: 24fb7038fcf1464ab2b6f6448a4dec5e
- **52.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1048; valid=true; value=1.0; refs: 38bf6e391ccc4f69ba9ea452e2a11abc
- **52.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1048; valid=true; value=1.0; refs: 7135482cb7f3461c8ae47737898e8a49
- **52.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1048; valid=true; value=1.0; refs: 824b5b0ea0354fbe81f99b479f578859
- **52.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1052; refs: 29b725ea3e3145de9097eae5b56e74d7
- **52.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1052; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 5677d435c5424abf82923407b3a3e38c
- **52.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1052; valid=true; value=9.0; refs: 842c05892a654df6a217edf60e4cf405
- **52.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1052; valid=true; value=1.0; refs: cb5188b005e047568edefefba471ba13
- **52.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1052; valid=true; value=1.0; refs: c4244a13f7e74a5eaf6ab10d6e96c1ea
- **52.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1052; valid=true; value=1.0; refs: 0ef945fe960d46469d6fe55a9b84a2ac
- **52.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1056; refs: 1e81c19e580f4286b7ecdc7b2d922c1e
- **53.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1056; valid=true; value=8.0; refs: 9124382541854faea1e545b0cdff3055
- **53.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1056; valid=true; value=1.0; refs: f66481fe19b7467c9fb84c1298a56d14
- **53.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1056; valid=true; value=1.0; refs: c709909402964f53860f2f690b7035f9
- **53.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1056; valid=true; value=1.0; refs: 6ed8fe72a6174a4091dcb703def9b76a
- **53.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1060; refs: e7302d17d8c941e1a184e55fb159f1a4
- **53.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1060; valid=true; value=7.0; refs: 8c4bd1bf8449401e93b23a17d68f675b
- **53.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1060; valid=true; value=1.0; refs: cf6b253e5e6e4f7dba73fb7b441caadc
- **53.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1060; valid=true; value=1.0; refs: 98de0ced288f4849b179043b13d73a3c
- **53.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1060; valid=true; value=1.0; refs: 2a72d4b7948745908e55abaa26c349cd
- **53.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1064; refs: b49467cf307c4a64b21d0c39e813c46d
- **53.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1064; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 9320145d6764485282f16f7e9db375cc
- **53.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1064; valid=true; value=6.0; refs: 11e838c73c7941af9417cd281b69fa0e
- **53.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1064; valid=true; value=1.0; refs: 7375f74bab0a47feba6cea852914ccfc
- **53.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1064; valid=true; value=1.0; refs: 2653f0e76e5c4d56962ae72afb745cbc
- **53.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1064; valid=true; value=1.0; refs: 93ac1ae03b7a4b378b7caab66e93451d
- **53.40s | G3** CPU selected wait; obs=gga-1:blarglike:1068; behavior="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:8"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:9e24542afe:pink_drone:8"; visual=unclear; refs: 00d6bdd927a543768790633824be50e3
- **53.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1068; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 93db009e781f4a5b8136aaeb75df34c8
- **53.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=71 (+64 provisional); obs=gga-1:blarglike:1068; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: e492552d481a4f36b03d75fcf473be6c
- **53.53s | G2** Entity state changed: threat moved; state="moved"; refs: c3dcbb2491384bb7a82978930fd61348
- **53.53s | G2** Entity state changed: threat moved; state="moved"; refs: ff916d6a8b3d4ba7b6141ec04d1318c6
- **53.53s | G2** Entity state changed: threat moved; state="moved"; refs: f343500aa4454101939bd621f1ef33f6
- **53.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1068; valid=true; value=5.0; refs: ae3d5ad73e53481c8b73a3e42d403ff8
- **53.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1068; valid=true; value=1.0; refs: 6a049f1ac5dd4ee1b83751db1657a596
- **53.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1068; valid=true; value=1.0; refs: 5c3dc23b48884dfa94106f3ec39d1bde
- **53.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1068; valid=true; value=1.0; refs: 0c787765c4674e688a43f4600c31a701
- **53.60s | G3** CPU selected press_keys; obs=gga-1:blarglike:1072; behavior="follow target:orange battery:primary:entity:1e675e5a64:orange battery:1"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; target_id="entity:1e675e5a64:orange_battery:1"; visual=appropriate; repeated 2 times through 53.8s; refs: dfef775c306c4c619b7c6b570450a634, e991e2af9d4c43e8a3cf2f53fb109c8b
- **53.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1072; expected_effect="avoid threat:pink drone:primary:entity:9e24542afe:pink drone:8"; refs: a04f4aaaa39b41c28f99fb68e54f3556
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1072; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=appropriate; refs: 9f251039862e498da7bcda07271dd86b
- **53.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1068; refs: 3ed1ccbd0ce34f9f8957a74d2c6d5018
- **53.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1072; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: ef74b9b284df4668aaa3ff3a0c8d9477
- **53.80s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; refs: cc5384e1e18248bbb23e10d1054d2450
- **53.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 03930fa03e394fa4bb6f46d77ee81ac5
- **53.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1072; valid=true; value=4.0; refs: ef4180de7f054b93add077cff9856333
- **53.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1072; valid=true; value=1.0; refs: 9cae69080b934acc9d47a627bde23b7a
- **53.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1072; valid=true; value=1.0; refs: ac961dff220144e29cdd6502da97520c
- **53.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1072; valid=true; value=1.0; refs: a08accdb8aa549efb304ebe2e34b7a78
- **53.80s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:1072; refs: 6a112cf6ecb440ef8b227300ea3b5584
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f9137cf28dc14e57845600454fd23682
- **53.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1076; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: e8d1aa4f60e34bb58cad23295d8a8778
- **54.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a581359b78e94e3f879ea5b0ecb4ae68
- **54.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1076; valid=true; value=4.0; refs: a9bb15a58fdf473fa32a64e797aed2c3
- **54.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1076; valid=true; value=1.0; refs: 5ec4887fc2e94154a3849a57bb5f5c99
- **54.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1076; valid=true; value=1.0; refs: d6b36ec823c24df08195d2000dc705c3
- **54.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1076; valid=true; value=1.0; refs: e589e139aad24b058a3a718cc5ef1c05
- **54.00s | G3** CPU selected press_keys; obs=gga-1:blarglike:1080; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then descend the stairs before the ; expected_effect="advance the active objective"; visual=unclear; refs: 5d6217c8f2cb40b5a8f014761ede73ad
- **54.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1080; expected_effect="follow target:orange battery:primary:entity:1e675e5a64:orange battery:1"; refs: 93a77a83f59e4d2f99f8168abeff8d85
- **54.00s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:1076; refs: a1ba94b223f4467199892923372ffc0e
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1080; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 2103641880234879850549c271eb4d84
- **54.00s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:1080; refs: 41f18c388d6e4dc29ec44644d90f036e
- **54.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1080; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 37eb83bcc19a438faf808ec7afbaf87a
- **54.08s | G2** Entity state changed: threat moved; state="moved"; refs: 121f0ea8556c485fa8446d6d4ec5d5a9
- **54.08s | G2** Entity state changed: threat moved; state="moved"; refs: e247553dc8184053b7684e195becc2bf
- **54.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17205c6c93244f0caa3604bd01eba808
- **54.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1080; valid=true; value=2.0; refs: 6f93e56cd64848e0b4bd9a49ae4786e1
- **54.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1080; valid=true; value=1.0; refs: 5cd7f289fd8047beb432efc1fafff0e3
- **54.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1080; valid=true; value=1.0; refs: 298f5780e44346339b63d438f1e934d6
- **54.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1080; valid=true; value=1.0; refs: f124756dbf6e4a069a3455142e129673
- **54.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1084; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 54.8s; refs: 6d4b15dc067a4c1b9d19bbef1f7f49f0, 06ddcdf386dd4d41abece2b0106380a5, 2660037c4f67458e95678d6f6878a674, +1 trace refs
- **54.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1084; expected_effect="follow path:region:primary:general"; refs: 34bca672160e42968eaf8e200719b242
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1084; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 6e4735a3f6f54ff1a4792e18941a6330
- **54.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1084; refs: 146b8ebcaab042bb8cc748ff25f0e13f
- **54.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1084; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 98c471340e7f45f294d5d52feed5cb00
- **54.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 5660d421de514c92ba0c4f16c4a64396
- **54.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4a3ec75f28834732aff34cc99a507f2e
- **54.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1084; valid=true; value=2.0; refs: 9f8505092aaa4e599861e1ca65b7876d
- **54.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1084; valid=true; value=1.0; refs: 444836d33b1a40fb80082c3fda48adb1
- **54.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1084; valid=true; value=1.0; refs: d061037cdfb94c86854258db305ec6ae
- **54.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1084; valid=true; value=1.0; refs: 6694b085cc0c45e4b36ce596084573f2
- **54.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2db3890ef73d40b7a812135184d56c6a
- **54.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1088; refs: be867679b56240b8a4ac3cb43b770e9a
- **54.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1088; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 336d57ab67ce4d899069a33c1b56485f
- **54.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cc85f1c52a744d2ab61598cc8bbe00a3
- **54.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1088; valid=true; value=0.0; refs: 177c4da6b033486db41ea88cd08767ad
- **54.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1088; valid=true; value=1.0; refs: e9b6369c06c1425482dd823f043a26a6
- **54.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1088; valid=true; value=1.0; refs: 8d90cd99fff845e5a6cd6091cefa1831
- **54.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1088; valid=true; value=1.0; refs: 169377ab0e294cc9916f869880bbf231
- **54.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1088; reward=-0.9; refs: 25db62844e934748b4e8336f7e5c1c2b
- **54.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1092; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 55.0s; refs: 73d1792c18f44f7a9d27b4a2957d72f0, 7706314de45c4c81bf06568ff3dc6d34
- **54.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1092; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 54.8s; refs: 093f185784184d2984131988712bb1f6, e14524b3665a4ec9b7f0dd4010aca580
- **54.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1092; refs: 58341464602442fb844ba4096667f706
- **54.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1092; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: fde3a3f4cd7747498e0640a84d1384b2
- **54.61s | G2** Entity state changed: threat moved; state="moved"; refs: fdc4eb51c64948ab8d2b1be8e9247264
- **54.61s | G2** Entity state changed: threat moved; state="moved"; refs: 799529e46e314640816faf3613d759d0
- **54.61s | G2** Entity state changed: threat moved; state="moved"; refs: dd6dd2b69db74f8a97c18c89de34d26b
- **54.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b004e7f4ffbe44d5bd31cd060f05b0c5
- **54.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1092; valid=true; value=0.0; refs: e38065369ac84d508790b8c12e15d9e2
- **54.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1092; valid=true; value=1.0; refs: 6dffc9a6e366487c8efd15a608cf115b
- **54.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1092; valid=true; value=1.0; refs: 4830c74f60c34a858d59f60e7addc423
- **54.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1092; valid=true; value=1.0; refs: 4f7bf12d13de4d9f8d2a710a1d2289fe
- **54.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1096; refs: 0c560c74708e4c6394361b089e4a82f5
- **54.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1096; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 93d630137847422cab900c9f1798c86c
- **55.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1096; valid=true; value=0.0; refs: 56d89f9cbc3d433ea2c81b99bea66e0c
- **55.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1096; valid=true; value=1.0; refs: 7f3bf9a0f91d42d4a2cea5ee43ebaec0
- **55.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1096; valid=true; value=1.0; refs: 8d5b35f7ab754e81a8e6b0ff081c99fd
- **55.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1096; valid=true; value=1.0; refs: c29a9dddda644e4f9e1c9e0fa0201a0c
- **55.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1100; behavior="evade tracked threat"; action={"_entity_semantic_role": "threat", "_entity_track_id": "entity:9e24542afe:pink_drone:8", "_entity_type": "pink_drone", ; target_id="entity:9e24542afe:pink_drone:8"; visual=unclear; refs: 83e2e690f7b645f1bebca130d63784ee
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1100; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 6656821a71bf4d21b852b78194f6f606
- **55.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1100; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: b2f490aa5781466c9e567d4b26be6146
- **55.20s | G4** Physical input dispatched: ArrowRight; action={"_entity_semantic_role": "threat", "_entity_track_id": "entity:9e24542afe:pink_drone:8", "_entity_type": "pink_drone", ; refs: 0fd3a337322e4dbe9d685996cd662e88
- **55.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1100; valid=true; value=0.0; refs: 9f32bcc26c3e4e8c800f5fac977b6562
- **55.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1100; valid=true; value=1.0; refs: 959c27a5ccb14bbcb38684306f2f06a2
- **55.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1100; valid=true; value=1.0; refs: 951b14d1fae244ff9c6beadc559629bd
- **55.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1100; valid=true; value=1.0; refs: 0c7cd4db321e4379b52632c9e182ab0a
- **55.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1104; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 55.4s; refs: e213fb87a6914793be3e055e76cba5c4, bc8aa1a3692b4d7d9f3fa3d4e9a7cef2
- **55.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1104; expected_effect="increase distance from the tracked threat"; refs: 0b5ae73a11c144128b87907779d43ff5
- **55.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1104; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 55.6s; refs: fbbebc44465a4c96af0896a5a0a0841f, 2a4e7fb40cf244ac8fa398646e71798b, c480b635376947e3a9fd868435eca41d
- **55.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:1100; refs: e0910dc2b2444b508fec3c2cb680eed9
- **55.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1104; refs: 753bdb85250c45ff8e57da150641c652
- **55.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1104; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: df749786f3ed45adb509d4c11344ba05
- **55.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 747388e7efd246c4a77b73ff11fc395f
- **55.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1104; valid=true; value=0.0; refs: c6129e655ea847bba93fd11ec78396e8
- **55.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1104; valid=true; value=1.0; refs: ecc6e54d22a94674ac780129c3e1db6e
- **55.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1104; valid=true; value=1.0; refs: 6612c7545fab46e7adcba589e20c71f7
- **55.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1104; valid=true; value=1.0; refs: 1963415fafaa4314949a1359d6cda368
- **55.40s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:1108; refs: bf29646cb1624510b55a1a16dc0a3967
- **55.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1108; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 1a098a4377ae462b8d1a7c9a29e0372e
- **55.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1108; valid=true; value=0.0; refs: ef51a3203f844946aa572a145fa76df5
- **55.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1108; valid=true; value=1.0; refs: b994681dd8b04092b2f045a7265b1948
- **55.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1108; valid=true; value=1.0; refs: de0b65e0b1d348a7b6ff72bb9f97f369
- **55.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1108; valid=true; value=1.0; refs: b797d318ba54451db57f8d1aab830682
- **55.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1112; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: a93873cdd8a84aa6bc83136c4f577f33
- **55.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1112; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 56.0s; refs: 409a3f184efe436f82de57977219c93f, c9c961bd8a8041ac9845f9d8afbd15c2
- **55.60s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:1112; refs: f43a038e4ef1463dba5d277650094206
- **55.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1112; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 78debc63bc014891abce7809c5f2c45c
- **55.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1112; valid=true; value=0.0; refs: ae51a680d60b40afaff34a0cd76176b7
- **55.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1112; valid=true; value=1.0; refs: 3d373d42bfbf4f5c980de4ad7791fd95
- **55.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1116; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 5925c63b12e74b0abdc1efa0d3ebcdf7
- **55.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:1116; state="success"; refs: b1108b18e6ee432eaed971adbe228013
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1116; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 32e8f87867854d379db631bbdfdf92c6
- **55.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1116; refs: bab8521ecb644b15ba8f02a4d116cdc0
- **56.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 4b0900874dd8423b9d0cfff1728577f0
- **56.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1120; reason="lifecycle_epoch_or_applicability_changed"; refs: 6b4075fdf1b14c76893bc1782f4f7389
- **56.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1120; reason="lifecycle_epoch_or_applicability_changed"; refs: d5702069dce147cba53613d3e3a3ae44
- **56.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1120; reason="lifecycle_epoch_or_applicability_changed"; refs: 8e5c6d1aaee249a781244720842a05e9
- **56.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1120; reason="lifecycle_epoch_or_applicability_changed"; refs: 092cf9768cac4912a35caf2d131b27f4
- **56.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1120; reason="lifecycle_state_not_applicable:success"; refs: f83ec70c5ceb470b9b1ef5115f052b8d
- **56.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1120; reason="lifecycle_state_not_applicable:success"; refs: f72a5ca410f74c2bb1ce71ad78190217
- **56.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1120; reason="lifecycle_state_not_applicable:success"; refs: d2c5d1a830854b82b0874db0767a8d27
- **56.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1120; reason="lifecycle_state_not_applicable:success"; refs: 0ff1b858c13f4f0aa4c1e596928c7403
- **56.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1120; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 56.6s; refs: 472f5609758d4374992f71f80c0b30fc, ed5476615e8a48d49407e745e3970753, f36408ce3abe47c9bd0473014792102c, +1 trace refs
- **56.00s | G2** Lifecycle success; obs=gga-1:blarglike:1120; state="success"; refs: 91d63e4174834572be1f78466e0aa495
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1120; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 56.8s; refs: 012e0fbece80432081ae6c883215d8a2, 8aec1fdfa6ab4d68bae932312fa00711, e9d3ee0a55214339b797b217af62ce90, +2 trace refs
- **56.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1120; refs: 8b1505caff1d484d96f53ce3c943a26c
- **56.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1120; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: acaa2e90cddc4e31adca7a1302694e96
- **56.20s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1120; valid=true; value=true; repeated 5 times through 57.0s; refs: 162814c83a244b638a4eddf28b6809ad, bd5c46a40fcf49fda0efc3ece153d486, 33a598c2017f49fc931b69b37f672905, +2 trace refs
- **56.20s | G5** reward.objective_event: mission_success; obs=gga-1:blarglike:1120; reward=1.0; refs: 7631c78c04774a21880747226ffd231e
- **56.20s | G2** Lifecycle success; obs=gga-1:blarglike:1124; state="success"; refs: c41e79f210df4fbd9580553433ca74c7
- **56.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1124; refs: 5ddffdd2559c4ed0b9c4f7435a226abe
- **56.40s | G2** Lifecycle success; obs=gga-1:blarglike:1128; state="success"; refs: 63e56e2e6c6442e9883ad6951a60a93e
- **56.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1128; refs: a6aa3883d6f243829a860ce11740fe20
- **56.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1128; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: dc0fb6f59beb42ee82b2f91ac5c2a8dc
- **56.60s | G2** Lifecycle success; obs=gga-1:blarglike:1132; state="success"; refs: 1c56e6784c9a4a4481729eeac4d86ffe
- **56.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1132; refs: 4e2a15adb50a4958bd19dd3f445d71fb
- **56.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1132; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: a8be2e9f2ba94892812f50ddc1275989
- **56.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1136; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 16 times through 59.8s; refs: 2a10c9b4e28e41c3b3b5f2b87f58ba95, 9e921593b68c4211b90fb90aea233203, 19cca714392d4ecaa75287ac29c53451, +13 trace refs
- **56.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1136; expected_effect="produce the documented effect of ArrowDown"; refs: cd0ee309eea2484b9f74f3e62b372bc1
- **56.80s | G2** Lifecycle success; obs=gga-1:blarglike:1136; state="success"; refs: f272ad88f54642da84d889a1c9096e25
- **56.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1136; refs: ccd425000a9247668d890652e509ed85
- **56.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1136; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: a059706426a145a0962409b1f1f0b2f9
- **57.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1140; state="uncertain"; refs: 7782fe71978c4388b29b2bd4ef530bae
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1140; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 15 times through 59.8s; refs: cfb56c5707ea4cf185ae9ce3356c2c3c, f050b1d3209f4332a08952ba7f8cedb1, 09073cad8d1c4980a04b6830074e08c8, +12 trace refs
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: 50cd7b2a2fef45d88c910137ec148803
- **57.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1140; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 264b7d93ce8b4ff592a89da7559d9475
- **57.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 5cda19c0522d414cb86c9a2bc3f3d411
- **57.20s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1144; reason="lifecycle_epoch_or_applicability_changed"; refs: 0816d85770514c148e772310fc115742
- **57.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1144; reason="lifecycle_state_not_applicable:uncertain"; refs: 8b3154dd8d334038b32f11bcc0d2c2d1
- **57.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1144; reason="lifecycle_state_not_applicable:uncertain"; refs: 7d1d6ad6348f461faa854041f81efc57
- **57.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1144; reason="lifecycle_state_not_applicable:uncertain"; refs: 29dd50fc7d864de89216e479f769b174
- **57.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1144; reason="lifecycle_state_not_applicable:uncertain"; refs: 03d96f0167394fb6a62f09007d2a9448
- **57.20s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1144; reason="lifecycle_state_not_applicable:uncertain"; refs: 1add25ce299849088596548a8d57bb70
- **57.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1144; state="uncertain"; refs: 8efd7d25226242b9be17cbe1db24c48f
- **57.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1144; refs: 114341064a6249a5a2b655222f2490c7
- **57.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1144; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 49c7e615e9c6452a87dcb951d9157058
- **57.21s | G2** Entity state changed: player missing; state="missing"; refs: 3acf7d3f667e4e0fba5a0a034651b44b
- **57.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1148; expected_effect="produce the documented effect of ArrowLeft"; repeated 7 times through 59.8s; refs: fde65b5943e648c9b30eeaba0a4ffc11, b142b0a0ca604180ad0ea94631bf01f8, 533b76c754c94f6e97653cc80c69b3f9, +4 trace refs
- **57.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1148; state="uncertain"; refs: 03a88c1f420242878cc08bc6ad687602
- **57.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1148; refs: cfacbc7db0e544ed9b74807ec9b99d23
- **57.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:1148; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: d1e2acfb83714bb690a3929188393917
- **57.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1152; state="uncertain"; refs: 2118523026d5468bba6238fba9bd7e2e
- **57.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1152; refs: a5a1ead8e4204830a80809588f4efe56
- **57.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:1152; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 8aaabd35829c42c38d4461d6e8753d21
- **57.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1156; state="uncertain"; refs: 765734741ab64172a1be2f874239fd70
- **57.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1156; refs: 46c58280dfb24d8caff300838537d3a9
- **57.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1156; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: ddd1b8bafaef4c3597c520802a87eed3
- **58.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1160; state="uncertain"; repeated 10 times through 59.8s; refs: 7f4495aad51f46d1905745c5bf9cae5b, b4250be93f56472e9e5a14b01549cc83, 5924a764805c4acb8daf16f5a83a365c, +7 trace refs
- **58.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1160; refs: da9a4f51bc6d4c6e90f339e86039981c
- **58.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1160; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 02ae995f7d4541be9966ea70d8a02f60
- **58.07s | G2** Entity state changed: player appeared; state="appeared"; refs: d86e4e5d0d2f4b95944db4595d77b1ff
- **58.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1164; refs: 38974c3e0383457aa4b57d865fe61c5c
- **58.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1164; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 55143b2f9fee42c5bc6a4f42df6048d0
- **58.34s | G2** Entity state changed: player moved; state="moved"; refs: a209b714af7b4d778ae00f4d23488d77
- **58.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1168; refs: e2564cd3921846ab91a50a7b39701b4d
- **58.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1168; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 8f4af9a665a140b3b7a8cdee292321b3
- **58.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1172; refs: d774901dcb8a46f184a87b3169a833c1
- **58.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1172; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: ff500b71a7af42bda187126be921b735
- **58.62s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 58.896902611944824s; refs: 4a97c8ec1f96495d8c2a56380db7baab, 854f58e8059f4cb981933670684f05cb
- **58.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1176; refs: 402ab451824c4a67b977ec88b55f4b12
- **58.80s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1176; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 3947ec1b674a41b487c8182bc0417747
- **59.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1180; refs: e608f9205b9e4e73888bd5539ceaac9d
- **59.00s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1180; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 58b71fd1ff5b4ed5b33de3beb1d60a49
- **59.16s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 59.426225131959654s; refs: 239d9b24c4eb484a9342110fbcc6d4a8, 058e14a38ef3474cbd35c0fd98be53cb
- **59.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1184; refs: f40ad32f3ce24951a2ed790c2e2babc7
- **59.20s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1184; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: df494d4244254be4bd2d6b264d0602ef
- **59.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1188; refs: c13e654caf6c4c8cbcc614be99098380
- **59.40s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1188; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: 4f24363718e0400385ab6e4f57f38a35
- **59.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1192; refs: 1c6c1d1772e84676a5b9c89246b57f91
- **59.60s | G2** Spatial snapshot changed: player=entity:52a8d955bb:yellow_robot:4, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1192; player_track_id="entity:52a8d955bb:yellow_robot:4"; player_identity_confidence=0.99; entities=[]; refs: afddfde7f4614743b41a2e874f772847
- **59.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1196; refs: 30ec7fa0e8ed4f908116542026a19259
- **61.64s | G2** Entity state changed: threat appeared; state="appeared"; refs: 6f75feb7dd7340beb44c90dd1addc57d
- **61.64s | G2** Entity state changed: threat moved; state="moved"; refs: 57e10e7cb6ea446fb22bb1aef4fd903d
- **61.64s | G2** Entity state changed: threat appeared; state="appeared"; refs: 63d2d0ec9dfe47e4ad357838384a5eba
- **61.64s | G2** Entity state changed: threat missing; state="missing"; refs: b43d0d8bdffb41ac931f9f4aa187aced
- **61.64s | G2** Entity state changed: threat missing; state="missing"; refs: fe21dc6c901b4b558a1cb72da89ae065
- **61.93s | G2** Entity state changed: player moved; state="moved"; refs: c61e706ae42448b7a92326b213e2aac8
- **62.19s | G2** Entity state changed: threat moved; state="moved"; refs: 26a5c8c821b941d3b6148a8f2b7fd02b
- **62.19s | G2** Entity state changed: threat moved; state="moved"; refs: 24179b5e6c2a4fd5b1ef41a8e4f119fc
- **62.19s | G2** Entity state changed: threat moved; state="moved"; refs: 44caee7b6de3432b808c4f0feaa30141
- **62.47s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:944; changed_cpu_decision=true; visual=unclear; refs: d5c648c938e94f418f4ba67225172008
- **62.75s | G2** Entity state changed: threat moved; state="moved"; refs: 6fa19a75ed684db19e3b9161cb70b878
- **62.75s | G2** Entity state changed: threat moved; state="moved"; refs: 3346c87f27564eeab8108df70361449f
- **62.75s | G2** Entity state changed: threat moved; state="moved"; refs: 00b4373ac756432db7c03a5f9ceef99f
- **62.75s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 63.02775646094233s; refs: 160980ab7df94e8f9391a8c80b825f19, eaa71e1aa66f4fe19c462e64132bd89f
- **63.28s | G2** Entity state changed: threat moved; state="moved"; refs: 3c124db6547e477caf6e27eac37dabc2
- **63.28s | G2** Entity state changed: threat moved; state="moved"; refs: fedc194ebbff4bb889729739e2a6b5fb
- **63.28s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 2dac0689209447859644d95532f552c0
- **63.28s | G2** Entity state changed: threat missing; state="missing"; refs: 2c398696604d4d29aefcffd2e558a059
- **63.85s | G2** Entity state changed: threat moved; state="moved"; refs: 1610a43e19b848feb6d0fb6329cd73ea
- **63.85s | G2** Entity state changed: threat moved; state="moved"; refs: a7285967239e406e8cd1a35e5b35f7fa
- **63.85s | G2** Entity state changed: threat moved; state="moved"; refs: bac33c6f4a1e4be894b19b781a05e8ab
- **64.13s | G2** Entity state changed: player moved; state="moved"; refs: 39871cbb6fda40fa827ba8dc1c0eee62
- **64.41s | G2** Entity state changed: threat moved; state="moved"; refs: 735cae9062434058bc61444d27143520
- **64.41s | G2** Entity state changed: threat moved; state="moved"; refs: 36049b49c2504c18a5dcf297947ad2e9
- **64.41s | G2** Entity state changed: threat moved; state="moved"; refs: c21d06bc0f2e4b99bef58e9996677f5f
- **64.42s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 64.67756490490865s; refs: ee63759483cb47bfa88d798b998f8ac4, a9aa3209a8c14f4a83eb2856397c10b8
- **64.95s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: d65841bc50ec471e8a7a837cbb1bad7f
- **64.95s | G2** Entity state changed: threat moved; state="moved"; refs: fc6e96a2e17a4c50aa0cc50f9c740a12
- **64.95s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 65c31c8c2f344b81b98b5fa3d4068c26
- **64.95s | G2** Entity state changed: threat missing; state="missing"; refs: b724760a01dc42739b329199dbdfe4a1
- **64.95s | G2** Entity state changed: threat missing; state="missing"; refs: 03b9932aedea4270981025fbdcf85d32
- **65.51s | G2** Entity state changed: player moved; state="moved"; refs: f5ed6e5bd0514a94b42220705700893f
- **65.78s | G2** Entity state changed: threat moved; state="moved"; refs: 58db1bc627764354828b5b79f0e6ead7
- **66.33s | G2** Entity state changed: threat moved; state="moved"; refs: ea3d23c9b3814586b0caa77f23b3f2c5
- **66.33s | G2** Entity state changed: threat moved; state="moved"; refs: 1dd92c9b695f4ecebc71cc60e7f35219
- **66.34s | G2** Entity state changed: player moved; state="moved"; refs: 060697bc4a664dcb903e7972a78794ec
- **66.61s | G2** Entity state changed: threat moved; state="moved"; refs: f6ef0c6fb28b44dcb170188cba0fe045
- **66.61s | G2** Entity state changed: threat moved; state="moved"; refs: 6b8ea046eebb47babb95905c8d3ff147
- **66.61s | G2** Entity state changed: threat moved; state="moved"; refs: 9c948dc932284e95bb526c4adc8becf2
- **67.72s | G2** Entity state changed: player moved; state="moved"; refs: 6b29bd55f5fb4c93bf8ac83312aca273
- **68.01s | G2** Entity state changed: threat moved; state="moved"; refs: a8bc66d72f664f2fab47fdf98e8e4f13
- **68.01s | G2** Entity state changed: threat moved; state="moved"; refs: 2080e863a62e4e97b63aeedc74195823
- **68.01s | G2** Entity state changed: threat missing; state="missing"; refs: 4e16022fd3e745fd9c000cdac44216b9
- **68.28s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 69.1117521849228s; refs: d00e4119bb7c434ea7e960d963a716f7, 9e3ecd06b76543f1b01dcb1fb699315f
- **68.56s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 864abec7e85648e79cc18dca1d609664
- **69.39s | G2** Entity state changed: threat moved; state="moved"; refs: 909f45e58408492eb6c0d60a869fc2eb
- **69.39s | G2** Entity state changed: threat moved; state="moved"; refs: 1ed0695507bc479e9e7b7437e5d60ed7
- **69.39s | G2** Entity state changed: threat moved; state="moved"; refs: f5ee5e3fa24641aca92550fcf03bdd48
- **70.28s | G2** Entity state changed: threat moved; state="moved"; refs: 178ccfdc3f5c4ebfb8205b56ad617db1
- **70.28s | G2** Entity state changed: threat appeared; state="appeared"; refs: 70804612489142a0bc7a3d754ae2689d
- **70.28s | G2** Entity state changed: threat missing; state="missing"; refs: 9cd41563464d4cfaabdc5ceaeebfe33e
- **70.84s | G2** Entity state changed: threat moved; state="moved"; refs: 574e62bfd64849ef8c5da915af3e0059
- **70.84s | G2** Entity state changed: threat moved; state="moved"; refs: c44ca289d6064143a443e0d00c86f217
- **72.54s | G2** Entity state changed: player moved; state="moved"; refs: 4e19c43c0b3c4431b86acea420a86da8
- **73.11s | G2** Entity state changed: player moved; state="moved"; refs: 4788964c15b74dd1b61604437e49b4de
- **73.11s | G2** Entity state changed: threat moved; state="moved"; refs: 2603e835935c4f568c0b122c58a825f3
- **73.11s | G2** Entity state changed: threat moved; state="moved"; refs: dd95e1051266452b9a8ee3e370a9dfd9
- **73.11s | G2** Entity state changed: threat missing; state="missing"; refs: cad29be568df446fa11ff6f24bf184ea
- **73.95s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 235ecd7c8ecd4fb994ef1f85b5333cbf
- **76.82s | G2** Entity state changed: player missing; state="missing"; refs: 63ba851153184dc3932b96f63290a7ed
- **77.55s | G2** Entity state changed: player appeared; state="appeared"; refs: 0a6f5fdf3b3c42bfb68d096ff880607a
- **80.58s | G4** Inputs released during interruption; refs: 5dda4b4531944f70994446747497cb2e

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 5 | 0 | 1 | 2 | 2 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | inappropriate | ineffective | 0.82 | associated | `19869de634534261be507ae67ee7fafd` / `gga-1:blarglike:1008` | Pre-action frame 1008 places the player above-right of a nearby drone; the selected downward direction heads toward it. Frame 1012 shows no clear separation. The named target track cannot be independently matched to a particular visible drone from the supplied evidence. | 8034622e7672490baafdf8a47948d240, 19869de634534261be507ae67ee7fafd, 9b2ffe2d4aa5491193af398081e16c22, execution:a4a34178438f42eeb71128a4f3aab372, episodes/gga-1:blarglike/screenshots/frame-000001008.jpg, episodes/gga-1:blarglike/screenshots/frame-000001012.jpg, episodes/20261209_0638_r01_01_blarglike_blarglike/screenshots/frame-000001008.jpg, episodes/20261209_0638_r01_01_blarglike_blarglike/screenshots/frame-000001012.jpg |
| blarglike | cpu | inappropriate | erroneous | 0.94 | associated | `c7e534cd251a4c2c88965d5af87c796c` / `gga-1:blarglike:536` | Both frames visibly show battery 0 and the mission-success banner; no visual transition out of the terminal state is present. | dac16357101c4a3c9730aae3ce05c97e, 01a8504dbd7748a9a2275fd078e0ac39, c7e534cd251a4c2c88965d5af87c796c, execution:0ac87f14e79b4600a0a08dbc176f1373, episodes/gga-1:blarglike/screenshots/frame-000000536.jpg, episodes/gga-1:blarglike/screenshots/frame-000000540.jpg, episodes/20261209_0638_r01_01_blarglike_blarglike/screenshots/frame-000000536.jpg, episodes/20261209_0638_r01_01_blarglike_blarglike/screenshots/frame-000000540.jpg |
| blarglike | cpu | inappropriate | erroneous | 0.93 | associated | `693163a2e1874f58a2671dd2282780b1` / `gga-1:blarglike:548` | Pre- and post-action frames both display mission success and battery 0. The frames do not show a return to active play. | d3f8a964fe3742959f4080708778b970, 2aa939ca252546fb993f00d337ce3987, 693163a2e1874f58a2671dd2282780b1, execution:e0d267511d0048ce8b8f39c82fb557df, episodes/gga-1:blarglike/screenshots/frame-000000548.jpg, episodes/gga-1:blarglike/screenshots/frame-000000552.jpg, episodes/20261209_0638_r01_01_blarglike_blarglike/screenshots/frame-000000548.jpg, episodes/20261209_0638_r01_01_blarglike_blarglike/screenshots/frame-000000552.jpg |
| blarglike | cpu | appropriate | inconclusive | 0.78 | unresolved | `dfef775c306c4c619b7c6b570450a634` / `gga-1:blarglike:1072` | The player and orange battery are visibly separated in the pre-action frame; the selected left-and-up direction heads generally toward the battery. The post-action frame shows no clear position change. | 46bd8fa39f7942249ca7dc35f836ef97, 4df22e09bbfa4e38946285ddb04bd133, dfef775c306c4c619b7c6b570450a634, 40ca6ebe9fb14db492607e351fe4b3b4, execution:a5f93b4cc24d4fe5aef779561c0f8ce9, episodes/gga-1:blarglike/screenshots/frame-000001072.jpg, episodes/gga-1:blarglike/screenshots/frame-000001076.jpg, episodes/20261209_0638_r01_01_blarglike_blarglike/screenshots/frame-000001072.jpg, episodes/20261209_0638_r01_01_blarglike_blarglike/screenshots/frame-000001076.jpg |
| blarglike | cpu | appropriate | inconclusive | 0.77 | unresolved | `90981f5906944cda93c1a736b38bc231` / `gga-1:blarglike:980` | The selected direction is generally toward the visible battery in the pre-action frame. The post-action frame shows no clear player displacement; the pair cannot establish an action effect. | feee426f6a3a4f0b85034b29b0df8cbd, ed7629bd81254b958d29769d6fe8c824, 90981f5906944cda93c1a736b38bc231, 2437c829f71c4e3ca76bc91b603ccc40, execution:5d424c2d0b404b03b804ff96e435835b, episodes/gga-1:blarglike/screenshots/frame-000000980.jpg, episodes/gga-1:blarglike/screenshots/frame-000000984.jpg, episodes/20261209_0638_r01_01_blarglike_blarglike/screenshots/frame-000000980.jpg, episodes/20261209_0638_r01_01_blarglike_blarglike/screenshots/frame-000000984.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 1, "failed": 0, "incomplete": 1, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 1, "timed_out": 1}

Classification freshness: `current`; classification duration: `160.8s`; investigation duration this resume: `519.165s`; cumulative investigation duration: `519.165s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1137.919s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V887-01 | complete | complete | 101.918 | 200.0 |  |
| V10243-01 | incomplete | incomplete | 91.286 | 200.0 |  |
| V10243-03 | timed_out | timed_out | 200.121 | 200.0 | TimeoutError: investigation exceeded 200.0s wall-clock budget |
| V889-05 | complete | complete | 125.84 | 200.0 |  |
| V10243-02 | deferred | None | N/A | N/A |  |

Codex reported 5 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


