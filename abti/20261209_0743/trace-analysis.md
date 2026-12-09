# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.50", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 94.60089495405555, "source_observations_complete": true, "updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d2d19657451e4b96a6f2fee73becdbea` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dd7754bc60004829ad9061987b3cc440` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `761a069132bd477aa923bc46bd551588` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `726744b86c85480eba0e7c07aa069409` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ede4c7208ca3455d82fce8e0799ec5f2` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0a5e156daee4466d845c47e13c257d1a` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `39a1078590ad40839b05ea2f17989351` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a1d647acf73a472298a140410ac92088` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a0778338eed74ed6ac967fdf0453a2ed` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `932f84a65ce24bf79d9f1dc148636610` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c99cfbaccde34cc9b368e5608ca695fa` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6857b467b907444fabe1668912c48386` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 27, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 35, "motion_identity_observations": 23, "physical_input_events": 234, "semantic_identity_observations": 35, "spatial_updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9cb8ff47583b43e1880ae8333d0047e4` at `29.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `56d049a4fce94e3cab1a46dc3bb00f53` at `29.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `611ab35526bd4c5eb29c01712d703b27` at `29.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a1f17270837e4e389477e7a4f2930390` at `30.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `60bf667fc72c49f887cfe3469573dae8` at `30.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `64c0877b213b49fc8215c21e9fd3e7c1` at `35.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8b06b18aa4ba42f8997c5651dabdf9b5` at `35.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0722b4926c3a4294835d3de2c63a9cb9` at `35.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f0f729114b974d6fa48e96485a1a061b` at `36.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6b476eacf6c34266a5d6bb80d6ae71d9` at `36.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `191c8f8a45244408b72a229b7125110b` at `36.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b3cbe17215124997b055e00bb077f0b2` at `37.2s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261209_0743_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.49"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6415, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 6, "samples": [6.769126056926325, 25.995948922005482, 7.658255810965784, 7.5815179800847545, 5.9839919049991295]}, "macro_acceptance_attempts": 2, "macro_compilation_attempts": 2, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 2, "macro_typed_compilation_successes": 2, "macro_validation_attempts": 2, "macro_validation_successes": 2, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 2, "macros_interrupted": 0, "macros_rejected": 2, "model_calls": 7, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 2, "macro_scene_or_episode_invalid": 2, "response_parse_error:controller_development response must be an object": 2}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2290, "prompt_tokens": 162215, "total_tokens": 164505}}, "bytes_written": 22822932, "dropped": 0, "dropped_essential": 0, "events": 6353, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00022230693139135838, "instrumentation_overhead_s": 1.2158926425036043, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 20, "saturation": 0, "serialization_s": 0.22675892792176455, "total_instrumentation_overhead_s": 1.2158926425036043, "trace_bytes": 22822932, "trace_writer": {"bytes_written": 22822932, "dropped": 0, "dropped_essential": 0, "events": 6353, "flush_complete": true, "flush_duration_s": 0.00022230693139135838, "instrumentation_overhead_s": 1.2158926425036043, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 20, "saturation": 0, "serialization_s": 0.22675892792176455, "total_instrumentation_overhead_s": 1.2158926425036043, "trace_bytes": 22822932, "write_errors": 0, "writer_busy_s": 1.2449218063848093, "writer_terminated": true, "written": 6353}, "write_errors": 0, "writer_busy_s": 1.2449218063848093, "writer_terminated": true, "written": 6353}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.076607, "p95_s": 0.0877, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.01574777098053223, "p95_s": 0.019294188008643687, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.113695, "p95_s": 0.1332, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 1, "trace_errors": 1}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d2d81b6a388a497eaca2632e2766816f` at `27.6s`.

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure or response parsing failure occurred during gameplay.
Value: `{"completed_requests": 6, "failed_requests": 1, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 7}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e018b4c5c6574d8ebbeb9c852602b204` at `81.47655309096444s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.32281694503035396 s; successful requests 295/295; stage samples 1168.
Value: `{"recommendation_age_s": {"count": 283, "mean": 0.29479335351434105, "p95": 0.32281694503035396}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 283, "mean": 0.29479335351434105, "p95": 0.32281694503035396}, "inference_s": {"count": 295, "mean": 0.08257801754368564, "p95": 0.197977478033863}, "preprocessing_s": {"count": 295, "mean": 0.033193328120682576, "p95": 0.07915052003227174}, "queue_s": {"count": 295, "mean": 0.04018308789058889, "p95": 0.09058501000981778}}, "submitted": 295, "successful": 295}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 1, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 283, "selected": 1, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 7, "responses": 7, "unmatched": 0}`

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
Value: `{"blarglike": {"decision_count": 296, "lifecycle_samples": 296, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 234, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 295, "cpu_suppressed_by_lifecycle": 65, "dispatched_actions": 234, "effective_actions": 236, "physical_inputs": 234, "selected_action_decisions": 236, "selected_decisions": 296}}`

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
Value: `{"deadline_comparisons": 6, "games": {"blarglike": {"count": 6, "median_s": 7.1753219999999995, "p95_s": 25.995949}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 7.119071083958261}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.2121212121212122, "lifecycle_s": 59.4, "observed_s": 12.600000000000005}}`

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
Value: `{"gga-1:blarglike": 7.119071083958261}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261209_0743_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 6.845810758997686, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.014688213006593287, "provisional_before_first_decision": true, "request_id": "aff7c7b5c93e4d4095546abf4ee72804", "stage_timings_s": {"commit_s": 0.059521937975659966, "eligible_wait_s": 0.000840308959595859, "inference_s": 6.769126, "request_preparation_s": 0.00023385894019156694, "route_to_request_created_s": 0.0012949139345437288, "scheduling_s": 0.013379222946241498, "validation_s": 0.00046807003673166037}, "validated_objective_delay_s": 6.8442969439784065}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 219, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261209_0743_r01_01_blarglike_blarglike", "guidance_event_id": "1a84213613234aabb2721ef2b3181530", "guidance_request_id": "aff7c7b5c93e4d4095546abf4ee72804", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0743_r01_01_blarglike_blarglike", "guidance_event_id": "334cf3db41744c04a75ea5b4c30862e1", "guidance_request_id": "aff7c7b5c93e4d4095546abf4ee72804", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0743_r01_01_blarglike_blarglike", "guidance_event_id": "709a364d87ad4a17bed8a68bd4fb0108", "guidance_request_id": "aff7c7b5c93e4d4095546abf4ee72804", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0743_r01_01_blarglike_blarglike", "guidance_event_id": "76f2a72a9fa54c0e96fe6ca84f22f046", "guidance_request_id": "aff7c7b5c93e4d4095546abf4ee72804", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0743_r01_01_blarglike_blarglike", "guidance_event_id": "a5f1e0ade6d44e529e4c0ee048014893", "guidance_request_id": "aff7c7b5c93e4d4095546abf4ee72804", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1a84213613234aabb2721ef2b3181530` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `334cf3db41744c04a75ea5b4c30862e1` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `709a364d87ad4a17bed8a68bd4fb0108` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `76f2a72a9fa54c0e96fe6ca84f22f046` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a5f1e0ade6d44e529e4c0ee048014893` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b5a44b39475f46e185796438771a5f0e` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6a07021160af4c43b752d4946362042d` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9f2641a1fd2a419fad24d05c540881be` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5d8089986efe43688b6084bb3011991b` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cd2fe5b533bc40b88c5c08653cca7fac` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c67989d0fdbb4dd6a6fbbcbfa56ad94b` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `34f197e8b9fa4a29a12d3a8d04a29a54` at `7.8s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 248}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 3}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 3, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 252}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 3, "pairs": 0, "reward_events": 3, "score_samples": 61, "uncertain_measurements": 0}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 399, "malformed": 0, "scene_transitions": 0, "trial_events": 399}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 297 | 218.713 | 0.009705508646385913 / 0.01231213693972677 | 297 / 0 | 231 / 65 | 0 | 0 | 231 / 0 | 234 | 0.23763240868639615 / 0.2641317790839821 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 297 (100.0%) |
| Tactical LLM | 295 | 217.24 | 0.116792881499455 / 0.2608017979655415 | 295 / 0 | 1 / 282 | 8 | 0 | 0 / 0 | 1 | 0.24537370004691184 / 0.24537370004691184 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 283 (100.0%) |
| Strategic LLM | 7 | 5.155 | 9.706321 / 25.995949 | 5 / 1 | 3 / 0 | 0 | 0 | 1 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 1 (14.29%) / 6 (85.71%) |

Physical execution owners (from confirmed action feedback): {"cpu": 234}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 297 | 0.009705508646385913 / 0.01231213693972677 | 297 / 0 | 231 / 65 | 231 / 0 | 234 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 297 (100.0%) |
| Tactical LLM | 295 | 0.116792881499455 / 0.2608017979655415 | 295 / 0 | 1 / 282 | 0 / 0 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 283 (100.0%) |
| Strategic LLM | 7 | 9.706321 / 25.995949 | 5 / 1 | 3 / 0 | 1 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (14.29%) | 6 (85.71%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/297 | 0.0% | no attributable action-effect or objective-progress evidence (297) |
| Tactical LLM | 0/283 | 0.0% | no attributable action-effect or objective-progress evidence (275); recommendation rejected without an execution outcome (8) |
| Strategic LLM | 1/7 | 14.3% | valid guidance was accepted/influential but no attributed action outcome is available (3); no accepted, applicable guidance influence record (3) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 146 | 145 / 1 | 130 | 130 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 3 | 104 | 104 | 1.0 | 0 |
| 60.0–81.47668938699644 | 0 | 0 / 2 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `f614f581c47a405fa1ca658c7df15ae2` |
| 1.2 | 0 | 0 | 0.0 | 0 | `71d7fcbae3e44140a4ba4b8a2aabf9ef` |
| 2.2 | 1 | 1 | 0.0 | 1 | `5752c84fb8bc4a94b7af947ed4932a01` |
| 3.2 | 1 | 1 | 0.0 | 0 | `5130c5e0316b4294afce9b34de58d616` |
| 4.2 | 1 | 1 | 0.0 | 0 | `d4d6d10772474e77adfcce1f2fdfde68` |
| 5.2 | 1 | 1 | 0.0 | 0 | `8b0e5242283a41d6b4f89341d6dfb375` |
| 6.2 | 1 | 1 | 0.0 | 0 | `4dd95025ab2e45deb25a798c432e7d65` |
| 7.2 | 1 | 1 | 0.0 | 0 | `16d80bb55f0d4ec0b690e6e23e1febe7` |
| 8.2 | 1 | 1 | 0.0 | 0 | `b307998540c6411b96d15834039bbac1` |
| 9.2 | 1 | 1 | 0.0 | 0 | `e7503435b9a847cea4544b380f6ccecc` |
| 10.2 | 1 | 1 | 0.0 | 0 | `f31c0f04af5140168f77ae970edf803e` |
| 11.2 | 1 | 1 | 0.0 | 0 | `e762c9660a99416497b54fa35eb85d23` |
| 12.2 | 1 | 1 | 0.0 | 0 | `5403109b62e241409f3ad13278365118` |
| 13.2 | 1 | 1 | 0.0 | 0 | `dd1eaf842cf94c3a9f95ae06efc0bc44` |
| 14.2 | 0 | 1 | 0.0 | -1 | `2e2510947ba34496b36a955e3fc822f8` |
| 15.2 | 0 | 1 | 0.0 | 0 | `61d270deb11243cfa3f15750c4392be8` |
| 16.2 | 1 | 1 | 0.0 | 1 | `e85f8b36567340da8a48c54a1f00fa07` |
| 17.2 | 1 | 1 | 0.0 | 0 | `105ae102cb8f497f98a770998a36f98e` |
| 18.2 | 1 | 1 | 0.0 | 0 | `d39d60d14b4742929d11a3d29fa2aba8` |
| 19.2 | 1 | 1 | 0.0 | 0 | `e4b75f2699464aecaabc299778fe675c` |
| 20.2 | 1 | 1 | 0.0 | 0 | `6e5eea3eb5e44bb1ba872a76b8c6ce5b` |
| 21.2 | 1 | 1 | 0.0 | 0 | `f2f0cabf8a2d467291d29841db13ba24` |
| 22.2 | 1 | 1 | 0.0 | 0 | `0f08eec3038c42c58a4f719013314805` |
| 23.2 | 1 | 1 | 0.0 | 0 | `6b1a11dd21cb4abe94a75b22cca1bd6f` |
| 24.2 | 1 | 1 | 0.0 | 0 | `24e28f840e144c9f960c3c32cf072982` |
| 25.2 | 1 | 1 | 0.0 | 0 | `4a923442d9b24992aa8b1bcef0ddaa25` |
| 26.2 | 0 | 1 | 0.0 | -1 | `b8d1a236ea414e47a190cd449b52bd60` |
| 27.2 | 0 | 1 | 0.0 | 0 | `525be229e0fc4bea9d2a0cd5437813fe` |
| 28.4 | 1 | 1 | 0.0 | 1 | `88a6292a2541407d81eefffacd338595` |
| 29.4 | 1 | 1 | 0.0 | 0 | `2f089a1437c844c98efd66031d462040` |
| 30.4 | 1 | 1 | 0.0 | 0 | `d88da7dcf3774efc9b9383d417c9d2b6` |
| 31.4 | 1 | 1 | 0.0 | 0 | `4f0b5fffe2d947e3ac4f9e13db702f36` |
| 32.4 | 1 | 1 | 0.0 | 0 | `61fb0e19468446e6b22a407d7906451a` |
| 33.4 | 1 | 1 | 0.0 | 0 | `1542fa19a7104f0881b54a76b12b7716` |
| 34.4 | 1 | 1 | 0.0 | 0 | `6c7899e5417a4feaa7f97b748528a4f2` |
| 35.4 | 1 | 1 | 0.0 | 0 | `db1ea011dc304b74aced8d91f0bb74a1` |
| 36.4 | 1 | 1 | 0.0 | 0 | `029ba26006eb4d9cae7712c7701f8577` |
| 37.4 | 1 | 1 | 0.0 | 0 | `f41ae610bd3c4001a3347a63e8d8496c` |
| 38.4 | 1 | 1 | 0.0 | 0 | `26f0615b90fb4336b3e61a83e70b5a7d` |
| 39.4 | 1 | 1 | 0.0 | 0 | `4b631a69e2184a6aaa257e0310e05eb8` |
| 40.4 | 0 | 1 | 0.0 | -1 | `045acf18eaa14368b9da56bda1703b93` |
| 41.4 | 1 | 1 | 0.0 | 1 | `4538819a1d7d475a9ab8dbbc255d1669` |
| 42.4 | 1 | 1 | 0.0 | 0 | `86400387218a4b62888ffd5a119bf5c7` |
| 43.4 | 1 | 1 | 0.0 | 0 | `be84888d0f7b4cd9840c4c8363bdba0b` |
| 44.4 | 1 | 1 | 0.0 | 0 | `e0027555ef17427f9a929648f59a9a68` |
| 45.4 | 1 | 1 | 0.0 | 0 | `9997056032ac4bfcb088c53755dd3820` |
| 46.4 | 1 | 1 | 0.0 | 0 | `ffcc3292d7e3465ea6b2837cfff37e19` |
| 47.4 | 1 | 1 | 0.0 | 0 | `a7c5e8553fc94c15a164e4b08b93d453` |
| 48.4 | 2 | 2 | 0.0011098779134295228 | 1 | `6215dbe40609466daa22a90e829f61f2` |
| 49.4 | 2 | 2 | 0.0011098779134295228 | 0 | `933b39e7ecf6425289b9404920effbc6` |
| 50.4 | 2 | 2 | 0.0011098779134295228 | 0 | `f03bdb7502cd4505953011a4ae02d40e` |
| 51.4 | 2 | 2 | 0.0011098779134295228 | 0 | `7114bd9578dd48bda720157ff868edce` |
| 52.4 | 2 | 2 | 0.0011098779134295228 | 0 | `b8049271b8a54d6d9f51ee2965229d47` |
| 53.4 | 2 | 2 | 0.0011098779134295228 | 0 | `693f3fc038cd48a08bec4ff953327632` |
| 54.4 | 2 | 2 | 0.0011098779134295228 | 0 | `defdf9f6d6fe4416ac090df926d99723` |
| 55.4 | 2 | 2 | 0.0011098779134295228 | 0 | `6491902f57864f8b94c00fa04d3d21b8` |
| 56.4 | 2 | 2 | 0.0011098779134295228 | 0 | `6167fd8c45bd4c7cb436fc11f595f38a` |
| 57.4 | 2 | 2 | 0.0011098779134295228 | 0 | `565757d5e9034fc0bcfdc147e2039122` |
| 58.4 | 2 | 2 | 0.0011098779134295228 | 0 | `9b24568c49b44e5a8bc92c010a4dc106` |
| 59.4 | 2 | 2 | 0.0011098779134295228 | 0 | `9930b564cba645c6b41ea222fe3471e4` |
| 60.0 | 2 | 2 | 0.0011098779134295228 | 0 | `dc3c7842d9e84d5ba388e225a423c229` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 3c59378cf5cb427cbe8a0b43a7f64b0a, 4081db6891bb41e9a7af2d2aaba7f2a4, eb87f94c74b44bd294df01e0684c1268, 774f7a3905eb4791b87f1f5a68ce3921, c8c38580265943838a990117c3a1bb04 / action:2ddac5e22c8f2383 | e411e9fa1c334b6699ff61145d8fe3c9, ee983e333a7842cdb3340d10ef672265, 28bd95aa9a4549b5b6162b923a64847a, 52b64608095442cebccc019f0a5628de, b1a799750c31483680c9f10cd0732622, 80ef83ac78a346aba531d211e3b5e601, aab31774eb1f423dbff773680b42aa7d, cc9787be6ac94978821fae3920d25707, 47401b8897734ef5a6aebfa2686179d6 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `074de773bc4f431fbb8725940ae8aecb` / `gga-1:blarglike:336` | 87c1146f64cf49d4a7e8da44053849ef, d2cb2b7734da422c89e59e54fbbfbf97 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `34fcdabd0ad5433eaf9b65105ad1e52a` / `gga-1:blarglike:480` | e6f5eb68f9b9471fa2b4a9c0f23ca6a8, b1e5fd759e6b4adaa4a0ef6f39bfc342 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `cc45c8e7b82c4f9b89cfd164d37cf744` / `gga-1:blarglike:596` | bcc316e067dd4e2890306f20b46a5de2, b62027490b4a41e2bf171eb72db699cc |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2527d9b7e86f40338be698e23d54a4a8` / `gga-1:blarglike:600` | e2be5d826fe64025a235b18eedd6559b, d94062e747814489965cd7b1f7ed1e32 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `047d04945af24c5982540eb6661188e3` / `gga-1:blarglike:748` | cd70a597724a4983a22721fbfeed0e78, bea9c9ab3251455d995c8d7fe33655a8 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `ed449fb0ccaf4194a2577ab34f4a8004` / `gga-1:blarglike:756` | 6508e4473f8a4778bcff4678b2ce1150, 3c46c88fe4814a74a2651a6a72fca305 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `084639277cab468ea4d82cb294990c8c` / `gga-1:blarglike:904` | 10dff390400a4f909b4e28429e665c2c, 8cddea6756f8479b89b4b1b766deb812 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `226e12c2a7774cdf9a4b0c09a2278232` / `gga-1:blarglike:908` | cf2eda4bc3d847cf8c52df3def6bd58d, 4e3c346fb7b345639c40ec2356ae5889 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 1 | trace_explicit_signal | 48790871fa0548f98efca8059a41df3c |
| learning_failures | 3 | trace_explicit_signal | 5f44540637c1487fa9c3b6f0f629b52b, 954d019ea11c4d55876bc2683301f6a6, 907d1923f4c34d508849668c7dd65ce1 |
| objective_misalignment | 1 | trace_explicit_signal | 48790871fa0548f98efca8059a41df3c |
| stale_guidance | 1 | trace_explicit_signal | e018b4c5c6574d8ebbeb9c852602b204 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=297
- **Tactical LLM:** insufficient_outcome_evidence=283
- **Strategic LLM:** insufficient_outcome_evidence=6, invalid_or_erroneous_recommendation=1

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 7 / 0 | 4 | 3 | 3 | objective_model_unavailable=1, another_strategic_request_selected=2, registered_indicators_healthy=4 | 248 / 248 | 239 | 3 / 0 | 6 | 18 | 0 / 3 | 0 | action_trial_or_execution_attribution | lifecycle_state_not_applicable:uncertain=96, no_compatible_confirmed_baseline=6, unchanged_within_tolerance=239, lifecycle_epoch_or_applicability_changed=12, lifecycle_state_not_applicable:success=144, lifecycle_epoch_changed=6, change_met_confidence_or_repeat_threshold=3, reward_has_no_action_execution_or_trial_link=1 | ffcd0e727ac5492998f289550ab7e46b, 70d5af16144640dda2ab2ccf2ce30061, 5731b869578d4196a822ecd508117fd9, 8728f9f5f0044294af471bc83258a43b, 5f18a37bfbfa4fd79fc2e5fd6b875c0e, a546ac939d9e4f1e9c44de75dc81f8c5, e781017af24643deb1e36b8915a8dd3c, 2ace54bfc412452aa45488e4c4f3baae |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 170 | 6 | 61 | available (131) | no_positive_active_gameplay_evidence=127, two_frame_activity_or_title_transition_confirmation_not_reached=127, no_confirmed_post_dispatch_gameplay_input_interval=124, feature_frame_not_fresh_valid_or_same_episode_scene=111, current_terminal_loading_or_overlay_evidence_blocks_active=54 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 23 | 4 | 4 | 16 | 0 | 3 / 49 | 22 | 2 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=12; assessment_returned_unclear=9; confirmed_execution_not_linked_to_decision=4; not_sampled_within_assessment_budget=25.
- Candidate-pool count mismatch at episode `20261209_0743_r01_01_blarglike_blarglike`, observation `gga-1:blarglike:1004`: reported `0`, score evidence lists 1 behavior candidates; refs: c789d52f36e84c6db448af5e46d34d1f, action:semantic:behavior:follow_path:region:primary:general.
- Candidate-pool count mismatch at episode `20261209_0743_r01_01_blarglike_blarglike`, observation `gga-1:blarglike:1004`: reported `0`, score evidence lists 1 behavior candidates; refs: 450ae57371244e80b0793627eb89caa0, action:semantic:behavior:follow_path:region:primary:general.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261209_0743_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 0e5c4a64dcb8439fa5589e642b1a92cb
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 9293ced528174af58d57d216ed8651a9, 8b5082ccddc64cf0a43ea6e6d0f5ba7c, aef498eff39b4ef699c15a0e79873012, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 8814fb4285524444b624d18b35196b6a
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 7 times through 57.6s; refs: ffcd0e727ac5492998f289550ab7e46b, 5731b869578d4196a822ecd508117fd9, f5011241000a44cdadee83241a57bb9e, +4 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 7818be6e1b1148ab9523db0f030e3c3e
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: d2d19657451e4b96a6f2fee73becdbea
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; repeated 2 times through 1.8s; refs: bdc12133c8bb4c61ae3682ffa473c41c, 92f0d358886b4e69a31f3fc536952b7e
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 77ac0fe887924bd5a675bdcae5e718fe
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 6c8b59c10014419c975fae587b985f67, 5cdd8d08c9f44b999ebf8a867cf4491e, 1755f7fc2f6c459d84aed3d6aaa81505, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 6fc83ad5ae7849e4b859eba870199868, dc4e4f2e797c4f1b9015392f0affd604, 9d455e2036fa4cc4abbed3d0a3cf4e05, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dd7754bc60004829ad9061987b3cc440
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 761a069132bd477aa923bc46bd551588
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: a5cef1effe0f45ceaa46689c21bf6f1a
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 7d15305289e24356a687b0a6f06e67df
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 726744b86c85480eba0e7c07aa069409
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 505534bb7c664067b40f4934c8db3bb3
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 3f03e2094f674356812864726878d6cf
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ede4c7208ca3455d82fce8e0799ec5f2
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 6e7e8c7ee03d442b93cd200d059fb97d
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 8a457fcbd3094d4c81632dab6b6dd9c0
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0a5e156daee4466d845c47e13c257d1a
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: a3e4de85ea63416cbff22a065c6ddcd0
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: ff2ad5008ac34839bb3f288b9aa7fd45, d073c49f25e6494196947b7ae97839be
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 08dba9b8c1054768a6883c0637a991c0
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 7916eb4f3e8c43a3b716704077b02ca2
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 79f50d1a548f4f33b3c9b81f697967ab
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a1d647acf73a472298a140410ac92088
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: ae5061440f674bdeae9985d13c2053b5, 3d1019846b3b4145948fb1c360224313
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 2f026789e5834195a7c487c33dfaeca7
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: a2d40156280146dcab177ee20046ebc8, f0110989f86244c5928e9aee1b2f8f32, adf6352da6dc43a6bb4fa271d1dee2f7, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: e9bc104753c8428d8863e9a5cb9359e9, 8ed636ff67734f0ea1927eb9c16bc58c
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 0bf2c08bd1e44ced9728cbb46445c83b
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.46, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.46; entities=[]; refs: a0778338eed74ed6ac967fdf0453a2ed
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 8631b3c5ec324d76a11c5597f0dfdc11
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 552db6c80e514252ad8891096cdb593c
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.46, position=unknown, entities=4 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.46; entities=[]; refs: 932f84a65ce24bf79d9f1dc148636610
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 96aec0ed0cc84f0ea9afec037c1ba217, 1ec3059e339d426196fb17972e699b87
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 7972198c6b224ab094323b6dbd897041
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 6035d8b54b274ca28c825a42c0189716, 4c8d8de52def44c796648dbca7fae5b8
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 313be470d405428d89c65edebb2b6525
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.35, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.35; entities=[]; refs: c99cfbaccde34cc9b368e5608ca695fa
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: b98631bca968416dbe58e4839bac7358
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 8f48d84f2ea64c848a7b7c2f5a4b437a
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.35, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.35; entities=[]; refs: 6857b467b907444fabe1668912c48386
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 9f91f42231b94253ac5220a9aeb9d782, ac4513a5bbde4f2887df2760bdf7008c
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: 84a5dfd91ef64b3b931a4c3df26c7299
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 6b706a85cf98408e8a452f856d13ddf7
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 8.2s; refs: e1bdadd6b35c439194f35f18626751ee, 8248bde43b6247d2822e0ef2558f2c41, e37a206e9870476fac3f39a824d80d02, +25 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 39c0752274a348a8a184c5a82b5e86ec
- **2.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0c35a41e70454590855a47c20a923847
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: bffff66ad2a04858a8498d0ee13af02e
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 8 times through 4.4s; refs: fc032b4df5864391a18fad7df060fd49, 4133d038e37c4e4bb4b4e9009392efec, 3de2438e0d6041c4a09235ba04e53f36, +5 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 63fa37f3e67b4816a13ac46da2554373
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.41, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.41; entities=[]; refs: a6975032cb8143039007c853fb0f8e04
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 26 times through 8.2s; refs: 4dc1e95bb27245d982bfe4ea20ace7e1, 2d57d154f1c6400ea53e31f798d88057, b359be4363f64b7e9439edf4c1a69cc8, +23 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 5.2s; refs: 5c3a44d3adb64ac9a5142318fa887475, 5f7dba4cc3614cef9fc7b6077686e419, b9f573860a2348329e004ba433b06d14, +3 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: a96ddb07bad04ed3ba2769f1b5492332
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.41, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.41; entities=[]; refs: 4344b0f920d3444fa628f7f88ef3476d
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: d564be8dcd84496e9fa6c3bff610a9ab
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:709, identity=0.32, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:709"; player_identity_confidence=0.32; entities=[]; refs: f4bec5bff02c485184bb6aa4316f5b4a
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 904448219dad4384ad830f64fa507973
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:709, identity=0.32, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:709"; player_identity_confidence=0.32; entities=[]; refs: 821532c72660455dbd45b397b0fbc41f
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: d39038e3376e44ea91826bcdc517a343
- **3.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 419e73dc201342e7bd05cccca87d7c48
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: c89c325d392e4939a5a0c00a81f44cc2
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 7d53b89b89c9424993dc829fc8fe33c3
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: b82224f0fc8a47c396e83f5b008bdc6a
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 40e966108f5b4b2b9aca1045c00734b2
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 79f814beab4048998746e3fac39c069a
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: dcfa692061284eae9b51ea616cb2c82b
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 1aa62a6736954a84b3024b7efb28fef0
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 2d457a22c6d84483ab11661c9e578e4b
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: d2278e4efe4341d08c307d8bc0ae6400
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 0d77e1b51eb540abbe37ea2f085c9a83
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 3bd1c18cd72d4389a883919965763b61
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: d4a99a7be0a6429b9db46025aca0bea5
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: b087eeaeaa4647f4bd2f7eff5c747433
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: ad5a6d0638614a68b99507575b673275
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 75e5a662d36940b384ef941155779f48
- **5.60s | G1/G3** Objective refined: unavailable; obs=gga-1:blarglike:112; reason="verified_lifecycle_transition_completed_entry_objective"; refs: fd7972581c99451681020e8525b5b80a
- **5.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:112; expected_effect="produce the documented effect of ArrowUp"; refs: a45171b8849644a182fe91404616dfd3
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 66adeff08b3a44219270b85acd18f927
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 941bae35244f46a1aa9d59224d4685d9
- **5.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:116; expected_effect="produce the documented effect of ArrowUp"; repeated 13 times through 8.2s; refs: 193642873afb4657944acbdaf0f7ffff, 8099eb47dc8043c6973905f0c333be46, 5b8b803480434a54a83d36e9f64532ea, +10 trace refs
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 8f03cbc3de8a456982846343a2f12e0d
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 9435180f1a7f49ea9028e4e21c4efcdc
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 311ec78cd0944b1a973d8cdaf433fbaf
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 0c13c18ec74e47df9bad014ebd8def5b
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: bbe8401786c1427d980e4c3fa6fa0197
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 3198b0ebfa1e48319957612f8c9dc0c5
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: b588d5f0bd234e46875e95fbb432430a
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 0e75c1b1d347464eaa519f811d18a605
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: c6302e99c33044c3923828d78907a1db
- **7.12s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, gathering nutrients from flowers and batteries, and reach the stairs down before the battery runs out; score is floor number ; obs=gga-1:blarglike:8; reason="The instructions establish the run objective; the current screenshot is still the title screen, so beginning is the imm; refs: ebd8751c22504aaf9df83b10d1aacad3
- **7.12s | G1** Objective validated: Traverse the turn-based dungeon, gathering nutrients from flowers and batteries, and reach the stairs down before the battery runs out; score is floor number multiplied by nutrient; obs=gga-1:blarglike:8; refs: 2f021d77822d4a5ba5e29735ebc81112
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: aa9062e8b10d40d2b03686089ca53a09
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 0aa964723cef4aa9b4f620c1ff134b20
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: ff6b1944d065430499b055e3390c056d
- **7.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 31ed2e37b6dd4fb09e061df62fb81479
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 32a4d9a49daf4dba8f70eedce1b80995
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: de98b4a983274a208354df884edc6049
- **7.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 9aebf692f78d495da342cf4f5dfdd5bf
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: c7e2431ed388480babba44789977fe46
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 76b487cf22494d1ca97be66fd81f1c6e
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.0s; refs: 350485b4b3314fb8987846ac4e5de4b7, def201373b044d62a4ffa097d18ea512
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: a80f73a18a9546c681839d484495ca16
- **8.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: b80c6b4bc6024d929db0d755c6c5ff5d
- **8.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 27 times through 13.6s; refs: 252948c370614923b0342f18384bc04a, 021601ae7ac04dcf85a54b93ad530f45, efeb305cfdbd49b095bc052ad08fbf31, +24 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: 4a0004119dfc44c48e7c2b697e3d44e8
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 13.6s; refs: 5518545842204f22b07be7f45d3fecd9, a26b1f1a16e24518b456da6ca04bfc95, d70d3498a6d84ae2af2c16131280e624, +24 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 85460e2fe1b94401b9eefad3397ab063
- **8.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 5ad0d13201aa4136a5c8e5480169427d
- **8.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: de185afc490f4f53910e19fdcf9606f6
- **8.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:172; expected_effect="produce the documented effect of ArrowLeft"; repeated 26 times through 13.6s; refs: f99d444c9471458da530f3c2537ef57d, fc03768b7eb44aa495542eb92a8f0e21, c86d62514a1c4fc591faaa93a5c80c57, +23 trace refs
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 8df02bc34a98411397b572c316edaf24
- **8.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 56018ec544ed48a591ed76acbf799f4c
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 290f7343f2f3430e93caea90a8f9c56d
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 42e1685574ee4105a2ea66c9bd5634cb
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 6c8ca369bda745c5844a6b07765659d0
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 49a3f4ff064e42e9889199b476f20afd
- **9.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: de0bc9b5eaa640cdaa48b3d80d5437c4
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: bece27c715114f7aa4ff24416f6ec2ea
- **9.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:188; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: e4f117166eac44098d114f80aa913cae
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 86e7fd6cb5d24689bbb82d99d756ced4
- **9.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:192; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 6078717609264ed8af22cf7b5735b434
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 4957a3bc77834dc38272645198fcce68
- **9.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:196; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 98fe48e4f98f4d21b69814909578d193
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 70593aa1931b42f9b016fa57a47ba58c
- **10.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:200; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 830bf788b95e42e5a329943f289c7fa5
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: c192e5ac07b14bbda324176d3aa53b43
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: d890c7bfa0e44ae48ca43b26f7a371a1
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 69df6209099c4cf6ac747473008de0b2
- **10.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 08f231fa0a1d495d974a7e4c17293907
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 100c615e79ae44938230690ab5b507f2
- **10.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 815aa23377874320a682fba49b04773e
- **10.94s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 257 times through 80.47505744104274s; refs: 8884c7f30f504c98878addb704b9e825, 71c326783cf7437fb3ea0f390120cb08, bef3d91a571c4b6d9e9a5eeb1ef6b566, +254 trace refs
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 2c9d6c3bf3fc4012864a682c1ce84278
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: c5c4f684b5de483492fe52585275b0c8
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: df3bb2d9a69044308f8ec7158b6e14ee
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: c80e4e5d486f4b15a1dbcb4051bcb2c5
- **11.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:228; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: e9bf5f2b53b740d18a2096606ade67a5
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 0849d9b7219f498aa4b66bf1a7ab312c
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 06c013e0ceea492cae7e8a7d9db781c0
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: fe4096d6447a423aad4c9288c43bed0d
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: 6bb60693039c47bf9032bf173ee42d20
- **12.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 8e915d661a754e82bef4b68f60f3975f
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 02914db21f5c492fbd465a7a13ecd3ff
- **12.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:244; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 679878f420a640fcbba97bf4908af4a7
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: dccf49aff0fc4b52b0dc6e76b8b4a644
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: cfc5c74a934a4934b5ab7d1d713b8d58
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: d384cd7bc97341dd9c86048ee475ba46
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 3f7b27df3abe4d1eadef02088a23f171
- **12.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: df92c7bea7ad463883adb754e1934e90
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 3b10aedc3ccd46d294ba311b4c915ee3
- **13.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: b71e1766bb914ac6a46bfa300fac30e9
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 22b23ac89cc3439ea9380cb76399262d
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 38d7ba83de504cf1a4ce40f22853c4f4
- **13.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: a6be81afbc83414c97bb5874d780eb77
- **13.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:272; refs: 7c52e0da756243319df5401596db6b7b
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: 80c612c6711849a5b02b871fe1a5580b
- **13.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: dab4ec99c3a64a1e8d3ef671eacf2ff0
- **13.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:276; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 14 times through 16.4s; refs: 69ea926f36d7413b9ba55568e700ae09, 991334a2f5de48aa9a16a5b470eddf88, 7c9c4ce2633d4396bdb1a76cdc842d06, +11 trace refs
- **13.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:276; expected_effect="produce the documented effect of ArrowLeft"; refs: 6b32065f655c4000afc9699f8fd3468e
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: d7e0c40a891643f0a16ff3ce7df8bfb3
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 01fb3913490c40c195966cb29cba0872
- **14.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: df544573b7da4d159deff1b272bfe917
- **14.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:280; expected_effect="produce the documented effect of ArrowRight"; repeated 14 times through 16.6s; refs: b1d33390064d4c5da1735c27c4229ce3, c9ae4da181dd440c8640f01d55b1d994, 446cfc919c754c7f859aca63d9300bbb, +11 trace refs
- **14.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:280; state="success"; refs: 9b903d9888ff423db507ef03430472b1
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 4ba394d1852a49a19430eb2bbbf7276c
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 2e49d373b1c54bbca23d45b66120b148
- **14.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 0122ac42a4b34822ba6cf227b7f2cfa4
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: a9c439dff4284d5c9961a08b898ab776
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.0s; refs: 86b9f439f8fb46ddaaea8531299f012d, 1117f9ce503d40b39c7b42eb53f8bdcf, a01866443c2341d3a4251c10374186a8, +2 trace refs
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: ba81df9b27864fbeae2e6a8d9be84ac4
- **14.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3889, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_track_id="cpu-provisional:gga-1:blarglike:3889"; player_identity_confidence=0.36; entities=[]; refs: 3adfe6f4dd274d11b790b2522d2b5235
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: 7d3bc1ecb5c44a899d1373e0c195fb74
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: 348da9f1e0e14112aa889a31f0e512eb
- **14.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3947, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_track_id="cpu-provisional:gga-1:blarglike:3947"; player_identity_confidence=0.36; entities=[]; refs: b5dd69e9188c42ef87fcd3fb3770b2aa
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: 0b7a6315a55b4bc989d2e541aa80ff54
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: acb01f633e594aeeb25a117c21eb3699
- **14.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4014, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_track_id="cpu-provisional:gga-1:blarglike:4014"; player_identity_confidence=0.36; entities=[]; refs: eb92e94a7212466880d3c583a87f1280
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; refs: d56ecefeef324a5583b47179c881220e
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 5bca5388f86e4b8a834b465b80ef31fb
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4098, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:4098"; player_identity_confidence=0.36; entities=[]; refs: 3795d0f29db04beb95d39c84739b0cd0
- **15.00s | G2** Lifecycle success; obs=gga-1:blarglike:300; state="success"; refs: a2e10afdbf4d425b9e1454ce13522119
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 6d2c73f710524ea9a40becabfe5cc2c5
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4098, identity=0.36, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:4098"; player_identity_confidence=0.36; entities=[]; refs: b6259f80e342402c953b9a7329e0e3ca
- **15.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: 6acbb47f6fa84ce993ea0bf1d6cb6afd
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:304; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 16.4s; refs: 310eea5162d243beb9b418cd8ee1dc91, 51645d7b76f8416daf51027cc4e8f642, 46eacb205d0f43f79130ad36ea77f2db, +4 trace refs
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 5527a20d23eb4865871bb134fb76a80c
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: f3cd6b0ba86e477aa26a928c8f934faf
- **15.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d60f797cf5964eda9786a7d3a3c1c255
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 2e813bd426c6417299a4e38f76261c4d
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 8de60a0a8b41461a93a5833827ef86a1
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 80db4c9ee2f848d1ae79d77a1c9b7031
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 00f21f0ceccc4f8c9ec0a4e3bbfea03d
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 611ca5804d0341838266039e845d72c8
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: be539112d1084275af47a43cd8b58c82
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: e5baf1a9ab3d46c48d335eb40daa70db
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 03cc588c2c7f4413a38b85228259b9ea
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 82c1ccb053d74d55bde8054bc4f6f531
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: 995ce9a7a05a448d8d80da65ff267c9b
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: d64f8e108e834e689cd4cda223cf4156
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: e0d51a62f1d04d3aa3ef3fe283cd271a
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: 93e2e9a77a2244a79f3c01cd7ab41b32
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 8a0e14336d2f4e7ab10aac77e0e7e4f3
- **16.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4368, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_track_id="cpu-provisional:gga-1:blarglike:4368"; player_identity_confidence=0.44; entities=[]; refs: c93fd20452f4410293a35b80a342f87c
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; repeated 10 times through 18.2s; refs: a9b175a67822456a97ca2e81f53e46c0, b5640d076bd44b07b66d8f84ffa56e2c, d85fa6743f8f4dc4b836191899b4c0fc, +7 trace refs
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: c2dc361a973048a58a2aa3d927d7b27e
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4208, identity=0.34, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:4208"; player_identity_confidence=0.34; entities=[]; refs: 4dd1f8fa04234c0ba7b650b85b61c96e
- **16.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:332; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 5621cfb52ada484083d0fdea660446fd
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:332; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 22.0s; refs: 3690a7f83f8048ad846c613c00b50216, 47fb976acef84962b96565be9d6f2666, 36989469c2be439895b3cb25d741793d, +25 trace refs
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 9a509ea15cd5452dbce78f8918e8c20d
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4208, identity=0.34, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:4208"; player_identity_confidence=0.34; entities=[]; refs: 5c417c5cec40443985e156bdc30790f3
- **16.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 79888d6181ff4d439fb6265cc6e7c6b9
- **16.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:336; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 987b84eade2f4bffabdab5cef62b84a1
- **16.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:336; expected_effect="produce the documented effect of ArrowDown"; repeated 27 times through 22.0s; refs: 5308ea92da804276aa5349111c4a6c3a, b0aa8f9adc394af4bdeaec67268cce34, b15f7801764c4f14a25e62e15d75412a, +24 trace refs
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: e88808ab2e2847289475cbda4f5def33
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4494, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4494"; player_identity_confidence=0.57; entities=[]; refs: c5bf22dad9da4500815e926d20c5d460
- **17.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:340; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 26 times through 22.0s; refs: d8802a1725ac41cb8b000c77a412a1cf, 4a3f52db74c04d09988f636b9c8dd406, 4731c9b2a8204434adaef1e961b79115, +23 trace refs
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: d67054c913674520bbda4b2c19ece9ef
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4494, identity=0.57, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4494"; player_identity_confidence=0.57; entities=[]; refs: 7a3a6f26f3a946979ccb9ec941deffba
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: d1d4edd08c0c44a1a78d1947eee09cad
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4623, identity=0.26, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4623"; player_identity_confidence=0.26; entities=[]; refs: 3116de645520454b9d6eb75800be786c
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: ee55f9c58bbf4cb7a8e31c10a990f934
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4678, identity=0.26, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:4678"; player_identity_confidence=0.26; entities=[]; refs: f961a63b9a9246bd9bb3601018822ddd
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: 5559be91e3434e6db80dde586e4071dd
- **17.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4678, identity=0.26, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:352; player_track_id="cpu-provisional:gga-1:blarglike:4678"; player_identity_confidence=0.26; entities=[]; refs: b93fab8bd1d646c2a4059c3b3e22d22c
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 0a4d22191b584486a951ffbad8662a97
- **17.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6b62791084ba4b8bb5715c8a6c1f1e4b
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 50e5c55c77e6441baf081d1272724183
- **18.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:360; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 62901b6fee43420ba3babecc83dbe2b1
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 53614f277cf2478ebed1a020d8e4271a
- **18.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:364; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9400d8d9260842398ad91d462bd09e43
- **18.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:368; state="active"; refs: 42cc3d7eefd246499b3402a1cf1f4b95
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 7f687007ca624a4f9e11f44c1f7c9517
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 163d17ebd52b4d299ef967cf2eb01c92
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: abda8e32d1f64bbca69f8880225a0dc7
- **18.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 76d44257802542f193b94d49a5bd6330
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 84b68a2219324f1d8294a5b05bb85b50
- **19.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 24fa14d4cb5f4dcfb19a5ccedf8bac67
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 485c919e51a04cff8de0f2cdf46773be
- **19.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:384; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 726c904e21a2459d9aa8b0dc53562cba
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: bbc7180e31e94dceb67a983d9e378e8f
- **19.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1d474d8d4b7140f986adc9137008725e
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 0dc5393cc36748efae867bb417f166ac
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 5762a6ab36a44afb95ea6111bb220e51
- **19.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:396; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 365270b9f05e4c92b91f0990dd9ac93d
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: e665a27a80fc45829deeb7c27834c1cd
- **20.20s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:404; repeated 4 times through 39.2s; refs: 52b982a078f44f40aeae44c98f44c6a9, e03a9da5d64b49b5b4d225a3cd16de26, 619dad24076f4ee5825acbaa35c81859, +1 trace refs
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: 8731543426864053af61aaa1726dc3a7
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 7af24107dac04da7b24209525cf17f0d
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 6cafd69d7fd94e788c48c15ab933490a
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: 5e33f042fe5c41a18f4fa5eec4f08d78
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0ecf0ff78a404ad9a9bde9c09fa3e62f
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 399d35c5a9614dc6984822176bd1d292
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c7c4a6f6b99c4179bd5fba75ca577b59
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: 2065d5559295494880007da4f5dd64c9
- **21.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:424; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0d1123159c4544b3a5e8f88da530629f
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: f14b575af82249f69252c0955740a0e3
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: a655a65689c64818ba2fbfd589bfa7f8
- **21.70s | G3** Tactical recommendation selected; obs=gga-1:blarglike:332; changed_cpu_decision=false; visual=unclear; refs: 2059301c120f4945aa5188c827a1e21d
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: 65de4183f46c4273a8c00a0a8b103da5
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4a2384b72ffd40b5a16c8b9b9dc9b020
- **21.98s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:336; repeated 106 times through 74.60427862498909s; refs: f4311e7fbca54f43ac5194d72a6a8ecf, b71956f8c6fc4c328d8f2196ac593fd9, 83a24aeabae24fa79f3c3002a1ff3f27, +103 trace refs
- **22.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:440; repeated 2 times through 23.8s; refs: 86a1188f89024499ac53726e7b989bcc, 1d0a9d6287b94bd2ada9fd5b93f892ac
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 9da68a32336d4422a0a12a9e6c4034ef
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 58705886fb3246e1a666a21567ff1315
- **22.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:444; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 38 times through 29.8s; refs: 012e06988468438faa632bc1d7456466, 59520bbf7f204bcf8a9cc8575e99146b, 37efcd109cf84040b8273942cf105ff4, +35 trace refs
- **22.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:444; expected_effect="produce the documented effect of ArrowDown"; refs: 3b7ccb1117134fc19168bd97db9461af
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:444; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 25.8s; refs: 8bf00997849144a9857f2eacf1f8e765, 051d486c67084943b5c237022b4c640d, de19e93d4e5d4da98ca8507bdebe2052, +16 trace refs
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: 2813343e18e54d69a44704ee9daa3435
- **22.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: da76f133b3764887a8d11106e618faec
- **22.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:448; expected_effect="produce the documented effect of ArrowRight"; repeated 3 times through 22.8s; refs: ffd9c322aebc4b2e943f7677e629f1de, 5961394a864c4dab8259ef50e032e22a, dcacfd0fdc0a44e199bd8ddf9bd59fc8
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: fdb429649fbb4d738e5cb6b606e4deac
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: aa5b60a3a79d4c189c57f3691545b060
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: e731b47d32eb4d13acaaad4d589bfdf0
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 51675046254d4ca5995e5a9c6ca5c13e
- **23.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:460; expected_effect="produce the documented effect of ArrowRight"; refs: 43601d14e3d84c9bb2d9fd3228a964c3
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: 9a9a05e7e8d94f51846aa113c1894b82
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 38ab02becad146c4ba19662d46642556
- **23.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:464; refs: 9c0a168270f24589bbec8148d487c940
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6dbaa03ef0af47a7b76539db46d9037d
- **23.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:468; expected_effect="produce the documented effect of ArrowRight"; repeated 8 times through 26.2s; refs: 9622166ba14f4e95898034cfd2587730, 204551fd2a55489b92a4d5312bdc3694, 65344476d53949719fda3f435c99092e, +5 trace refs
- **23.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:468; refs: 565d2ab49d9b4ac4965f1f499a827681
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1be7e3cb43fc4a268b4f7fca1c019675
- **23.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:472; refs: 05be611e2df6465abc4acb12ede18ac6
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: aa52e20f59cd4300a16a6f049dae1594
- **23.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:476; refs: 089bd187c69147899de845504dee90ac
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 337f87064462473a8024e342e817d3d1
- **24.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:480; refs: 3ff657c8a6d942a0955929bbf20eec5d
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5d0e4ef7734c419482ce9162428a26e4
- **24.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:484; refs: fab8027684c548a9aac295cddb925ea5
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7277185090564aca9ef04fb56230f4d2
- **24.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:488; refs: c6eaec0245df44cdb825c0d041e6305b
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 42b911e5c5f04ccda483b18e847335f6
- **24.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:492; refs: a9c48fa1d71343b6af7ba73bcf54d5db
- **24.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:496; refs: b3957e5057c94fb4af3cf9afb818204b
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 457289cd819d4d699b1435e378d593ed
- **25.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:500; refs: 5d67b2e603854c218b63363669552a49
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f618e92dc34b4a2eba3ecb2cb66d64a7
- **25.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:504; refs: 562d70a8450f45a3abe4edb129b52324
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c8a825827a994ebf9efa67b930d8f9f1
- **25.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:508; refs: a48d973d35cf488992133009c8d1cdc5
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e2e45aa1db5b49e081072dce7749c9a6
- **25.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:512; refs: b922882a2eaa424a91598be0ae110b88
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9f7609c9d78b47fda681a62ace571305
- **25.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:516; refs: 8c37d836c5ed4d1491415967e9bc9a18
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ab6b1c55051f44c8afa90a433f9d5d17
- **26.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:520; state="success"; refs: 8a4be16d17284fcf8a6573d6af1e7abc
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 9f22c852b128491b9c14de30f009e662
- **26.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:520; refs: b686a02b653a4da7ab374da159fccbac
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b379962b86dc492d98770a4e6010d017
- **26.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 3f239d7aea624eecae55f6aba5bb5946
- **26.20s | G2** Lifecycle success; obs=gga-1:blarglike:524; state="success"; refs: 83f62870d4064a85a1354b50b24c202d
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.0s; refs: f6b1daf7ee2e436894e4b7a924485f3e, b01c7ae94ba541f1803181a384c214ee, 7981033ab7c34cf7ba90ea9e35350edc, +2 trace refs
- **26.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:524; refs: 52d78d253bfb40d187e989a683b76238
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0fd04de683924dde872bfcd823c67ea9
- **26.40s | G2** Lifecycle success; obs=gga-1:blarglike:528; state="success"; refs: e6ce6c49dd024bf5963f76c52926aa38
- **26.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:528; refs: bd2c1f176ac04a648776afca72725132
- **26.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4cfde8dfe7444badb4c15357edb3e643
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; refs: f1f10e90ee084cfa850823648e167de9
- **26.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:532; refs: bed2a354843f406a86e73809b44a6f13
- **26.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a0aa5fa5c6244e3d9a6a90727a0667d7
- **26.80s | G2** Lifecycle success; obs=gga-1:blarglike:536; state="success"; repeated 2 times through 27.0s; refs: 07dcf65dbeec4e1eb7393982bc107f12, ac406e561f39418ea9599d1ac2394dee
- **26.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:536; refs: e864276bbb4a45f5b13bc64536dc0183
- **26.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:536; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1f2ac08f8ffb48ff8a41fe1f79090e27
- **27.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:540; expected_effect="produce the documented effect of ArrowRight"; refs: 6cd0a176c5144cdfa60ad58a5e41c89b
- **27.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:540; refs: a639dce5a39a49dfa427d357a6b345f5
- **27.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4278, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:540; player_track_id="cpu-provisional:gga-1:blarglike:4278"; player_identity_confidence=0.0; entities=[]; refs: 927f95c91e7f4552b013387f774df725
- **27.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:544; state="uncertain"; refs: 3558238a681646dfadcdfd0bb738cb26
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:544; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 32.4s; refs: eb44023384d14b478f3a4de17ddbb772, 049194e0d5254aa290f9517e33ff9424, 22115956f32d481b956fb4a4693ffce6, +22 trace refs
- **27.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:544; refs: be407fcd114141ceb3d87da4f2659150
- **27.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4278, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:544; player_track_id="cpu-provisional:gga-1:blarglike:4278"; player_identity_confidence=0.0; entities=[]; refs: 26a5d6d1d3fb45dfaad216f3df96a650
- **27.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 6acd79ec90534eeda6ca2b2a890de042
- **27.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: 9ec77417d9d14e5298c54e35477b60ce
- **27.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:548; refs: f14a0e587da5444c98d38db279ea6979
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4387, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:4387"; player_identity_confidence=0.22; entities=[]; refs: b8a14d17cebc4c9bb84e90f6d496bb10
- **27.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:552; reason="lifecycle_state_not_applicable:uncertain"; refs: a546ac939d9e4f1e9c44de75dc81f8c5
- **27.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:552; reason="lifecycle_state_not_applicable:uncertain"; refs: e781017af24643deb1e36b8915a8dd3c
- **27.60s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:552; reason="lifecycle_state_not_applicable:uncertain"; refs: 2ace54bfc412452aa45488e4c4f3baae
- **27.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:552; expected_effect="produce the documented effect of ArrowRight"; repeated 11 times through 32.0s; refs: a2ebd2ad336944959720379e0c21c450, 01efcc05b73940b98100c863a8030e84, a2e6ea3d0b784cc9a8bfc70e86f945c7, +8 trace refs
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; repeated 12 times through 30.0s; refs: c5cd63ff2232425e9ad4a4b7a3630cb7, 997bfa3f630a49f8ad99a5169081ccec, d5d6c713c22d414ea45cfd7b1965560b, +9 trace refs
- **27.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:552; refs: c65f34707929436fb86d0c155ece571d
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4387, identity=0.22, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:4387"; player_identity_confidence=0.22; entities=[]; refs: 913b8045d9684692a4d4116297dde128
- **28.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:560; refs: 1872dd52a0d2450fb6e2270dd0032f84
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7445, identity=0.00, position=unknown, entities=3 (+64 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:7445"; player_identity_confidence=0.0; entities=[]; refs: 4f841242ac6a491bb47ca7df3eb5d8b9
- **28.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:564; refs: ca1a674c80954e88a7accb20186269fd
- **28.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0e6507cd966741598d7b282314388381
- **28.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:568; refs: 16aa249c9c0f4abda6f64afcf7c4e961
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7768, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:7768"; player_identity_confidence=0.47; entities=[]; refs: 4d87b20b2ad94f2ea9f615ca0037a8e2
- **28.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:572; refs: 10815a13ddd9470d9cc596126ec9f601
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7831, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:7831"; player_identity_confidence=0.47; entities=[]; refs: ad5b92dc0544467ca25a5515fc769360
- **28.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:576; refs: dbe14f7b7a4e48c987ff1fabdbe7b271
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7874, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:7874"; player_identity_confidence=0.47; entities=[]; refs: 504e48227d194864935dd905f0f3eaee
- **29.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:580; refs: d18382940a194860be43e88fbda62ed1
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7874, identity=0.47, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:7874"; player_identity_confidence=0.47; entities=[]; refs: 2cbe68ff50f74e35b69c244398b5c2e6
- **29.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:584; refs: 0837af163f5c4ba5af7dfaf205d3ca79
- **29.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7434, identity=0.59, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:584; player_track_id="cpu-provisional:gga-1:blarglike:7434"; player_identity_confidence=0.59; entities=[]; refs: 4f5be3a683704c3fa81ff1ed3b4fd6a8
- **29.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:588; refs: 7c308942b7514c1786a05e48ee81216c
- **29.40s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.80, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:588; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.8; entities=[]; refs: 9cb8ff47583b43e1880ae8333d0047e4
- **29.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:592; refs: fc73d64ad0d749f48a68c31db47cab8f
- **29.60s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.80, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:592; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.8; entities=[]; refs: 56d049a4fce94e3cab1a46dc3bb00f53
- **29.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:596; refs: e0e5bb8a78fc4ee2b6b532b75075b129
- **29.80s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:596; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: 611ab35526bd4c5eb29c01712d703b27
- **30.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:600; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 30.2s; refs: 56618811ec7740aa9a2ca1d60e824769, 48445603ebc54939ac49674ef1d25e09
- **30.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:600; refs: 86be547600164989b3438a2db8ef086f
- **30.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:604; state="active"; refs: 4b7b5b0eb4e54cdaaf493e4fbc9dce84
- **30.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:604; refs: 8a01ade26b6d4a46bcbd819848e41525
- **30.20s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: 60bf667fc72c49f887cfe3469573dae8
- **30.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:608; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 11 times through 32.4s; refs: 21e41e0d6e9f4d0fbc61402da7aef9fd, 56e1a6cb517945be8fbc440ef005185d, d263939515c546e4b964ae18451b8866, +8 trace refs
- **30.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:608; refs: ac8f2bf61e6f4fe8861e9c7c7818ea68
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: c70f24a34514419b971c72ac95878cd9
- **30.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:608; valid=true; value=1.0; refs: f50ee86e9bf3404cb85edbeaa2ed7d0a
- **30.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:608; valid=true; value=1.0; refs: 3ffc568573884cfc80c1735d635351b0
- **30.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:608; valid=true; value=1.0; refs: 4278d4680c31469db705d25a6145e17d
- **30.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:612; refs: c6b761b94aa2489f9762dd645a6fce1b
- **30.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 6c25ced005d64ffbaf89b30e68c79762
- **30.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:612; valid=true; value=1.0; refs: abad69a63a8b4e73a16cc62e02d410e3
- **30.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:612; valid=true; value=1.0; refs: 4fd79f23c44e499894e82304673d5a39
- **30.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:612; valid=true; value=1.0; refs: ffb6c5a7ca4047e59279846443aa2b99
- **30.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:616; refs: 210074a6894a4c71a8045fe1c0f9f8d4
- **30.93s | G6** Learning update: action_sequence; obs=gga-1:blarglike:468; outcome="repeated_stagnation"; refs: e411e9fa1c334b6699ff61145d8fe3c9
- **31.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:616; valid=true; value=1.0; refs: 2d7ad6675437456eade258d6d998fe46
- **31.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:616; valid=true; value=1.0; refs: 2f5a4a0e70674d0797244c3621074116
- **31.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:616; valid=true; value=1.0; refs: d783cfb9720f4377b5e7ae87b304a13c
- **31.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:620; refs: 6c90165444ae40f0b48411670447116c
- **31.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:620; valid=true; value=1.0; refs: e722f10fca1842f4bac4d5fae639edfa
- **31.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:620; valid=true; value=1.0; refs: 2b029885882141e7b383a4afab5d3799
- **31.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:620; valid=true; value=1.0; refs: bb5fc48678be4c0c86eb19690a7fd777
- **31.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:624; refs: ef5b38e4746f41d9ad2f700786ff2e74
- **31.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:624; valid=true; value=1.0; refs: 0c1b3c6aec044bfd9a4a9f3a5b234ab6
- **31.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:624; valid=true; value=1.0; refs: 9c31c038242b4964b764733ff38ec4f1
- **31.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:624; valid=true; value=1.0; refs: 8948e5f050254ac7a29370a70a92d971
- **31.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:628; refs: 950c86b3a92a48b58a2cbbdf7a01ef53
- **31.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:628; valid=true; value=1.0; refs: 57bf509b488d4c6ab4852800456e17e5
- **31.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:628; valid=true; value=1.0; refs: 0d37165e7a804a368e16de9975780835
- **31.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:628; valid=true; value=1.0; refs: cc00e1bc1cec48408548da882c21c3fb
- **31.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:632; refs: 0f0001473ce247f4ad1f6f434f3292be
- **31.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:632; valid=true; value=1.0; refs: 79c20e7f6426471b8c43436039fde281
- **31.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:632; valid=true; value=1.0; refs: 24cba97b4fcd41d883715daa720c8c76
- **31.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:632; valid=true; value=1.0; refs: dbe0dfdc599f4584a75f24c2455fca23
- **31.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:636; refs: 4cca1d697b564f598465216651374eb4
- **32.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:636; valid=true; value=1.0; refs: 7896dbf602ef41ad977d4e04ea36126b
- **32.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:636; valid=true; value=1.0; refs: 2b293dbac9814d1585af7a100c509fbe
- **32.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:636; valid=true; value=1.0; refs: 578c8256903a4b75bf8d14d3b51cebd1
- **32.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:640; repeated 2 times through 33.8s; refs: be0e79e452b6436fb3789d55233419d5, bc5dc7079c524560a94557305363e2cb
- **32.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:640; refs: 5c418fb54c6b4c94b53dcf590281dc37
- **32.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:640; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: e08c9f8d6c934036bc4857e55229ca7b
- **32.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:640; valid=true; value=1.0; refs: e14a7b2b382b40ee97ddf9eb1a6eabd3
- **32.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:640; valid=true; value=1.0; refs: 5f8e04dd0c8047f29b39dffa2fd7654a
- **32.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:640; valid=true; value=1.0; refs: 4e450781fa5f48e48b882dbdc137bb65
- **32.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:644; expected_effect="produce the documented effect of ArrowRight"; repeated 3 times through 32.6s; refs: 8e37e1b46fab41409a268762e099197c, c26f330e1a2f4ae3b218c0117d4c802a, fda6b1b726464ace9475103233680c96
- **32.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:644; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: bec09e10fdf24ed6bcd1b1c2adbeb9ff
- **32.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:644; valid=true; value=1.0; refs: ff1331a508f644faa1baf1de1ace58d0
- **32.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:644; valid=true; value=1.0; refs: 025b164dca5f4e2abebfc24fb9f50924
- **32.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:644; valid=true; value=1.0; refs: 81a8c919ed9d4a229011a382d829cd41
- **32.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:644; refs: 89f6e2c98d07474fbf67fe54466a1c72
- **32.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:648; refs: 9906a9a77b334074b4492a02a04895be
- **32.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:648; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: ad119ec02b4649a198447d46129b5e23
- **32.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:648; valid=true; value=1.0; refs: d96c6db465124940b0c96723b29cf1b5
- **32.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:648; valid=true; value=1.0; refs: 62f15f8737ba49b4847e93adb5bcaf91
- **32.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:648; valid=true; value=1.0; refs: 2919de92947b46cebdd8c07fa38f6d8d
- **32.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:652; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 5 times through 33.4s; refs: 686d7d16206545c4a703d83eda9a000f, 60058dc6cb5d4faa9af69b010fbb8f3c, 32c58916d5764278b52422a6e023c2a6, +2 trace refs
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:652; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 37.0s; refs: 60b18a9772c3499f97c6457248534d65, 69d6b7fe9b754ca8b49ada1f31d14372, 22fe08118e4f43839884f4a63bf62248, +20 trace refs
- **32.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:652; refs: bc993db2b5ce4c39aa81b3bbd9882275
- **32.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 3929e8b4b1c54144a6cabc946aaee24f
- **32.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:652; valid=true; value=1.0; refs: e9afb198c9964f51b1147d8a3c5a87ff
- **32.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:652; valid=true; value=1.0; refs: c8621e9a2a2c4836a8a3dae1dd5fb34b
- **32.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:652; valid=true; value=1.0; refs: 34d2338d85c44244b834bdc3cb591e1a
- **32.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:656; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: f677add72367452dbe439aa0882c20e3
- **33.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:656; valid=true; value=1.0; refs: d3d4af3deed14c31ac9fbd045c63fab7
- **33.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:656; valid=true; value=1.0; refs: ba737a883dbb41febefa8f7310a23e53
- **33.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:656; valid=true; value=1.0; refs: d3584c08a6bf4b4cbf4a6e1d115e5523
- **33.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:660; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 33.4s; refs: e282dff054714b358a79bff49e015757, cb99211c30f745ce9ba3920a87125192
- **33.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:656; refs: a8575dc07e4644acb5f222b6c6715bcc
- **33.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:660; refs: 3473172e9961424497c66d8c06845218
- **33.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:660; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 8c09654fcc2b4af18d28c0f6a5b76f61
- **33.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:660; valid=true; value=1.0; refs: 642e7a9d6b3f437bafe45506a51ebf8c
- **33.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:660; valid=true; value=1.0; refs: 07626c6f35854d3d9a69a3f8bbd1e991
- **33.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:660; valid=true; value=1.0; refs: 4c7285f01558445c8aaa155883e122fe
- **33.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:664; refs: 1b5e88ddb87b417e9d659b045971765b
- **33.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:664; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: e1734a3bb38a48fcb51dd1b4782e2731
- **33.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:664; valid=true; value=1.0; refs: 2190d8e4c4b648f98eef9c37f731d3bb
- **33.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:664; valid=true; value=1.0; refs: 601feeba777e4504be7da5566945d7d6
- **33.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:664; valid=true; value=1.0; refs: 13809e471b5f45ccbc75cfd4d0ef94d3
- **33.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:668; refs: 5c9469ccd85140db9f44ec5e7251adf0
- **33.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:668; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 057f23839ec746a689dda6d1eeb9b0a9
- **33.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:668; valid=true; value=1.0; refs: b3b6898ea79f4bf8a8ecdb4cdc5348b6
- **33.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:668; valid=true; value=1.0; refs: b812c9a25e444c1f9ccf9c521179249f
- **33.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:668; valid=true; value=1.0; refs: 4dcd2e0ab1ff475f9fd3c6a5fb3184a5
- **33.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:672; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 18 times through 37.0s; refs: d16988e173b84a769acf529b79b38a8e, ce475389d3ac46d78147cf83516f3620, f6d73cf681754da793fe28a3b564fa12, +15 trace refs
- **33.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:672; expected_effect="produce the documented effect of ArrowUp"; refs: 0fb3da27aba241c196883f67f514565c
- **33.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:672; refs: ef43e9c7d7d84cd686ea38269fa53432
- **33.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:672; valid=true; value=1.0; refs: dc2a50c6c70647919c633b9e9776f6a7
- **33.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:672; valid=true; value=1.0; refs: e92c5f87076745d78d2e99b1fc545dd0
- **33.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:672; valid=true; value=1.0; refs: 298843ebeabf4a599b69a3505d47bc60
- **33.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:676; refs: 808002a679d04738a0ddb1e4d52585c5
- **34.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:676; valid=true; value=1.0; refs: c81611c207374b7994841b41287ad305
- **34.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:676; valid=true; value=1.0; refs: c0a65458d0754b1a815c4c4dfd101917
- **34.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:676; valid=true; value=1.0; refs: 66ed3a8f04c0496a98fad6d862f9089f
- **34.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:680; expected_effect="produce the documented effect of ArrowUp"; repeated 9 times through 37.2s; refs: c97969849e9040bc81ea0e504046008d, 270f2ffc222547ba9cfb16131e1fa0ff, 6913edcb31c8465aa81416e59dadfdbf, +6 trace refs
- **34.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:680; refs: f72e6648ae474acb9b45f88fb83e6318
- **34.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:680; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 4e6a520ae3cf4418a4b5c78dcba5f243
- **34.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:680; valid=true; value=1.0; refs: eabfc15ce4e941cd8dc9515090d12581
- **34.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:680; valid=true; value=1.0; refs: 87b0355aef3e4daca3fdb435ae95f949
- **34.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:680; valid=true; value=1.0; refs: 2e1836bc88fa436885908238306cd759
- **34.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:684; refs: e3b9d9d679e2491388af50dcc47e69a6
- **34.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:684; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 0359c08fa49648c2a24ddbf66525c55c
- **34.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:684; valid=true; value=1.0; refs: 82bea7bf33a1412e8c45ad87425a6c4d
- **34.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:684; valid=true; value=1.0; refs: cd042d6f66c845dbbb2264c9547e90ff
- **34.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:684; valid=true; value=1.0; refs: 68095f178e054977985015b374c8b574
- **34.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:688; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 66f6b98564924d78a7a7bf0c079185d9
- **34.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:688; valid=true; value=1.0; refs: 369140c9384743349a1a381e3be6ede8
- **34.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:688; valid=true; value=1.0; refs: bb147f6dcb694312b117bf0cd985e682
- **34.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:688; valid=true; value=1.0; refs: b98196d3026d4af5bb06bb301c0a5bfb
- **34.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:688; refs: 39695a6c56c245e1873c8e1c5988ffb1
- **34.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:692; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 58959b0885bb419d8c24768f57f81208
- **34.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:692; valid=true; value=1.0; refs: deb3ba2fe6d74b49940fc5cd5ea3513f
- **34.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:692; valid=true; value=1.0; refs: ba66494b271f4881a0636c57ce8e5dd4
- **34.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:692; valid=true; value=1.0; refs: 42a4d2efb10c40e09b9a07b8facc448a
- **34.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:692; refs: e0380c7d1516455bbf233003c3511ce7
- **35.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:696; valid=true; value=1.0; refs: 016e6c2a63c6407b97d35814b4134107
- **35.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:696; valid=true; value=1.0; refs: ef7f08a0175f492f88fefbfc51a46a07
- **35.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:696; valid=true; value=1.0; refs: f185e10b6e1f4246a88125eb14d03725
- **35.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:696; refs: 66df08867d1c445eae027d7572c6efca
- **35.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:700; refs: ca4de560722d46c4a8a6be7fecb8c943
- **35.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:700; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 39b4571a149b4206bfeb220e66953037
- **35.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:700; valid=true; value=1.0; refs: cb3c795f881646688701148ae44dbd77
- **35.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:700; valid=true; value=1.0; refs: b2ba77d140624c32b156d4ae2b583030
- **35.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:700; valid=true; value=1.0; refs: 0d8b8f516e1841bbadfdf6986fc303b4
- **35.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:704; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 19abc834be8243a099eddee1f23620c2
- **35.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:704; valid=true; value=1.0; refs: 54238d377a404bdb8e5123385e6a49c1
- **35.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:704; valid=true; value=1.0; refs: d7a027eb24f34c4aa900575a739445da
- **35.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:704; refs: 995b18a46a63457193c748d96e39f80a
- **35.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:708; refs: f423e8bbb23a45bab759020fa4b1016d
- **35.40s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:708; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: 64c0877b213b49fc8215c21e9fd3e7c1
- **35.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:704; valid=true; value=1.0; refs: 3c06d632e5964b26bb4970315c3a7b69
- **35.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:708; valid=true; value=1.0; refs: 8a8beaa4bf4443d4a42704991154c9fc
- **35.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:708; valid=true; value=1.0; refs: 7fdda6ab1efc4e2da6b3db5c72df911c
- **35.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:712; refs: a74ca07dfa0f49479a5a51e6d4be0bab
- **35.60s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.80, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:712; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.8; entities=[]; refs: 8b06b18aa4ba42f8997c5651dabdf9b5
- **35.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:712; valid=true; value=1.0; refs: ae3da0680626426bbf73c0b5fc8e16d0
- **35.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:712; valid=true; value=1.0; refs: 170acaeaefe34196a49eccbb68dc5ce5
- **35.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:712; valid=true; value=1.0; refs: 40b91a5f636343e3ac09b7cb33d836ed
- **35.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:716; refs: 8243e8eb6de247e89239d79f045c5d7f
- **35.80s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.83, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:716; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.83; entities=[]; refs: 0722b4926c3a4294835d3de2c63a9cb9
- **36.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:716; valid=true; value=1.0; refs: 7f4b29af35a546fb850ac6d167fc4d30
- **36.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:716; valid=true; value=1.0; refs: 8c07ceea717648e28a9ae9bbc2c21a89
- **36.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:716; valid=true; value=1.0; refs: 4c39d2ac3dad445193ab391a8f2bfd42
- **36.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:720; refs: bf4082bf35e3430c894dc75db4a91221
- **36.00s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.83, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:720; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.83; entities=[]; refs: f0f729114b974d6fa48e96485a1a061b
- **36.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:720; valid=true; value=1.0; refs: 39684f17ebb649aca592eecccf9309c9
- **36.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:720; valid=true; value=1.0; refs: b36f9310ac6d4caf9c034aa4fd98eb36
- **36.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:720; valid=true; value=1.0; refs: 884d1c85af044868bc0e5311e6b0323d
- **36.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:724; refs: ab226696ed824019bfacc7a7b8e32220
- **36.20s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:724; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: 6b476eacf6c34266a5d6bb80d6ae71d9
- **36.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:724; valid=true; value=1.0; refs: 85375c1125bb46988ad2370a7ad765d4
- **36.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:724; valid=true; value=1.0; refs: 9fde481a264845079776b5a10f72c1a8
- **36.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:724; valid=true; value=1.0; refs: 787910715f9a4612b5727c98bb7b5e41
- **36.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:728; refs: deb3f278e33b47799ebad23678a4469d
- **36.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:728; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 2a51344a4a4643cda841804082a2b3a7
- **36.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:728; valid=true; value=1.0; refs: 59e5229794084f3b89abb48d63f91d6b
- **36.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:728; valid=true; value=1.0; refs: 0d8ecb802a224439bce0f5cf1118bc6e
- **36.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:728; valid=true; value=1.0; refs: 2cddcf53d6fa4ee084be79dd8dd1bbc0
- **36.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:732; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 57db447ae744411f9c4acb63a7980925
- **36.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:732; valid=true; value=1.0; refs: 04094e1b485749d096a822c4015e4a19
- **36.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:732; valid=true; value=1.0; refs: 62da79729cf248169391eaaba2dd61a0
- **36.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:732; valid=true; value=1.0; refs: 8083ffaba3bb4ad5acfe485a02c6fd83
- **36.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:732; refs: af5f12f3a6aa47aeb3e22755022f0b13
- **36.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:736; refs: 9a6575287308438586f17e9721876e68
- **36.80s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:736; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 191c8f8a45244408b72a229b7125110b
- **37.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:736; valid=true; value=1.0; refs: f112588c5f714108a9a37297d1df2bbb
- **37.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:736; valid=true; value=1.0; refs: ab7db2edeafe463ab9fae537b1ac6f72
- **37.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:736; valid=true; value=1.0; refs: a5d001660d0846b18b313315bb7535f7
- **37.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:740; refs: 50429a6f50534736b1fe6bdc8a747097
- **37.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:740; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 9e50a72f57db4097b9f2db96f80c4492
- **37.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:740; valid=true; value=1.0; refs: cd7bf89e90c24772ae225eb24bc7c7d6
- **37.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:740; valid=true; value=1.0; refs: a2ecfc6d261b4fad903a1f4d9404a385
- **37.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:740; valid=true; value=1.0; refs: 26d7c52e0f2d4fffb0f79ede6830808e
- **37.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:744; behavior="follow target:battery pickup:primary:entity:b4deb2f147:battery pickup:1"; action={"_behavior_expected_effect": "complete Traverse the turn-based dungeon, gathering nutrients from flowers and batteries,; target_id="entity:b4deb2f147:battery_pickup:1"; visual=appropriate; refs: 2d9eb2e21d2f478daa2cec7968aec45a
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:744; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=appropriate; repeated 3 times through 37.6s; refs: bc608361f0da4b80baf04acef4dbf02a, d2e4fe4383e4443cb102183432dda465, db3c0ce1d37c40d9bd12b941e8ce9c98
- **37.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:744; refs: 40c75227900f48aab65a761fcc90fd77
- **37.20s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.85, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:744; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: b3cbe17215124997b055e00bb077f0b2
- **37.40s | G4** Physical input dispatched: ArrowLeft; action={"_behavior_expected_effect": "complete Traverse the turn-based dungeon, gathering nutrients from flowers and batteries,; refs: 03415a252a904623ab8a09378c9c9ed5
- **37.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:744; valid=true; value=1.0; refs: ac030a1cac4642489f626a874a362cb8
- **37.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:744; valid=true; value=1.0; refs: b31217265f3c456692ab42ad6d46d670
- **37.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:744; valid=true; value=1.0; refs: 1c1fe251bfb24013b7a48f66796dcad5
- **37.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:748; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Traverse the turn-based dungeon, gathering nutrients from flowers and batteries,; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 8c4648e6c33b40888b920f8efb57b453
- **37.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:748; expected_effect="follow target:battery pickup:primary:entity:b4deb2f147:battery pickup:1"; refs: f0c3ea2b27454e5d9ee7ebdc7ba928f0
- **37.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:748; refs: bedda319ff234e51964ee7c41a2e19a0
- **37.40s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:748; refs: 7f61b9b0ed9b466b87cda4ef4c365f9d
- **37.40s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:748; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: 753ca3d10bf4475e8f9c53db82477e38
- **37.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:748; valid=true; value=1.0; refs: 29a142620e384f869e9bd7734f76150a
- **37.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:748; valid=true; value=1.0; refs: ed21d5aa7ebb4bf4aca1bf495852ccdf
- **37.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:748; valid=true; value=1.0; refs: 72b29a80cde54fbf9803f446dc81ecb6
- **37.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:752; behavior="follow target:battery pickup:primary:entity:b4deb2f147:battery pickup:2"; action={"_behavior_expected_effect": "complete Traverse the turn-based dungeon, gathering nutrients from flowers and batteries,; target_id="entity:b4deb2f147:battery_pickup:2"; visual=appropriate; refs: 9e9290d93e6645c59caa08f6820b784d
- **37.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:752; expected_effect="follow path:region:primary:general"; refs: a2b2ea47f75f4e9c9d33970ab761094e
- **37.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:752; refs: 39a4c97837824e1aa29a0cb65556f833
- **37.60s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.85, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:752; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: 6e4850fa841740ae85fd0c9b73b86703
- **37.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:752; valid=true; value=1.0; refs: 4e0edbf541474fb588834b0ca6e69bab
- **37.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:752; valid=true; value=1.0; refs: b61713cfaabd4f38a96867e59a74591a
- **37.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:752; valid=true; value=1.0; refs: 13f0dd91ecc94814b2574668b401d9cb
- **37.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:756; behavior="navigate left"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: ca825cea766d436792760c7989c9cfbd
- **37.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:756; expected_effect="follow target:battery pickup:primary:entity:b4deb2f147:battery pickup:2"; refs: 352eff6b6d114f8694c589543c462c29
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:756; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 39.4s; refs: c49a212f8c6e48aca5af06c89e470a5d, 239b702bf2444773a5e4f58f2189051e, 08ddbaad0d5649a28bcdfd3eeae8b7ee, +6 trace refs
- **37.80s | G3** G3 inference context validated at 22% utilization; obs=gga-1:blarglike:756; refs: 8a30400ba55244149ccbecb3fccfd663
- **37.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:756; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 940e69b0fb5d4f9e8eee6581ccc3d791
- **38.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:756; valid=true; value=1.0; refs: 9e0f376d719647f4aae47fcd14131452
- **38.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:756; valid=true; value=1.0; refs: d2d494bfc3a74eb9a1a735b1c49f59f2
- **38.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:756; valid=true; value=1.0; refs: e276a07979c248278cd046ef5365d751
- **38.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:760; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 16 times through 41.0s; refs: 72e7b3c40e0b4a2fb9107ebbad0720e8, be702810c317490a87a3433e10370c71, 170664e7a6444520847ac257ed289924, +13 trace refs
- **38.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:760; expected_effect="produce the documented effect of ArrowLeft"; refs: 1f1c6bf0877a432895b2cda4d0b6c6fc
- **38.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:760; refs: fe2d84dca5854c5c81cf0425a510c8d8
- **38.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:760; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 93954fd1f9ca4fc2a71ae9b2975f4915
- **38.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:760; valid=true; value=1.0; refs: 2b3ed90a106146f2b1efd99496ef4ad9
- **38.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:760; valid=true; value=1.0; refs: 7c49a00004304745abff4b56289e100d
- **38.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:760; valid=true; value=1.0; refs: b06a73b0fe5c4a139ec241f907b18a5d
- **38.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:764; refs: f18003f200d147888eb296f3e4f44d34
- **38.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:764; valid=true; value=1.0; refs: cd0e4b58112b4a35acd689a45d31c936
- **38.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:764; valid=true; value=1.0; refs: 3337a27412804e4bb84e994565cc3ccd
- **38.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:764; valid=true; value=1.0; refs: 774eaffcd9424fc4ae47cb5bff6bd5d0
- **38.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:768; expected_effect="produce the documented effect of ArrowLeft"; repeated 4 times through 39.6s; refs: 5dee3957806e49c78bc81de1002e5c5a, 382c8c0491b84636bc45d1c6fad35fad, a2b65f4fe288481598a13381c63e2737, +1 trace refs
- **38.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:768; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 3533149116654d9ca7b55dfcd28310e5
- **38.52s | G2** Entity state changed: player appeared; state="appeared"; refs: 575bb5fe728b49148cf644e76962f8a3
- **38.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:768; valid=true; value=1.0; refs: 2efd65e6a7a4486bacd8e0bb8eb011b8
- **38.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:768; valid=true; value=1.0; refs: ff432d5e9c6446948d3fce669f83d090
- **38.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:768; valid=true; value=1.0; refs: 2f99e10dc41d4c59afb64bfdaff85829
- **38.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:768; refs: e2cbfffbe48347d9a2ae2d1ddea309ae
- **38.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:772; refs: 22a54ca8c7924bf2ac32c290899b7cb4
- **38.60s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:772; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: d235e5e6784c467d99b6b099ce8153ed
- **38.79s | G2** Entity state changed: player moved; state="moved"; refs: ff6ee1170b074b09bb0d23ed7ce67182
- **38.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:772; valid=true; value=1.0; refs: 450e648814794d39b8e191f40937dcda
- **38.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:772; valid=true; value=1.0; refs: 756b783792274186b222cd05a9bb5898
- **38.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:772; valid=true; value=1.0; refs: 58a676a729df4f68808c61c938051242
- **38.80s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.85, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:776; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: 7551f5825705407695cc343a912687ea
- **39.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:776; valid=true; value=1.0; refs: 2238bdfb748a420f94e880e01814af6f
- **39.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:776; valid=true; value=1.0; refs: 517ca53cf4c74ff28d40e60869e2e908
- **39.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:776; valid=true; value=1.0; refs: 20482d9de6374867afb10488ab47fa03
- **39.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:776; refs: 3c1ef71878d94ba9a2fd9580a42fd41e
- **39.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:780; refs: 7fe610beb88c4ec7b86ee71ea7409c1e
- **39.00s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:780; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: d41ed0166b754a32954bd4b98049e008
- **39.07s | G2** Entity state changed: player moved; state="moved"; refs: 42ec21669360459e9fdf8554d8e4fbc6
- **39.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:780; valid=true; value=1.0; refs: e62d3e4ff16a48a3bcc9e595649fd487
- **39.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:780; valid=true; value=1.0; refs: 214565c745f644268ba86cfb305255c3
- **39.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:780; valid=true; value=1.0; refs: cfc636416d04442c966905960ad6299b
- **39.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:784; refs: dc92ed26a01740eb896efa3f1af583c2
- **39.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:784; valid=true; value=1.0; refs: 1fe534fc442047d298dc3cfac19444cc
- **39.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:784; valid=true; value=1.0; refs: 9a0773f2eb48453a8ac00911e1c97cf6
- **39.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:784; valid=true; value=1.0; refs: fada99fddd074e12a389d1ab3cc4feda
- **39.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:788; refs: d1a57a186e754218a1a9bbfd26cae30a
- **39.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:788; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: aff838f25c7c42c391c980467e686913
- **39.60s | G2** Entity state changed: player missing; state="missing"; refs: 1a8a3ee8e6e1415b8c728920cdce8089
- **39.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:788; valid=true; value=1.0; refs: 36beb2db63654c53b22bbe84cf80e258
- **39.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:788; valid=true; value=1.0; refs: ab3d0d23cb5c4b84aa7b44c1bdae719d
- **39.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:788; valid=true; value=1.0; refs: 08a165726921432a963fe5b749edb499
- **39.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:792; state="success"; refs: 693fc4123fbf45068e090b5e46e310aa
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:792; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: e47988b018044205984e53ec305e23a1
- **39.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:792; refs: fb79d0f4f00f43268c2872eb398b3e54
- **39.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 69f708a764494813a97ad3ca9109e8f0
- **39.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:796; reason="lifecycle_epoch_or_applicability_changed"; refs: 6d412cfa6fa848beb0738da94d84f474
- **39.80s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:796; reason="lifecycle_epoch_or_applicability_changed"; refs: 9249ea01ca6546d68d4a68dcfa411e3d
- **39.80s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:796; reason="lifecycle_epoch_or_applicability_changed"; refs: 40c33a42673d4c05804d6df9757dbebf
- **39.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:796; reason="lifecycle_state_not_applicable:success"; refs: 6760a9c5f8de4c16a125e55368a90226
- **39.80s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:796; reason="lifecycle_state_not_applicable:success"; refs: 5fac8260ddd640bdb0620f38c63bc12c
- **39.80s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:796; reason="lifecycle_state_not_applicable:success"; refs: dca086f8412a47d593329f53064f29a7
- **39.80s | G2** Lifecycle success; obs=gga-1:blarglike:796; state="success"; refs: 71ae9e6ef44b4696b72e49002185d4c8
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:796; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 40.6s; refs: d022b4bd5fdd47e4ab1ad6ed05e21e2d, ba0bd7e36cfe4f758dbea6f530161607, 50faf6d99f2c47beb179aa1d9d4a4487, +2 trace refs
- **39.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:796; refs: 5b8acc611920426e9a87e7f574952c23
- **39.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:796; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 7c5299c60d8e4c2395862111b0f938df
- **40.00s | G2** Lifecycle success; obs=gga-1:blarglike:800; state="success"; refs: b5ad5d9b17d04a3a94cd8ae3d833d8a1
- **40.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:800; refs: 1c7701b50cdd4dad8cc759147f841149
- **40.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:800; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 4091a9f89b4a4d90a2c3aee7836e2ec8
- **40.20s | G2** Lifecycle success; obs=gga-1:blarglike:804; state="success"; refs: d831fee76e694fc08538cb5a913c9640
- **40.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:804; refs: f0f18776b0ba4155b008b61c1876b19c
- **40.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:804; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: d1fcf62b988d4e5fbd790a071d8f35fe
- **40.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:808; expected_effect="produce the documented effect of ArrowLeft"; refs: 9398750a15924771858b130fcb234250
- **40.40s | G2** Lifecycle success; obs=gga-1:blarglike:808; state="success"; repeated 2 times through 40.6s; refs: f1144195185b4a94a9533a26f561a050, 4f2c5074d94c41acba1abbd460d731f9
- **40.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:808; refs: 8b754ee9b6b24c7eb18627ddc4c06255
- **40.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7735, identity=0.25, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:808; player_track_id="cpu-provisional:gga-1:blarglike:7735"; player_identity_confidence=0.25; entities=[]; refs: 89e5457f66a84fa2924dc65c9cfeeb6d
- **40.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:812; refs: 5ce98c222b104bc3934e55e4c5ab9b75
- **40.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10690, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_track_id="cpu-provisional:gga-1:blarglike:10690"; player_identity_confidence=0.0; entities=[]; refs: a72c9a4055054d84af82998b7f2d7e0f
- **40.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:816; state="uncertain"; refs: 1de2f509b67440648e7af1b2b7dbf596
- **40.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:816; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 44.6s; refs: e71a89596c6346979c9756b42ddabd6b, 7eda463bb1284611aad4c4e7bf7ac226, 66f2430a7c4d40b888faf3a9d77d6db2, +17 trace refs
- **40.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:816; refs: e1b5d5dad8bb4eb59fd3151c3aefde09
- **40.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10690, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:816; player_track_id="cpu-provisional:gga-1:blarglike:10690"; player_identity_confidence=0.0; entities=[]; refs: 29f61be54513411abb04373a1fb68440
- **41.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: b576ea4c14ee4de6b3e9758e8cd8dd76
- **41.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:820; reason="lifecycle_state_not_applicable:uncertain"; refs: 4a322b18891d4a3fa54d886427d04e44
- **41.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:820; reason="lifecycle_state_not_applicable:uncertain"; refs: 8cb24def6dfb4f6293406c066a5a7c4c
- **41.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:820; reason="lifecycle_state_not_applicable:uncertain"; refs: 0f192a4768b847e3a7e7bb0f368017e9
- **41.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:820; state="uncertain"; refs: 3407b7eb48774fb3a5fcf795e6253946
- **41.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:820; refs: e92accb8d5ea44fd9ce71f16ff2fd497
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1d1bcf97f7cf44bb9c03e50db1558e6c
- **41.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:824; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 41.4s; refs: 0de0591fdb434f1eb6a9a34ad0916243, 4825a3e625a940a59ae5fcd3ef1bda78
- **41.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:824; expected_effect="produce the documented effect of ArrowLeft"; repeated 8 times through 44.0s; refs: defde87f662b4fb5bf1fbf9676dc7d64, a941ee0b07f04fa2baede38c66580d63, bffd728103eb478b96ce9405a33b366c, +5 trace refs
- **41.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:824; state="uncertain"; refs: 6380cd4c7095400aa074d7fca0439523
- **41.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:824; refs: d87a9a17bd314b9f8d25bb3c0f30ba22
- **41.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11515, identity=0.24, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:824; player_track_id="cpu-provisional:gga-1:blarglike:11515"; player_identity_confidence=0.24; entities=[]; refs: 942de74c0c5248209fe37dbbd2ba4925
- **41.27s | G2** Entity state changed: player reacquired; state="reacquired"; refs: bcc5dda5ab7c4fec9e0277a2d1418a2e
- **41.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:828; state="uncertain"; refs: 731aea7666ce4d81b4051a64222e7df7
- **41.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:828; refs: 2b28f9db8f6d4ed0831b3f38e09cec78
- **41.40s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:1, identity=0.91, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:828; player_track_id="entity:1e6403efbf:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 02f751483c0b47b8804b2d45061f8159
- **41.55s | G2** Entity state changed: resource appeared; state="appeared"; refs: bd9319d6b8dc4ee288d3feb95985d88d
- **41.55s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9e522945a8da4d8c8810ff2334d556ea
- **41.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:832; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 16 times through 44.6s; refs: ca5d6408a4364808b14aa0074cd2426f, 7ff0b9ff3b634b07ba824f04bd263fa0, c53168e436a946f8954a74eb86a1a0c5, +13 trace refs
- **41.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:832; state="uncertain"; refs: 3dcdb30a89214a63ad15cf14238dd241
- **41.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:832; refs: 9d8b417dd7624ff19d1757576a819eca
- **41.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11556, identity=0.58, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:832; player_track_id="cpu-provisional:gga-1:blarglike:11556"; player_identity_confidence=0.58; entities=[]; refs: 7eb89d4ba2354dea973bc748ed7e722b
- **41.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:836; state="uncertain"; refs: 16ea170ef51345b5b303f205d16911c3
- **41.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:836; refs: fd9df0992c5c41009c0780f80f820925
- **41.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11556, identity=0.58, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:836; player_track_id="cpu-provisional:gga-1:blarglike:11556"; player_identity_confidence=0.58; entities=[]; refs: 8b7d6ce74f094c06b9ca3056fa75e519
- **41.82s | G2** Entity state changed: player missing; state="missing"; refs: a50231cac2394f1282bba2107d08f583
- **42.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:840; state="uncertain"; repeated 11 times through 44.0s; refs: 394c0acc13f4481e8b2de03c25808fbe, 354ed14181404de99e98e15223a7922a, 4bdb63b0c030408fb0a9047daeee1d01, +8 trace refs
- **42.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:840; refs: 6a17df66ce5848648bd9aed46818f674
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 33e100baa2164129aadf62ade4c61a37
- **42.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:844; refs: 083b7b319b6c45cda4a5667297041421
- **42.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11556, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:844; player_track_id="cpu-provisional:gga-1:blarglike:11556"; player_identity_confidence=0.36; entities=[]; refs: ef404f12dca6402892b36783b1f9ae9f
- **42.36s | G2** Entity state changed: threat appeared; state="appeared"; refs: 71e2d7f6a1ad4b348cf16a312fac4d48
- **42.36s | G2** Entity state changed: threat appeared; state="appeared"; refs: 2790964e50b34950ab598c62b7c57ca5
- **42.36s | G2** Entity state changed: threat appeared; state="appeared"; refs: 8e7c94263c1546a3be8f1e4836f80b06
- **42.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:848; refs: 008119477f4d413382ba540e1e119b2e
- **42.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11556, identity=0.36, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:848; player_track_id="cpu-provisional:gga-1:blarglike:11556"; player_identity_confidence=0.36; entities=[]; refs: 1a65adffebdc47aabe7a125429c3e996
- **42.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:852; refs: 358a3b6167564d57b0f8dd3e8adf586b
- **42.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 34de41bef1ac4bdabed07ae7a8acbbab
- **42.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:856; refs: de6946db12ed406d8eccac1f4e76410b
- **42.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:856; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3ec04f23202f402db5510eb13a5793ef
- **42.92s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 6a54bd2a87124894bcadfccd3d0177ec
- **43.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:860; refs: 1564c33975994eb2a4ec61e277e6491a
- **43.00s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:2, identity=0.82, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:860; player_track_id="entity:1e6403efbf:yellow_robot:2"; player_identity_confidence=0.82; entities=[]; refs: 846f60d937324707b86e098ab6abf0a5
- **43.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:864; refs: 044b6a163315453fbeebafa23703e1cd
- **43.20s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:2, identity=0.84, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:864; player_track_id="entity:1e6403efbf:yellow_robot:2"; player_identity_confidence=0.84; entities=[]; refs: 509eb9d1e5334110936b96b6b181a309
- **43.22s | G2** Entity state changed: threat moved; state="moved"; refs: 9ae2313b45ad4f38945ddb129888b296
- **43.22s | G2** Entity state changed: threat moved; state="moved"; refs: 3258dfcf0bff45729b8563c7258708a1
- **43.22s | G2** Entity state changed: threat moved; state="moved"; refs: c836b31833f84e45962984ef7fe92546
- **43.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:868; refs: bbbdb0997efc4fb7b3dd8444d197293f
- **43.40s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:868; player_track_id="entity:1e6403efbf:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: 7c07077a13ac4c09b079ce1220d969a4
- **43.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:872; refs: 2500cb2a9c2847eca3800f16cf5885ad
- **43.78s | G2** Entity state changed: threat moved; state="moved"; refs: 17789db907be4f16980042d7ec741693
- **43.78s | G2** Entity state changed: threat moved; state="moved"; refs: 78d9e3af2b3a4965aeba1bf754631396
- **43.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:876; refs: 021047e93adb4672969e9c0299da9b33
- **43.80s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:876; player_track_id="entity:1e6403efbf:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: 2d07a1c894234394821c708a3f8853b0
- **44.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:880; refs: 4656882598ad49c1b14c2b1a84148d1e
- **44.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:880; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 26d187e7dba1440cb11e643ca6dee7e7
- **44.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:884; state="active"; refs: b342471d696e49f5bf5b8647c49fe458
- **44.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:884; repeated 2 times through 46.0s; refs: cd868a3d6e234c62a91dadb54fb7756a, 60b07853ad4c4553b91a4834619511c1
- **44.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:884; refs: d297e0e5a0764cbf872584517f275c99
- **44.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:888; expected_effect="produce the documented effect of ArrowLeft"; repeated 3 times through 44.8s; refs: 6b97143aa829410e81e46310eb53003f, 763a4f832b904ad9b9e647541df27d72, 98d6e4d1cdf143229680e67e415d8a78
- **44.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:888; refs: 4a581a6a870d4611b4e1b7b367dddeb7
- **44.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:888; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 73b0a3eb1fc04e1582d729070bbacf67
- **44.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:888; valid=true; value=1.0; refs: 86180f5d26344c75a2abb2d47261041b
- **44.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:888; valid=true; value=1.0; refs: 7cade6b230d843a38fbcf2b2f3e6e641
- **44.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:888; valid=true; value=1.0; refs: d4d6b11095fa4092a543cdc666b363d5
- **44.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:892; refs: dfef823df59b44338f1de19edf1c6667
- **44.62s | G2** Entity state changed: player moved; state="moved"; refs: f9bf65b2f3584fe7848183b5e275dc4a
- **44.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:892; valid=true; value=1.0; refs: 319520dd875e40008ce9f820baff3445
- **44.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:892; valid=true; value=1.0; refs: 22af35e4622f422f90a5b09d25e5e90c
- **44.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:892; valid=true; value=1.0; refs: c3d1c8f8f85243c99250286ab64ff1d9
- **44.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:896; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: bf79825e4c9247a0b28b0db22a3c147f
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:896; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 9e512ff277214642a3b680d652e4493e
- **44.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:896; refs: 98a2cb1162e64994bf1c66dc6c47af2c
- **44.80s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:2, identity=0.85, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:896; player_track_id="entity:1e6403efbf:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: bc93e7170918434eb76892e2fbe42b4f
- **45.00s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: ceee7fe73f32485a92324a187aad0f9b
- **45.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:896; valid=true; value=1.0; refs: 10cccfaf1d344002969735cc08b1490f
- **45.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:896; valid=true; value=1.0; refs: 6940ec5a4b9e4c948a3047db4774aab6
- **45.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:896; valid=true; value=1.0; refs: e69cec5c7ed94b6a9751e7fce2d9d6a2
- **45.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:900; behavior="navigate down"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: fd9e59fbee394736b59ff659adc2df73
- **45.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:900; expected_effect="produce the documented effect of ArrowDown"; refs: f8b44d1d11454a6d85170539dd1c8a8a
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:900; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 6e5b448357dd4a268b6e624a86acf211
- **45.00s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:900; refs: a2b80cff053846c28054455031d9a55d
- **45.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:900; valid=true; value=1.0; refs: ac843d29393d4761a3d67a75b4eda67d
- **45.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:900; valid=true; value=1.0; refs: a85984cf289c4028be80a1983c80a48b
- **45.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:900; valid=true; value=1.0; refs: 7669eac5274048e28740d67a5c0d48d0
- **45.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:904; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: ef5c2a45bc9a4915b814eba76a08fc35
- **45.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:904; expected_effect="produce the documented effect of ArrowDown"; refs: 067655dc0b544283ad2f8f26d75a74ac
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:904; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 45.8s; refs: 6f2155112b9c417aa074652fffe4c685, 71cfa7f5ffea42b299689322abb4ce02, a93ea8ba9e8d4618b5035789ce46f382, +1 trace refs
- **45.20s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:904; refs: 291d6d9692334da69904a1773078d4cf
- **45.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 0be493171afd48b1b56ed22a14d170dd
- **45.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:904; valid=true; value=1.0; refs: 64f7f07eb12144ba881feabeaafcd934
- **45.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:904; valid=true; value=1.0; refs: 0b8cd6a652a74d8bbbe358fead1acc8f
- **45.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:904; valid=true; value=1.0; refs: 0ea3892828a64aeaad3ddd5280f48aca
- **45.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:908; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 3 times through 45.8s; refs: cdc2f5ad43ea4b23ae61c36bad3610ad, 69d2db3aa21e4bbf97f88ccb8af4da02, be34903b7c8544b7928392288b316611
- **45.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:908; expected_effect="produce the documented effect of ArrowUp"; repeated 4 times through 46.0s; refs: 91fffbada18e4112b07efded358db11f, bed8f617197e461f823faf7f846b13a6, 2d61b7e073ad4a96b22fa7c614b8d456, +1 trace refs
- **45.40s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:908; refs: 4972e08cd3e642659df43345bda83acc
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 7a99bd0499fc4757a9280433cb2a7581
- **45.47s | G2** Entity state changed: threat moved; state="moved"; refs: 8649f5f399224781864ace67a298c9db
- **45.47s | G2** Entity state changed: threat moved; state="moved"; refs: 95f9fd99c735424d96b0f9b12460a11c
- **45.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:908; valid=true; value=1.0; refs: f340eab956d14a038e0e975ed30f3cc8
- **45.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:908; valid=true; value=1.0; refs: cdc68a2dbb21448c999d4e5c0400ad3f
- **45.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:908; valid=true; value=1.0; refs: 352cb9ad9ae7439aa4f8d2a6f56f05fb
- **45.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:912; refs: 65d32e9a84924c3fb499949ce1d54850
- **45.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:912; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: aff12fa7f67844eeb2bc9fa2207430f9
- **45.76s | G2** Entity state changed: threat moved; state="moved"; refs: d455d61c4f994966806080dde7780f54
- **45.76s | G2** Entity state changed: threat moved; state="moved"; refs: c7bda88ea47e4da6a323eca7a4d7aaad
- **45.76s | G2** Entity state changed: threat moved; state="moved"; refs: f1e87c4fc9914152a65b2d30c932f6b6
- **45.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:912; valid=true; value=1.0; refs: 44a52d10cd8944f78e5e8fb95124910b
- **45.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:912; valid=true; value=1.0; refs: d9518995773c40d695170afd0e4bd1bd
- **45.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:912; valid=true; value=1.0; refs: 745ff8afd6174a43addc7333dd4c7863
- **45.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:916; refs: 93b523e627dc4c1ca14afb045ffd5e45
- **45.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:916; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f4869bb1ce924676b07371bd40270b35
- **46.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:916; valid=true; value=1.0; refs: 70b53c3e514b45e986ce55f44f2be3bc
- **46.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:916; valid=true; value=1.0; refs: 4868b98e3cdd4f9dac705f051b53f2a8
- **46.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:916; valid=true; value=1.0; refs: a2177956b78a479aaf5c709dfeaed4bf
- **46.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:920; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 10 times through 47.8s; refs: b4ee803ea5e7429e945fb6cf110183cb, 19c0a836e9d14a62812678e2e0cf13ca, c38c0da8bd62493e8c6b77ac4c05910b, +7 trace refs
- **46.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:920; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 47.8s; refs: fd544c69a49648b28579d048b4e9dbd4, 9a86fb074a0f4bc3b898241e1b0da84e, 4999a988a3d846bdb6c919f0e0a1dc8f, +7 trace refs
- **46.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:920; refs: 278f7d30334e409f91fb839f532f14fd
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e8ebad14e9c64400b359687e907dc8ab
- **46.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7623fff889d042e4bfbd44d1ea5e6006
- **46.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:920; valid=true; value=1.0; refs: 275f9f18aa21460cb531e5cac99ce4ad
- **46.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:920; valid=true; value=1.0; refs: 35b3c3183bb646ceb11e9ca7c379c899
- **46.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:920; valid=true; value=1.0; refs: 80db87746f4f417da0791d79d2d8b8e5
- **46.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:924; refs: fdb5c272ae5b4fbcaf5634b5edeeaed2
- **46.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:924; valid=true; value=1.0; refs: e7957201fd6141c999f0f5a8e2ad1ea7
- **46.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:924; valid=true; value=1.0; refs: 46e6bcb827b641a3b73dcc63ff397322
- **46.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:924; valid=true; value=1.0; refs: 9f9204bde24649519c25e5ba1cbc8682
- **46.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:928; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 46.8s; refs: 43557c5da8b2477aa4ad223db3043b76, 90ba1afe8593452186b256fae90820f4
- **46.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:928; refs: 46ea2e6895e24bb0a5c6b7740ee792ab
- **46.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:928; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ead81def86744ace8d32b94649f42b7b
- **46.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:928; valid=true; value=1.0; refs: f1805c14e29f48daac0eceeff0828025
- **46.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:928; valid=true; value=1.0; refs: 29dd5a629d4146968ca464968dd05270
- **46.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:928; valid=true; value=1.0; refs: 3129855aefff43f6af0d7738baeb1d04
- **46.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:932; refs: 2a376c9b5dfb4afda2091e7fe9667416
- **46.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:932; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d1c8db8b302f4dfc923f22087f3787bf
- **46.60s | G2** Entity state changed: threat moved; state="moved"; refs: c93e1bd3fe1b4ca7a436602fe71a302b
- **46.60s | G2** Entity state changed: threat moved; state="moved"; refs: e52e18decb7c4092b59d7792c8e93b27
- **46.60s | G2** Entity state changed: threat moved; state="moved"; refs: 4907eda5d6904a16bbc555463993b8fa
- **46.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:932; valid=true; value=1.0; refs: 395d3fb64c364ed08d5fed010b750990
- **46.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:932; valid=true; value=1.0; refs: 7fb806996b9c4c0c8e906ef0ac8dfa60
- **46.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:932; valid=true; value=1.0; refs: 752072c66535404ea62dee4607ba89ba
- **46.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:936; refs: 21da3780bef84b6ba676bc4dfd8b32cd
- **46.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:936; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 7eab6224da1946b9918af86b4883ef32
- **47.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:936; valid=true; value=1.0; refs: 164f0c57fdcc4124b4f3f9a6dc6cf3c0
- **47.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:936; valid=true; value=1.0; refs: 7c25e6ef963141afabe928d89e605b70
- **47.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:936; valid=true; value=1.0; refs: 2204afeceed54ef19bbf7d1235fec6c1
- **47.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:940; refs: 879f647edba24cb3928e029580dfd650
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6d67cc51cd88461483c417d439981fd6
- **47.17s | G2** Entity state changed: threat moved; state="moved"; refs: 49b7cc2b295f46209b56a5ea3ba47a57
- **47.17s | G2** Entity state changed: threat moved; state="moved"; refs: fa989ff0692e4b48bc90e8989aba5cf9
- **47.17s | G2** Entity state changed: threat moved; state="moved"; refs: d7eda44721994a96b9420359a81b6ac0
- **47.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:940; valid=true; value=1.0; refs: 2ced03f3ce4c4c46aaf8c56c33050a1b
- **47.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:940; valid=true; value=1.0; refs: d7ce546a836044ada039a5aa6af53140
- **47.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:940; valid=true; value=1.0; refs: 30ac4452c5a24dcbbb88763f97f80689
- **47.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:944; expected_effect="produce the documented effect of ArrowDown"; refs: a1d30db86fc84486b0be906b6634a1d7
- **47.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:944; refs: 011797902435465f824884557e6cf7db
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: dc7145f605eb4d58a0ceaa43c68354fc
- **47.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:944; valid=true; value=1.0; refs: 98e7c2845e824ca3830ac02c3c907193
- **47.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:944; valid=true; value=1.0; refs: d92eb2fc926948fe804aba2a2a85cdbf
- **47.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:944; valid=true; value=1.0; refs: 5740f660e5344941adef3c05c6f993e5
- **47.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:948; refs: 2fe6d5ea12e4431e850c477e2417f28b
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: efb4152f4fd949c09abd226f6c59dea2
- **47.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:948; valid=true; value=1.0; refs: dbf620f1312c41379c9a97c664da069d
- **47.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:948; valid=true; value=1.0; refs: 5db6870f828e4c829ec95f7b00d7ae47
- **47.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:948; valid=true; value=1.0; refs: 76acb9a9c2c94337bf54170452f1ec7d
- **47.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:952; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 48.0s; refs: 4292f272a3a547029526c6f18b6581cc, 344129c3ae2a43bb847a1fae8ba5061b
- **47.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:952; refs: ebadca6e81d74eeb936085009cd7cac1
- **47.60s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:952; player_track_id="entity:1e6403efbf:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: dc5474999e4e4c1ab5f0b609d413b1cc
- **47.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:952; valid=true; value=1.0; refs: a3df2467a25b4e199779e70b504f36a9
- **47.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:952; valid=true; value=1.0; refs: 3079eed72f6d45f3ba6fa29cc7c22ddf
- **47.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:952; valid=true; value=1.0; refs: 900dc0dd7c6b4830be7d9c05c1193430
- **47.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:956; refs: ca23ec2933ca47f88b51a7a3def6f906
- **47.80s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:956; player_track_id="entity:1e6403efbf:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: c4320e4f0d2348f88e5a1eb274c65558
- **48.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:956; valid=true; value=2.0; refs: 283fe7ee3dd049b184a5ba248a1d51c0
- **48.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:956; valid=true; value=1.0; refs: 6c6b5a461eaa4c268ebf9f87deabfc10
- **48.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:956; valid=true; value=2.0; refs: 6a2ca455805e46b5b0602ad6865e3634
- **48.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:956; reward=0.9; refs: 5f44540637c1487fa9c3b6f0f629b52b
- **48.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:956; reward=0.75; refs: 954d019ea11c4d55876bc2683301f6a6
- **48.00s | G3** CPU selected wait; obs=gga-1:blarglike:960; behavior="avoid threat:pink flyer:primary:entity:8e2fefdb63:pink flyer:4"; action={"_behavior_expected_effect": "complete Traverse the turn-based dungeon, gathering nutrients from flowers and batteries,; target_id="entity:8e2fefdb63:pink_flyer:4"; visual=unclear; refs: 7fbe6745698b45a39ca9be0c77b46474
- **48.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:960; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: bdf6ff5007a84e29900097d129daabc1
- **48.00s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:2, identity=0.85, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:960; player_track_id="entity:1e6403efbf:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: 4aad36255bc54ad3a27d99ffd65cad50
- **48.05s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 48.63595076499041s; refs: 9aa8994695ee4a8cb38da2702e02a038, 6581ea3e1e0240f580b84e102fdd35cd
- **48.05s | G2** Entity state changed: threat missing; state="missing"; refs: b7c4a56f4f904f6f9b40532bcdc933f6
- **48.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:960; valid=true; value=2.0; refs: c92fed9aa1a24fd2aae763f843bc9faa
- **48.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:960; valid=true; value=1.0; refs: 2e545b739a4c44a48790d18a2117c506
- **48.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:960; valid=true; value=2.0; refs: 38fa7861cc0b49c1a7613e291f394201
- **48.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:964; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 49.6s; refs: 76aed51393cf445eae4af0cf15209600, ac89f701ac3848bfaffcbb8acfcb9cfd, d4dace0ab3a643a6a584271a361a4830, +5 trace refs
- **48.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:964; expected_effect="avoid threat:pink flyer:primary:entity:8e2fefdb63:pink flyer:4"; refs: a2b25a1822ac4dd0a829d25be109a3ea
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:964; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 49.6s; refs: 6420b8547f8542c4b8edf71e2ef12205, d4cd3ba5d28f46afad7e4e35a90153e5, 5dccb9aef736413ab08a72bfa01dbf79, +5 trace refs
- **48.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:960; refs: 287c400543d54dfb8a695ed31c073be7
- **48.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:964; refs: 020fa9293fe04cef889b6e6221593cfe
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 49a478dd7ebf4168b1134d1b1fd7a7fc
- **48.33s | G2** Entity state changed: player missing; state="missing"; refs: c2f5f88df8764d79898a8f29e7b57166
- **48.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:964; valid=true; value=2.0; refs: 668b9122865944fd8988d279f296eea8
- **48.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:964; valid=true; value=1.0; refs: d3afaaee7143442886957771019dc354
- **48.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:964; valid=true; value=2.0; refs: f23fbc845d394806b5ed96df00a3dc63
- **48.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:968; refs: 98c38685c6f14e4387b6a5d48a181142
- **48.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:968; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f16aa92c8c764fed8f847bdab149cfe5
- **48.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:968; valid=true; value=2.0; refs: b4069d2b034e49cc919bbd664e68dee7
- **48.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:968; valid=true; value=1.0; refs: 60704fa5d8194556bb6af4d021aa2bff
- **48.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:968; valid=true; value=2.0; refs: 86a86d9e5ac34cb0b19485215e022087
- **48.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:972; expected_effect="produce the documented effect of ArrowDown"; repeated 4 times through 49.8s; refs: a1c6710bca2941aaa37f72836b44721d, d89a5bce4eb24d5486d2906a3fe7830c, 381196d050ba4b1192df206bce9bdc91, +1 trace refs
- **48.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:972; refs: 9302f9e5368a4669bd04839ca4162606
- **48.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:972; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d03da0d2756644feaaf03dc50918ecbd
- **48.64s | G2** Entity state changed: threat moved; state="moved"; refs: 097220a426af4d7e9b181cb5b29dea72
- **48.64s | G2** Entity state changed: threat appeared; state="appeared"; refs: d86dd3ff628a44f18f3cb1380050e25c
- **48.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:972; valid=true; value=2.0; refs: ab777e0c01db40009b90c3872a906f2a
- **48.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:972; valid=true; value=1.0; refs: 874d01c1174740dca2805a4044567f69
- **48.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:972; valid=true; value=2.0; refs: 3969ddb8325e41898570818a53cd08e9
- **48.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:976; refs: 3dbd822718684fb78b6e06f25b8d933b
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 2bebc2b724214d38bd4563a1568d3183
- **48.90s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 26d7620c3258453a975228dc41b18f38
- **49.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:976; valid=true; value=2.0; refs: d333b68cb82a4d649f20bdaf1599b110
- **49.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:976; valid=true; value=1.0; refs: 667254b691df424c81b26a07ba7fee9a
- **49.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:976; valid=true; value=2.0; refs: edfda577b714419dae14fad92de3bd05
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e7b65c4fe3b245f6bafda481f57ab49b
- **49.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:980; valid=true; value=2.0; refs: d040474eb8b849ebb97b88c177e3774b
- **49.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:980; valid=true; value=1.0; refs: 66978a1d5fa94ffd9696763307c82688
- **49.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:980; valid=true; value=2.0; refs: 6a50056db4af48e58b434e76d1224ff1
- **49.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:980; refs: 69cc3dd419a9404cb16f9bcf16c80d8b
- **49.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:984; refs: 5e4b25092da644aa8c0e6b2972ace2e9
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 75b7f37d13db4bdfbe0428a6ce8f8800
- **49.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:984; valid=true; value=2.0; refs: 00ab8099cf1544eb9d50b72896615b90
- **49.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:984; valid=true; value=1.0; refs: f9cac2084ac94544ae1209fa763dcd9a
- **49.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:984; valid=true; value=2.0; refs: 36dbe478deaf482cb7218b0f6720c115
- **49.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:988; refs: 0b6ff1883c0446979584c6a9d46fb6d5
- **49.40s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:4, identity=0.70, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:988; player_track_id="entity:1e6403efbf:yellow_robot:4"; player_identity_confidence=0.7; entities=[]; refs: d1d0b7cf294b47cd936ffcac6e333f84
- **49.47s | G2** Entity state changed: threat moved; state="moved"; refs: f9dc45503b39442b81f53494e0b1474f
- **49.47s | G2** Entity state changed: threat moved; state="moved"; refs: 5e22d34e47aa408f8574f74856adc598
- **49.47s | G2** Entity state changed: threat moved; state="moved"; refs: 8ede59461be94f518bedf19526ffe659
- **49.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:988; valid=true; value=2.0; refs: 55cad5acd5c14f3aabf554ea88e8c19a
- **49.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:988; valid=true; value=1.0; refs: e6360705894d498e87f8f50c67c1d471
- **49.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:988; valid=true; value=2.0; refs: be894f81e3eb4562a09b3671abdcf080
- **49.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:992; refs: 2a6deaf7582e40ffb9d4330fad7fd842
- **49.60s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:4, identity=0.70, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:992; player_track_id="entity:1e6403efbf:yellow_robot:4"; player_identity_confidence=0.7; entities=[]; refs: 2db0c20955224b66993dde1ef000cf74
- **49.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:992; valid=true; value=2.0; refs: f177501aae5149c0a7746d0ed4f870d7
- **49.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:992; valid=true; value=1.0; refs: d56e7e73eb7d45e795fa1c0cf9e47735
- **49.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:992; valid=true; value=2.0; refs: a9284061d8104e0db48a5fb8ffac79c2
- **49.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:996; behavior="navigate right"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: c7a8db0d34094cf89a07ae8d558402ac
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:996; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: da4e0784f48d4b609705d534de2d330f
- **49.80s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:996; refs: fef2badee59d4709a4a4514ad3c55d3a
- **49.80s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:4, identity=0.70, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:996; player_track_id="entity:1e6403efbf:yellow_robot:4"; player_identity_confidence=0.7; entities=[]; refs: 1050af9e9bf64ca5a18afd36ceab07b3
- **50.00s | G4** Physical input dispatched: ArrowRight; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; refs: 52b7844358944f39b80e4fa47d9b4e04
- **50.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:996; valid=true; value=2.0; refs: 72557ad90c444f2b90f52b375fc59fd8
- **50.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:996; valid=true; value=1.0; refs: df11c324990b416a922ef39fccff83f8
- **50.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:996; valid=true; value=2.0; refs: a060d04096454c5e80825b2264ca37b4
- **50.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1000; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=inappropriate; refs: c0361d279c344bf99459c030033a5ffd
- **50.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1000; expected_effect="produce the documented effect of ArrowRight"; refs: 5b030bead7124eff828a685b0a289c8f
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1000; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=inappropriate; repeated 9 times through 51.6s; refs: 867310bed2234360bde8790351832074, 7b3d80f2ac0c448aa76b9d694e93365c, 4cdedf1d124e4a7890f359e9f111a1bb, +6 trace refs
- **50.00s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1000; refs: 6630bbf3b1884666aa7546f932d9c425
- **50.00s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:4, identity=0.73, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1000; player_track_id="entity:1e6403efbf:yellow_robot:4"; player_identity_confidence=0.73; entities=[]; refs: 60ca942d47da40e4a3a61f1e872573cb
- **50.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e5c8eb70a8a04a989b4ac37297ecdcfc
- **50.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1000; valid=true; value=2.0; refs: 3301a354bf66471682acf84002b53bb7
- **50.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1000; valid=true; value=1.0; refs: 6eae927e33334291a0492a1b218c7cc9
- **50.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1000; valid=true; value=2.0; refs: c6827e7acfc245d7bd3c827539ca6faa
- **50.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1004; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 6a474797d5da45ef8aefb79d56d52f29
- **50.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1004; refs: a80999056dfb4f6c83b5aa273e829ce7
- **50.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:13381, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1004; player_track_id="cpu-provisional:gga-1:blarglike:13381"; player_identity_confidence=0.39; entities=[]; refs: b7acb50850904dd2938777d8d066624f
- **50.29s | G2** Entity state changed: player missing; state="missing"; refs: 4b6eb95254364cfbb68c38e22961c782
- **50.29s | G2** Entity state changed: threat moved; state="moved"; refs: 2de9e176b24d4a6a8b0295540fd55dc5
- **50.29s | G2** Entity state changed: threat moved; state="moved"; refs: a53494583e7a40e88e7ac50a9ee54f0f
- **50.29s | G2** Entity state changed: threat moved; state="moved"; refs: d11b22477baa4565a16b57565c90896a
- **50.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1004; valid=true; value=2.0; refs: feb9cf8e16294e9eb7f9139632937b7e
- **50.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1004; valid=true; value=1.0; refs: 5a8dd99cb8ca4e2194f2ab72d6306dde
- **50.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1004; valid=true; value=2.0; refs: c7514ecdcd104fff8d5383848c039f7c
- **50.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1008; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 26 times through 55.4s; refs: 70b89e59875042bd9a8fb235a4ff3f97, 5080461cb584474b847f4665309b6c2f, 72a41ac798934f85bf8c8c24c7d4b48e, +23 trace refs
- **50.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1008; expected_effect="produce the documented effect of ArrowDown"; repeated 3 times through 51.2s; refs: e6841cc6614945e4b1beec2755ab8436, 78d120507ff84a7a9f7ed5e13940d0a8, 710b6cfec628494699d689a5d40a00df
- **50.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1008; refs: 6f2045c52a0a41d4b133d396c26a9c74
- **50.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:13381, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1008; player_track_id="cpu-provisional:gga-1:blarglike:13381"; player_identity_confidence=0.56; entities=[]; refs: 520a4695f28343a69eab21297f6b6ec8
- **50.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1008; valid=true; value=2.0; refs: 65ea2f61da924652b31376754be33629
- **50.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1008; valid=true; value=1.0; refs: 9c1d8913894542969c2e53eb78584332
- **50.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1008; valid=true; value=2.0; refs: a01d5f9d2ee5448a998d8d19936b5689
- **50.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:13381, identity=0.33, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1012; player_track_id="cpu-provisional:gga-1:blarglike:13381"; player_identity_confidence=0.33; entities=[]; refs: 17503a9d29dd42c0b29b30fd098fdc48
- **50.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1012; valid=true; value=2.0; refs: 73274905291049d59c99dd0b3047121d
- **50.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: 6c704ada942648318357224df41fa1b2
- **50.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1012; valid=true; value=2.0; refs: a1e6294e62f846eeae290bf371e461d8
- **50.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1012; refs: 2ab252ac74f3476788932d202f073015
- **50.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:13381, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1016; player_track_id="cpu-provisional:gga-1:blarglike:13381"; player_identity_confidence=0.0; entities=[]; refs: 2d4aeb3bec52452a9f9617b547794e6f
- **51.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1016; valid=true; value=2.0; refs: 9b05f6c8ab6741d9bd8d205517915910
- **51.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1016; valid=true; value=1.0; refs: 400ba9817e064e97a1af67d4242d10d3
- **51.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1016; valid=true; value=2.0; refs: 8c2e7269339c4458bb0e000ad839c145
- **51.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1016; refs: e6f283ca6d7e4c6ea9f5b003feac5cac
- **51.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1020; refs: 870d71387c8c4ac1996f3adbc50e62bc
- **51.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:13381, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1020; player_track_id="cpu-provisional:gga-1:blarglike:13381"; player_identity_confidence=0.0; entities=[]; refs: 667f61682c66434691dab632249abd48
- **51.15s | G2** Entity state changed: threat appeared; state="appeared"; refs: 434f3f5c4e5b4f69b2d086033c4e2f30
- **51.15s | G2** Entity state changed: threat moved; state="moved"; refs: 4f3c98db7f9f4f3493affbeff152cbf5
- **51.15s | G2** Entity state changed: threat moved; state="moved"; refs: bedef78255f94529a2bb02960849a994
- **51.15s | G2** Entity state changed: threat missing; state="missing"; refs: be594ec6e394442c988f63f910857b8b
- **51.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1020; valid=true; value=2.0; refs: a04452a537684d109d6720e77bd5907c
- **51.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: a2f80cb3a044429b8ab6af51b180befe
- **51.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1020; valid=true; value=2.0; refs: 818100a0c684487e80c6d5dc74d180d8
- **51.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1024; refs: e3028a0214594b57947f062469514ac3
- **51.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:13381, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1024; player_track_id="cpu-provisional:gga-1:blarglike:13381"; player_identity_confidence=0.0; entities=[]; refs: ea078d12ea0b4c318940e70d397894c4
- **51.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1024; valid=true; value=2.0; refs: 29e77ca3de2a4d798f7045d6692e51c3
- **51.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: e970ba4ae00a4678aacfdc0bc8b9573c
- **51.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1024; valid=true; value=2.0; refs: e1d9388fe5384da086b82f171cc1f797
- **51.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1028; refs: c4ee886603234271a17246dff8788f3b
- **51.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1028; refs: c0cec9e7d80d433693b21f4a7d3b6d27
- **51.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:13381, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1028; player_track_id="cpu-provisional:gga-1:blarglike:13381"; player_identity_confidence=0.0; entities=[]; refs: 8a2e6039df0c4de1b109cd3f2996df3a
- **51.43s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 0b0ca05af1154e0298f181ba41328ba8
- **51.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1028; valid=true; value=2.0; refs: 12aa04a66ea44327bc4d522fca96de76
- **51.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1028; valid=true; value=2.0; refs: 8b4fa43b4025402a954de8062109be3d
- **51.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1028; valid=true; value=2.0; refs: 402628de99f04eb7b3f7551e0cae671c
- **51.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1028; reward=0.9; refs: 907d1923f4c34d508849668c7dd65ce1
- **51.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1032; expected_effect="produce the documented effect of ArrowDown"; repeated 21 times through 55.6s; refs: d56edabe55764fd9b50b9b4043db4744, 0301bb49a0eb4cbea6aabfe0cecf8f81, 14485f81297e4864996e84622eb9f6cb, +18 trace refs
- **51.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1032; refs: 312fcf9df99748ac88a93f3f2aeb9ccf
- **51.60s | G2** Spatial snapshot changed: player=entity:1e6403efbf:yellow_robot:2, identity=0.85, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1032; player_track_id="entity:1e6403efbf:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: fae6bc6369c742ddb2c802ade216e1d1
- **51.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1032; valid=true; value=2.0; refs: dc7a2227230346adae36b8a599b558e2
- **51.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1032; valid=true; value=2.0; refs: 60ba60eb89aa475a8b48f09067c2880a
- **51.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1032; valid=true; value=2.0; refs: 2e996507fa554567ad0e7e34e07b1801
- **51.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:1036; state="success"; refs: 6b90f9aee45248f5aa4c14a85a9eae8c
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1036; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 8c9f4c5b761a4e2cb426f6ccf5022656
- **51.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1036; refs: 9d9eab3c7cc049dbbc127d1b1025cde2
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: faf38aae19e24f3983eba4abf4e74927
- **52.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1040; reason="lifecycle_epoch_or_applicability_changed"; refs: 934b6e48438243999d397ea63d7d8207
- **52.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1040; reason="lifecycle_epoch_or_applicability_changed"; refs: 18da6631dd05478094476e1150a508c3
- **52.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1040; reason="lifecycle_epoch_or_applicability_changed"; refs: 83bff1901d4c4e8a9a96196f270ee85b
- **52.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1040; reason="lifecycle_state_not_applicable:success"; refs: 2c3021d5e46b408ea24e118a4d42f8e3
- **52.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1040; reason="lifecycle_state_not_applicable:success"; refs: d22fdff972554c27a1e45c630dd47c6d
- **52.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1040; reason="lifecycle_state_not_applicable:success"; refs: 5e690cc2abdd4f1da11967b29095ca15
- **52.00s | G2** Lifecycle success; obs=gga-1:blarglike:1040; state="success"; refs: 9b25f5ef2a4f4f85a3f76a43b4187e5d
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1040; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 40 times through 59.8s; refs: 04bc2a54c1d54bdfb9aee9b07e5f526a, 34c46aaf47b94e8b927d7a0f49edc946, 4fa77457ad8f4e4c8554266a33783200, +37 trace refs
- **52.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1040; refs: 49cf4aafcb834eddaad6d4a428c077f8
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 61234de062914589b69a054c7ee5973b
- **52.20s | G2** Lifecycle success; obs=gga-1:blarglike:1044; state="success"; refs: 3c383da7c78b41ff83e5ab2fe412f6e5
- **52.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1044; refs: ad161c579a3a4439bcdf8dd0b39667da
- **52.40s | G2** Lifecycle success; obs=gga-1:blarglike:1048; state="success"; refs: 8ba05223cf6a4d1796abac21eb2ced26
- **52.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1048; refs: 8419ef926f544f0e84f01ac6b9f94fec
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fa385fc1467b45f4afef323f72739db7
- **52.60s | G2** Lifecycle success; obs=gga-1:blarglike:1052; state="success"; refs: b2f57ded40c1441887b3f9e0259187aa
- **52.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1052; refs: 190a4f36bf264ed49d27855f436a23b8
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 739e34f0d24d47d6b8b1897ffa0afab8
- **52.80s | G2** Lifecycle success; obs=gga-1:blarglike:1056; state="success"; refs: 7b3f9e1fe7fe4c82acde6bc51b93d9fc
- **52.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1056; refs: 9db2b574494540e68007a86c9efefbb5
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8d3a9de540e741bfbb29c500523736d2
- **52.84s | G2** Entity state changed: player missing; state="missing"; refs: b976fbcd2c4342719a7f61fb7d9cec43
- **53.00s | G2** Lifecycle success; obs=gga-1:blarglike:1060; state="success"; refs: b95c09e912644dd0a37842cade7ec09b
- **53.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1060; refs: 0be9c5e570454429b698b4a9a2a01499
- **53.20s | G2** Lifecycle success; obs=gga-1:blarglike:1064; state="success"; refs: b3d3a957a7da4daea0242fb6f753c543
- **53.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1064; refs: 47427b6bdae440ffba6cedf8e936ae48
- **53.40s | G2** Lifecycle success; obs=gga-1:blarglike:1068; state="success"; refs: 64725141a2b9490fa07e7e8354beff7b
- **53.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1068; refs: 7b2189804ac7489bacb394604f10fc28
- **53.60s | G2** Lifecycle success; obs=gga-1:blarglike:1072; state="success"; refs: 2ba8b0b4fadf4632913b8eb07c19eefe
- **53.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1072; refs: c4f100f78bf04aad81e5e22a2e763ef2
- **53.80s | G2** Lifecycle success; obs=gga-1:blarglike:1076; state="success"; refs: e67cc624a8724a41837728d5c4638f0c
- **53.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1076; refs: 895f7404a105423f8fddc83f74a3d6f2
- **54.00s | G2** Lifecycle success; obs=gga-1:blarglike:1080; state="success"; refs: 35da07ab1cee4cafa1620304a5dd3331
- **54.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1080; refs: 5fdd0303c2bc4c45a9fa944014db0fc5
- **54.20s | G2** Lifecycle success; obs=gga-1:blarglike:1084; state="success"; refs: 3fa455fce8574818bceb08bec8a7a13b
- **54.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1084; refs: 9cf24e3c176047a7a8d38ab986448d35
- **54.40s | G2** Lifecycle success; obs=gga-1:blarglike:1088; state="success"; refs: d0bdb908f5c443228cd5761d560a00ce
- **54.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1088; refs: a8709556b8444b308654878d96c17495
- **54.60s | G2** Lifecycle success; obs=gga-1:blarglike:1092; state="success"; refs: 5e7efd3e661842f6be02c8a566fe113f
- **54.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1092; refs: 98cadc26189f49deb4568d273cc33cbc
- **54.80s | G2** Lifecycle success; obs=gga-1:blarglike:1096; state="success"; refs: 6b9d70027c614994bca999f4935c1fdc
- **54.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1096; refs: f088e307b3a6460e92a5d72401aaec64
- **55.00s | G2** Lifecycle success; obs=gga-1:blarglike:1100; state="success"; refs: 89d57ce280da4d20922a9ef13fe4b27a
- **55.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1100; refs: 39949d27f4204790863ab2355e5a5c84
- **55.18s | G2** Entity state changed: player reacquired; state="reacquired"; refs: b82ca5f3b2b74de4a17357fa3f234159
- **55.20s | G2** Lifecycle success; obs=gga-1:blarglike:1104; state="success"; refs: 649246d359a0433988fafdeecbf15cd2
- **55.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1104; refs: c24540cdf942401dbda1a26d295d13a1
- **55.38s | G2** Entity state changed: player missing; state="missing"; refs: fbc43d5918a54a6786d744c03bc732c9
- **55.40s | G2** Lifecycle success; obs=gga-1:blarglike:1108; state="success"; refs: efb5b34d39364963b1ac174f4e0a4e97
- **55.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1108; refs: d2612656b1d644728c21fafed546a06f
- **55.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1112; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 22 times through 59.8s; refs: 620de63056d245fabe6c9b7ee1d70e9f, edf3dd5d95824d7fb6bd75493a37d1be, 41bca21df99448c8a3cd413dce81d012, +19 trace refs
- **55.60s | G2** Lifecycle success; obs=gga-1:blarglike:1112; state="success"; refs: 6d460756639743ecbcda1271e024d4a0
- **55.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1112; refs: 9d335ee12a2e4d5385b40d2631a966b9
- **55.80s | G2** Lifecycle success; obs=gga-1:blarglike:1116; state="success"; refs: d6048988dd9148018d5c12c20c8c1794
- **55.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1116; refs: 51a3dcbc7a4343e1b1cf5fbff97e7d83
- **56.00s | G2** Lifecycle success; obs=gga-1:blarglike:1120; state="success"; refs: e9dd97587ca741de80aad411ec61b2a3
- **56.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1120; refs: 73f9a684d9f34eeb96645ba611b0daaa
- **56.20s | G2** Lifecycle success; obs=gga-1:blarglike:1124; state="success"; refs: 9381b471d39444b0bc836392a3d82e8e
- **56.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1124; refs: 1370e0b311d242188a7cb5b71bca222f
- **56.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1128; expected_effect="produce the documented effect of ArrowRight"; repeated 5 times through 59.6s; refs: 6a79267d67a3474eae64197ce7b5fb0b, 5397057229e94f6cb34b853767bb3680, db360977477f4499b2fafe998938d996, +2 trace refs
- **56.40s | G2** Lifecycle success; obs=gga-1:blarglike:1128; state="success"; refs: f74135a5c4024d1e9fc8a677924e78f7
- **56.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1128; refs: 139237be84794fb39c3b90a09e66073c
- **56.60s | G2** Lifecycle success; obs=gga-1:blarglike:1132; state="success"; refs: e2891b8768eb49fca7a3a3e481aa74f4
- **56.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1132; refs: aac3b2e3f093460792ff9ab0142603ed
- **56.80s | G2** Lifecycle success; obs=gga-1:blarglike:1136; state="success"; refs: 36cef77239484cc3aeb7848602a63a7a
- **56.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1136; refs: 638ef143c0244d398c42bc75a92b959f
- **57.00s | G2** Lifecycle success; obs=gga-1:blarglike:1140; state="success"; refs: 55f92f0df9a04af0bd8d83ab4da336f6
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: edc3eb0f30fa4a9eb33f1cb5c171a09e
- **57.16s | G2** Entity state changed: player appeared; state="appeared"; refs: 572bc063e3224980b7bc81676fa48ac3
- **57.20s | G2** Lifecycle success; obs=gga-1:blarglike:1144; state="success"; refs: c6c2e08f0aea4a5a982032da0d9e4504
- **57.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1144; refs: 59afb49016df4244b335fdb4b8a7b7d0
- **57.40s | G2** Lifecycle success; obs=gga-1:blarglike:1148; state="success"; refs: 5d97823d666d44159d7caeb09d9f19c3
- **57.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1148; refs: b1446346f51e4dfe863cbaa924650042
- **57.60s | G2** Lifecycle success; obs=gga-1:blarglike:1152; state="success"; refs: 35f11b732b0642edbf5444544342278b
- **57.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1152; refs: d52a8f6a5af243c3bb5ae46983db1782
- **57.80s | G2** Lifecycle success; obs=gga-1:blarglike:1156; state="success"; refs: 05799a8d1a0a40e0aff39df4b230a5aa
- **57.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1156; refs: e8b9c70992804e36abb26395116adca2
- **58.00s | G2** Lifecycle success; obs=gga-1:blarglike:1160; state="success"; refs: 6fcd6b663fdb45559ad249137cceb54b
- **58.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1160; refs: 0ea828553a674b35a781f2479ae0e64e
- **58.20s | G2** Lifecycle success; obs=gga-1:blarglike:1164; state="success"; refs: f8bdbd2e70bc41a68af076421818eea8
- **58.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1164; refs: e5a670d822214567ba32b3ab976c41dd
- **58.28s | G2** Entity state changed: player missing; state="missing"; refs: 39f2b9f6252146c79d62c2ea076cf6bb
- **58.40s | G2** Lifecycle success; obs=gga-1:blarglike:1168; state="success"; refs: 4d438fb0957c495c93dc2f8a4dde0793
- **58.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1168; refs: 1081eb781f1a4e31b0fb1b25d251579c
- **58.60s | G2** Lifecycle success; obs=gga-1:blarglike:1172; state="success"; refs: a62cca6dbb244865a0a71400ff3b2f3f
- **58.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1172; refs: d98b01b1bcce450db654cbea225fbb43
- **58.80s | G2** Lifecycle success; obs=gga-1:blarglike:1176; state="success"; refs: cc4afc8b18ac482298c5ee334161eda3
- **58.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1176; refs: 8e3fa9127b584eafbe5a904521fdf403
- **59.00s | G2** Lifecycle success; obs=gga-1:blarglike:1180; state="success"; refs: 6c0e6b3983c34881a22945750462d118
- **59.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1180; refs: 47ca0a6ca98b4460b130c7fc2696047c
- **59.20s | G2** Lifecycle success; obs=gga-1:blarglike:1184; state="success"; refs: 8ad7b045b718450899855d55697d2a77
- **59.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1184; refs: 5e7d7e8a22264211aef4ad9b4d03f562
- **59.40s | G2** Lifecycle success; obs=gga-1:blarglike:1188; state="success"; refs: 7ddc18b107504ecb94fdc5dfdb90e02c
- **59.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1188; refs: 74dc98b08f0d4bcdaa9e802ed83f4d69
- **59.60s | G2** Lifecycle success; obs=gga-1:blarglike:1192; state="success"; refs: a646655bc14d41d592d53b7f88abdeed
- **59.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1192; refs: 4d55d255397140a3ad9ef45455fb6035
- **59.66s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 0a4ad7b435104932afda1b415b96d5ef
- **59.80s | G2** Lifecycle success; obs=gga-1:blarglike:1196; state="success"; refs: 2f2adeda1b8b48cfb346d4dbe3e04c64
- **59.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1196; refs: 254bb0266d554b1c920635f04a759662
- **60.52s | G2** Entity state changed: player missing; state="missing"; refs: ab805db8ea0240e08b0a547cc70931d7
- **61.11s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 21af20dff09c4f8eb18c79076811b504
- **61.95s | G2** Entity state changed: player moved; state="moved"; refs: 18cc3a7d838c45428a3dc7bbca478599
- **62.49s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: cc5aa2494a8f46b78957a5039c66f79e
- **62.49s | G2** Entity state changed: threat moved; state="moved"; refs: f36ee42e0edc4e0091156638c6c533d4
- **62.49s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 05d0b6ce95f84ba8840020a3dc32a6a8
- **62.49s | G2** Entity state changed: threat missing; state="missing"; refs: 4381a8e52a35446e9f7222ce2e819e9d
- **62.49s | G2** Entity state changed: threat missing; state="missing"; refs: 825ec28ce22c487d82a56942e833c355
- **62.76s | G2** Entity state changed: player moved; state="moved"; refs: 8f975bcfeae849e5a27b1ba9340d879a
- **63.05s | G2** Entity state changed: threat moved; state="moved"; refs: 58e1d6a15b494529a6a8aaf40d9b349a
- **63.05s | G2** Entity state changed: threat moved; state="moved"; refs: 263262eb45804cd1ba3b1dbd45e3bddf
- **63.33s | G2** Entity state changed: player appeared; state="appeared"; refs: 58f7ff7ed15a462b90287c7c6cb82dad
- **63.33s | G2** Entity state changed: player missing; state="missing"; refs: 0b863ed085214581aa4bd80e70a0b2bf
- **63.64s | G2** Entity state changed: threat moved; state="moved"; refs: 720e978dd4c540bfbb39db1cab9073d8
- **63.64s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: fb0ee9326a564637a45274b6286e1f01
- **63.64s | G2** Entity state changed: threat missing; state="missing"; refs: 0a6c97c0b46045cd9480b55d79c08025
- **63.64s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 5aeb1cec3b964229aadc25d08bcff740
- **63.64s | G2** Entity state changed: player missing; state="missing"; refs: f3705962b51548a39d55cf76bd0c4a9f
- **64.23s | G2** Entity state changed: player moved; state="moved"; refs: a7334fba00974d0298abd4520e73a610
- **64.23s | G2** Entity state changed: threat moved; state="moved"; refs: 0bc13b7a01704c65b3dc9c8e31ac3fb1
- **64.23s | G2** Entity state changed: threat moved; state="moved"; refs: 36b83f0916d6416788d2fd0c8984f415
- **64.23s | G2** Entity state changed: threat moved; state="moved"; refs: ac9d74641a9641e486be7453bae10029
- **64.78s | G2** Entity state changed: player missing; state="missing"; refs: 98ebb84f0bc445d7a4aba614d8e85924
- **64.78s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9db9c47a68eb48769d9e175b2b109e3f
- **64.78s | G2** Entity state changed: resource appeared; state="appeared"; refs: 805a47637f3d4a8f9c82bdec793cf49a
- **64.78s | G2** Entity state changed: resource missing; state="missing"; refs: f4248d12a1a34f8a88076d17ab3d2d23
- **64.78s | G2** Entity state changed: resource missing; state="missing"; refs: 6f3c57958a6c486d86364a925611a49d
- **65.06s | G2** Entity state changed: threat appeared; state="appeared"; refs: b951b58140734f7386a1022278085bd8
- **65.06s | G2** Entity state changed: threat appeared; state="appeared"; refs: 7e01b6774e63440ca468a80b324a8426
- **65.06s | G2** Entity state changed: threat appeared; state="appeared"; refs: d1c86a745c3940f0988437dc3544a2ef
- **65.06s | G2** Entity state changed: threat missing; state="missing"; refs: 0972d6d91d7641feac3a5bd6c50950bd
- **65.06s | G2** Entity state changed: threat missing; state="missing"; refs: 2298e988864449f1823723b1b4febea0
- **65.06s | G2** Entity state changed: threat missing; state="missing"; refs: 4789fec3c83844f2aca5c67be653c2be
- **65.63s | G2** Entity state changed: player appeared; state="appeared"; refs: 9592a818587444a5a0f086be0e26c786
- **65.63s | G2** Entity state changed: threat moved; state="moved"; refs: f202412f98e242b699bea73ae5f9a663
- **65.63s | G2** Entity state changed: threat moved; state="moved"; refs: 7e5397b7ba1a4d6bb09d81f4b66a9b3b
- **66.18s | G2** Entity state changed: player moved; state="moved"; refs: 2244c793071f42f59a6789a91091591f
- **66.74s | G2** Entity state changed: threat moved; state="moved"; refs: 95b7fed9c1c640afa2a880d6ba7af5cd
- **66.74s | G2** Entity state changed: threat moved; state="moved"; refs: 1b989a859c324986939c5cf12ef71c2b
- **66.74s | G2** Entity state changed: threat moved; state="moved"; refs: 5b1e9f95b33c40689d9349153e6615a6
- **67.60s | G2** Entity state changed: player missing; state="missing"; refs: b36ce62ebaac43a083f88b661ebcabc0
- **67.89s | G2** Entity state changed: threat moved; state="moved"; refs: ced86ba2f0414c04825af60a304357d7
- **67.89s | G2** Entity state changed: threat moved; state="moved"; refs: 0b3255bef98e4e488a59c4c20a82b507
- **68.71s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 757077dd598d4f2ca9f9adbae5c34b42
- **69.25s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 7f511ee3fe1f42aab683eb022a19d8e6
- **69.25s | G2** Entity state changed: player missing; state="missing"; refs: 7b02e349451047cf8281ab6794562ff5
- **69.25s | G2** Entity state changed: threat moved; state="moved"; refs: 82657cc01af64e3294852152cda590e6
- **69.25s | G2** Entity state changed: threat appeared; state="appeared"; refs: e4cfe08061914ecfa5d37b42522c7cd5
- **69.25s | G2** Entity state changed: threat moved; state="moved"; refs: 4fd1299081dd431091fc4a86804cb4fe
- **69.25s | G2** Entity state changed: threat missing; state="missing"; refs: 6cda4bbd9c8a401ea06a0ce5e0783e59
- **69.81s | G2** Entity state changed: player reacquired; state="reacquired"; refs: ac3fc28f6ba74fe0850ce05b0f643c2b
- **69.81s | G2** Entity state changed: player missing; state="missing"; refs: 2a48166ae65a47ccaeebdb2efd43339c
- **81.48s | G4** Inputs released during interruption; refs: e7fd167509484aed956c37a6da40152e

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 12 | 1 | 6 | 0 | 5 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | effective | 0.67 | associated | `2d9eb2e21d2f478daa2cec7968aec45a` / `gga-1:blarglike:744` | The yellow player is on the right side of the corridor and moves left between the frames toward a visible orange battery. No pickup or objective change is established by these images. | de97b52a5c0e40b992ba4a8959b6fcb5, 7678de0e8f804f9cb38bbb9cea175e31, 2d9eb2e21d2f478daa2cec7968aec45a, 7edad96ec83c44ac8be6faeafe0459ed, 03415a252a904623ab8a09378c9c9ed5, gga-1:blarglike:744, gga-1:blarglike:748, episodes/gga-1:blarglike/screenshots/frame-000000744.jpg, episodes/gga-1:blarglike/screenshots/frame-000000748.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000744.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000748.jpg |
| blarglike | cpu | unclear | inconclusive | 0.55 | associated | `8c4648e6c33b40888b920f8efb57b453` / `gga-1:blarglike:748` | The player moves left through a visible corridor, but the frames do not identify the intended path destination or establish objective progress. | 3dc66ec554d44d69927ddc06625f61b0, fd41c21edbc04454ad6d03a3fc84d464, 8c4648e6c33b40888b920f8efb57b453, 36a2f7894d8a4c7495ee62c9c7855858, c612d1ba3b2b403ca81b2054e5d62875, gga-1:blarglike:748, gga-1:blarglike:752, episodes/gga-1:blarglike/screenshots/frame-000000748.jpg, episodes/gga-1:blarglike/screenshots/frame-000000752.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000748.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000752.jpg |
| blarglike | cpu | appropriate | inconclusive | 0.58 | associated | `9e9290d93e6645c59caa08f6820b784d` / `gga-1:blarglike:752` | The player moves left through open corridor space toward the visible battery area. The battery count falls from 2 to 1, and no pickup is visible in the pair. | ac56b05bdb8b47dbb0bee00a5dbacf73, 915eaff3f0f44a05b3ae562e62028ff7, 9e9290d93e6645c59caa08f6820b784d, 613e0beb0d8f4ec6ad81fa86d931bee3, 0a4a7561b1ed4e4ea376a1c01ee283a6, gga-1:blarglike:752, gga-1:blarglike:756, episodes/gga-1:blarglike/screenshots/frame-000000752.jpg, episodes/gga-1:blarglike/screenshots/frame-000000756.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000752.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000756.jpg |
| blarglike | cpu | unclear | inconclusive | 0.95 | unresolved | `7fbe6745698b45a39ca9be0c77b46474` / `gga-1:blarglike:960` | Only the source observation is available for this selected behavior; execution linkage and a post-action frame are explicitly missing. | 6b38c8f6f0d4440e9e6809b0583823b6, 74916bd0d9d0419c84703c31c1a3b00a, 558da0628d384e26809039a482129cbc, f18f271a927042a0b5cb96f239f43785, fe6aadbf78ef430c96bf059be3ac71c7, 7fbe6745698b45a39ca9be0c77b46474, gga-1:blarglike:960, episodes/gga-1:blarglike/screenshots/frame-000000960.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.89 | associated | `c0361d279c344bf99459c030033a5ffd` / `gga-1:blarglike:1000` | The available follow_path recommendation points right while the selected ArrowDown action appears to leave the player in place amid nearby threats. The images show no useful movement or progress during this pair. | 90036ae3241d432493189dc9762738c5, 2db187e89dc44c06a2287f12b91ab682, c0361d279c344bf99459c030033a5ffd, 53ed31e47754448e9f07f6f2ca837b41, b07916797f224423811647fd673f3030, gga-1:blarglike:1000, gga-1:blarglike:1004, episodes/gga-1:blarglike/screenshots/frame-000001000.jpg, episodes/gga-1:blarglike/screenshots/frame-000001004.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000001000.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000001004.jpg |
| blarglike | cpu | unclear | ineffective | 0.82 | associated | `252948c370614923b0342f18384bc04a` / `gga-1:blarglike:168` | The player remains near the same location across the pair, but the screenshots do not make the game’s wall collision or movement rules sufficiently clear to judge the direction itself. | 5e269b9debfa4b0a86b3d25c7947a4d6, 252948c370614923b0342f18384bc04a, 72992d57f5934471a5fa91811bc94142, gga-1:blarglike:168, gga-1:blarglike:172, episodes/gga-1:blarglike/screenshots/frame-000000168.jpg, episodes/gga-1:blarglike/screenshots/frame-000000172.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000168.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000172.jpg |
| blarglike | cpu | unclear | inconclusive | 0.98 | unresolved | `69ea926f36d7413b9ba55568e700ae09` / `gga-1:blarglike:276` | The supplied frames show mission success and depleted battery; the behavior window reports no confirmed execution linked to the decision. | 1e5d84d5e7ef4e7bbe16bbc79ec4f26f, 69ea926f36d7413b9ba55568e700ae09, 6b32065f655c4000afc9699f8fd3468e, 9c42b80bc35846ef85a9e684c155f729, gga-1:blarglike:276, gga-1:blarglike:280, episodes/gga-1:blarglike/screenshots/frame-000000276.jpg, episodes/gga-1:blarglike/screenshots/frame-000000280.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000276.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000280.jpg |
| blarglike | cpu | unclear | ineffective | 0.91 | associated | `987b84eade2f4bffabdab5cef62b84a1` / `gga-1:blarglike:336` | The pair shows movement downward in an open corridor, but does not establish whether this advances a visible objective or increases danger. | 2782beaf10fc4d7ab22f2c2a429798e6, 987b84eade2f4bffabdab5cef62b84a1, b2aebbcba95141afb03222f633b1fd0c, gga-1:blarglike:336, gga-1:blarglike:340, episodes/gga-1:blarglike/screenshots/frame-000000336.jpg, episodes/gga-1:blarglike/screenshots/frame-000000340.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000336.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000340.jpg |
| blarglike | cpu | unclear | inconclusive | 0.88 | unresolved | `012e06988468438faa632bc1d7456466` / `gga-1:blarglike:444` | The supplied pair does not establish a confirmed physical execution tied to this decision. | cb32f74b17e9408cb1c2a8a017b584db, 012e06988468438faa632bc1d7456466, 3b7ccb1117134fc19168bd97db9461af, 49264c5e49524eaf84ade1f6beaa751b, gga-1:blarglike:444, gga-1:blarglike:448, episodes/gga-1:blarglike/screenshots/frame-000000444.jpg, episodes/gga-1:blarglike/screenshots/frame-000000448.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000444.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000448.jpg |
| blarglike | cpu | unclear | ineffective | 0.86 | associated | `96aec0ed0cc84f0ea9afec037c1ba217` / `gga-1:blarglike:48` | The player is not clearly identifiable in both frames, so direction appropriateness and displacement cannot be judged reliably. | 6484d82c432748bd9112c91aa626ec76, 96aec0ed0cc84f0ea9afec037c1ba217, 9d53418524534ee28d59c7deb9c2d1fa, gga-1:blarglike:48, gga-1:blarglike:52, episodes/gga-1:blarglike/screenshots/frame-000000048.jpg, episodes/gga-1:blarglike/screenshots/frame-000000052.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000048.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000052.jpg |
| blarglike | cpu | unclear | ineffective | 0.8 | associated | `9f91f42231b94253ac5220a9aeb9d782` / `gga-1:blarglike:56` | The playfield is only partly visible and the player’s location relative to obstacles is ambiguous in the supplied pair. | 97577e2c0ee64acbae6bed8fa6495a54, 9f91f42231b94253ac5220a9aeb9d782, 96a2f8c1270d445a83893eb41164791b, gga-1:blarglike:56, gga-1:blarglike:60, episodes/gga-1:blarglike/screenshots/frame-000000056.jpg, episodes/gga-1:blarglike/screenshots/frame-000000060.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000056.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000060.jpg |
| blarglike | cpu | unclear | ineffective | 0.87 | associated | `686d7d16206545c4a703d83eda9a000f` / `gga-1:blarglike:652` | The player appears to move upward along open corridor space, but the pair does not expose the target or prove whether this is useful navigation. | 54c34cc039024412a8f777627111b055, 686d7d16206545c4a703d83eda9a000f, d3236ab97f0349d59c948272f064baa5, gga-1:blarglike:652, gga-1:blarglike:656, episodes/gga-1:blarglike/screenshots/frame-000000652.jpg, episodes/gga-1:blarglike/screenshots/frame-000000656.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000652.jpg, episodes/20261209_0743_r01_01_blarglike_blarglike/screenshots/frame-000000656.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 0, "failed": 0, "incomplete": 1, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 1, "timed_out": 1}

Classification freshness: `current`; classification duration: `118.952s`; investigation duration this resume: `476.979s`; cumulative investigation duration: `476.979s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1179.857s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V887-01 | complete | complete | 78.234 | 200.0 |  |
| V10-REUSABLE-BEHAVIOR-EFFECT | timed_out | timed_out | 200.114 | 200.0 | TimeoutError: investigation exceeded 200.0s wall-clock budget |
| V10-MACRO-COMPILATION | complete | complete | 104.073 | 200.0 |  |
| V10-DECISION-TIMEOUT | incomplete | incomplete | 94.558 | 200.0 |  |

Codex reported 4 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


