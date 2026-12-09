# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.42", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 95.55094304960221, "source_observations_complete": true, "updates": 295}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `88d3529c98874f8190daff53415f4397` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `94286e0396104d83b53a9d12e551d11f` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `78168bbba6ac4f15b57c6e7f88d17b4d` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a15a382d8c954f92aa2db769b4b1096d` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a424b0401da54ae3b8d6f551fa36ae1b` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0032889b7ce14113a35cf4dbf6363702` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `82362d2a905845ea9db480eb1813d8bb` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `763d7d726bce471f818d89fb36894d3e` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c9645ac2610e4d67928788bdf6da8c6d` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ea01bfbd3845418f9152e5fd9d30b8ea` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6336d815bea84191ac873378a2e204cd` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6ee22c47fdf4489bbe01fe73bf20f07f` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 24, "motion_identity_observations": 24, "physical_input_events": 270, "semantic_identity_observations": 0, "spatial_updates": 295}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1ede66155a94498bbc7e2d873c92ad9d` at `16.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d586cd777b6a453e8036a5e2275673b9` at `17.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `67ebea746eab48c6bbf555da451668ec` at `17.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fb2531a8e4ef451dbccfccb025ef9fbe` at `17.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b8dd123456ed4f8fbaba7ddf8e80fc94` at `17.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3e9488db8f604af38b47f1c0bcabb15d` at `17.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f5ee3a7b5dbc4c4c90f7686c6b73383d` at `18.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0d7dbdb09a0d46bda6861881f66d140b` at `18.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `979cb0fa69934abcbc930a4fcad6296c` at `18.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2433ec17fb324279b6f3439317231529` at `18.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9bd24a4e821e416a8dcc15d9636cd205` at `18.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fbcf6305f8bd49ac861e9f4e6719043c` at `19.0s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261209_0622_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.41"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5879, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 3, "samples": [6.491111497976817, 28.228552863933146, 33.67818626505323]}, "macro_acceptance_attempts": 0, "macro_compilation_attempts": 0, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 4, "rejection_reasons": {"expired": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3346, "prompt_tokens": 64837, "total_tokens": 68183}}, "bytes_written": 21329297, "dropped": 0, "dropped_essential": 0, "events": 5817, "finalized": true, "flush_complete": true, "flush_duration_s": 8.952803909778595e-05, "instrumentation_overhead_s": 1.194753568386659, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.2094354828586802, "total_instrumentation_overhead_s": 1.194753568386659, "trace_bytes": 21329297, "trace_writer": {"bytes_written": 21329297, "dropped": 0, "dropped_essential": 0, "events": 5817, "flush_complete": true, "flush_duration_s": 8.952803909778595e-05, "instrumentation_overhead_s": 1.194753568386659, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.2094354828586802, "total_instrumentation_overhead_s": 1.194753568386659, "trace_bytes": 21329297, "write_errors": 0, "writer_busy_s": 1.1425371695077047, "writer_terminated": true, "written": 5817}, "write_errors": 0, "writer_busy_s": 1.1425371695077047, "writer_terminated": true, "written": 5817}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.075787, "p95_s": 0.086, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.014823045922172684, "p95_s": 0.01711111597251147, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.111144, "p95_s": 0.124, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d2581781753249b0b7d84c35b2965ee3` at `80.47641384403687s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.3179599830182269 s; successful requests 294/294; stage samples 1174.
Value: `{"recommendation_age_s": {"count": 292, "mean": 0.28933325308982655, "p95": 0.3179599830182269}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 292, "mean": 0.28933325308982655, "p95": 0.3179599830182269}, "inference_s": {"count": 294, "mean": 0.08643855459886748, "p95": 0.13128925196360797}, "preprocessing_s": {"count": 294, "mean": 0.037422828249186656, "p95": 0.08290455304086208}, "queue_s": {"count": 294, "mean": 0.041742670398085144, "p95": 0.0874657389940694}}, "submitted": 294, "successful": 294}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 292, "selected": 0, "visual_view_counts": {}}`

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
Value: `{"blarglike": {"decision_count": 296, "lifecycle_samples": 296, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 270, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 296, "cpu_suppressed_by_lifecycle": 30, "dispatched_actions": 270, "effective_actions": 271, "physical_inputs": 270, "selected_action_decisions": 271, "selected_decisions": 296}}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 28.228553, "p95_s": 33.678186}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 6.928880166029558}}`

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
Value: `{"attributed": 0, "covered": 3, "cues": 17, "unattributed": 3, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 6.928880166029558}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261209_0622_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 6.683151168981567, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.01461456692777574, "provisional_before_first_decision": true, "request_id": "91d7089402a744e79dfec02a2a677fc4", "stage_timings_s": {"commit_s": 0.17585421400144696, "eligible_wait_s": 0.000835779937915504, "inference_s": 6.491111, "request_preparation_s": 0.00022683595307171345, "route_to_request_created_s": 0.0005614650435745716, "scheduling_s": 0.01297035999596119, "validation_s": 0.0004410380497574806}, "validated_objective_delay_s": 6.681353654013947}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 89, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261209_0622_r01_01_blarglike_blarglike", "guidance_event_id": "76235181245349f1a0b11dda9ffac96f", "guidance_request_id": "91d7089402a744e79dfec02a2a677fc4", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0622_r01_01_blarglike_blarglike", "guidance_event_id": "bccfe7e53ea246c882817f54539b3985", "guidance_request_id": "91d7089402a744e79dfec02a2a677fc4", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0622_r01_01_blarglike_blarglike", "guidance_event_id": "c0b640730d8b4fa0833130915fdb1f60", "guidance_request_id": "91d7089402a744e79dfec02a2a677fc4", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0622_r01_01_blarglike_blarglike", "guidance_event_id": "35500a5d80f64fe2a075b19651dded62", "guidance_request_id": "91d7089402a744e79dfec02a2a677fc4", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0622_r01_01_blarglike_blarglike", "guidance_event_id": "1638cd3e4ed14b208ff9b277c72209bc", "guidance_request_id": "91d7089402a744e79dfec02a2a677fc4", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `76235181245349f1a0b11dda9ffac96f` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bccfe7e53ea246c882817f54539b3985` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c0b640730d8b4fa0833130915fdb1f60` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `35500a5d80f64fe2a075b19651dded62` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1638cd3e4ed14b208ff9b277c72209bc` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e9010cbe0bf644feb32f04f9bb307c11` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `82e204e0e9634132aebfbff2f45335fa` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e623ad5a898d47869780bb3ea0218f65` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c2eff75fa7394b1583e1f87f1f592d42` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `80c336ad166d4c92901067c7b6878227` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e1feb2b9292449c1b91962e1270ec81a` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `05f9c4044a3042dfb6c4025877119626` at `7.8s`.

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
Value: `{"context_reuses": 0, "events": 439, "malformed": 0, "scene_transitions": 0, "trial_events": 439}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 296 | 220.685 | 0.009339224495626105 / 0.01174870494287461 | 296 / 0 | 266 / 30 | 0 | 0 | 266 / 0 | 270 | 0.23699160560154942 / 0.26085776498075575 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 296 (100.0%) |
| Tactical LLM | 294 | 219.194 | 0.12499709577231548 / 0.20486493699718267 | 294 / 0 | 0 / 292 | 10 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 292 (100.0%) |
| Strategic LLM | 4 | 2.982 | 22.799283333333335 / 33.678186 | 2 / 1 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 1 (25.0%) / 3 (75.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 270}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 296 | 0.009339224495626105 / 0.01174870494287461 | 296 / 0 | 266 / 30 | 266 / 0 | 270 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 296 (100.0%) |
| Tactical LLM | 294 | 0.12499709577231548 / 0.20486493699718267 | 294 / 0 | 0 / 292 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 292 (100.0%) |
| Strategic LLM | 4 | 22.799283333333335 / 33.678186 | 2 / 1 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (25.0%) | 3 (75.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/296 | 0.0% | no attributable action-effect or objective-progress evidence (296) |
| Tactical LLM | 0/292 | 0.0% | no attributable action-effect or objective-progress evidence (282); recommendation rejected without an execution outcome (10) |
| Strategic LLM | 1/4 | 25.0% | no accepted, applicable guidance influence record (2); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 147 | 145 / 1 | 131 | 131 | 1.0 | 0 |
| 30.0–60.0 | 149 | 149 / 1 | 139 | 139 | 0.0 | 0 |
| 60.0–80.47659518499859 | 0 | 0 / 1 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `ff65a3343e324735b2fff08ff90b0943` |
| 1.2 | 0 | 0 | 0.0 | 0 | `7c147a0f09a94d6ebcfdd5ee27431fe6` |
| 2.2 | 1 | 1 | 0.0 | 1 | `3b101133d7454ef89189737d1fbe6de4` |
| 3.4 | 1 | 1 | 0.0 | 0 | `6d2aa77762424c469ea39412e97ebbda` |
| 4.4 | 1 | 1 | 0.0 | 0 | `0c7c91e8fdc14f14a44ca25d187f3af1` |
| 5.4 | 1 | 1 | 0.0 | 0 | `5263b0addd1546358f29edf1955c8538` |
| 6.4 | 1 | 1 | 0.0 | 0 | `2f42a8a6e5c44ae78a7d18964daf0b3e` |
| 7.4 | 1 | 1 | 0.0 | 0 | `e0a505e4ef4747b2815909bbff63b2ec` |
| 8.4 | 1 | 1 | 0.0 | 0 | `af1401950c43465b851c64d341e4b120` |
| 9.4 | 1 | 1 | 0.0 | 0 | `be7673ecdbb4431a992c6d2b3ace7b75` |
| 10.4 | 1 | 1 | 0.0 | 0 | `ceec0e1d525741b1b10b6992e228414c` |
| 11.4 | 1 | 1 | 0.0 | 0 | `39c3fcb0bb7a4a3a9d6e46d226333ae2` |
| 12.4 | 1 | 1 | 0.0 | 0 | `549171f46f4a40e8ad74ad63085f3bc2` |
| 13.4 | 1 | 1 | 0.0 | 0 | `b6080b09659d4991ac0af72201993886` |
| 14.4 | 0 | 1 | 0.0 | -1 | `9403c06ecaf244199a272ddb99e5f7db` |
| 15.4 | 0 | 1 | 0.0 | 0 | `1c4a7e7276cd4888b41bb2f1df064723` |
| 16.4 | 1 | 1 | 0.0 | 1 | `7a41f0c30a474bb29648d6e459f1d797` |
| 17.4 | 1 | 1 | 0.0 | 0 | `e393dbf6362840439d2a16a3b9c2d433` |
| 18.4 | 1 | 1 | 0.0 | 0 | `3b278e19de5b4f9f96d033cc9381edea` |
| 19.4 | 1 | 1 | 0.0 | 0 | `29e220577227422a9acf27d315e05aeb` |
| 20.4 | 1 | 1 | 0.0 | 0 | `d2f2e2c7e3a444c3b3158563e3bac6d6` |
| 21.4 | 1 | 1 | 0.0 | 0 | `c7b12b3a775540199d7ae34aa2df5221` |
| 22.4 | 1 | 1 | 0.0 | 0 | `e3a97bc1061b41aeafa896f394dd5a95` |
| 23.4 | 1 | 1 | 0.0 | 0 | `60d1afb263d842288043c89ccfadcf81` |
| 24.4 | 1 | 1 | 0.0 | 0 | `f6a1b4f1c9de4a19b53217596cb21a73` |
| 25.4 | 1 | 1 | 0.0 | 0 | `38a28e80c803455296b2a03a9fca2b16` |
| 26.4 | 0 | 1 | 0.0 | -1 | `664e8e189d4f4e459e4ae1c971dd1efd` |
| 27.4 | 0 | 1 | 0.0 | 0 | `a13cd0e77a3c46b2a409a9c1ee66db01` |
| 28.4 | 1 | 1 | 0.0 | 1 | `f990765d957f47aaace8422154c5d164` |
| 29.4 | 1 | 1 | 0.0 | 0 | `d4e2e85c451c46dcb693ce9d6395979e` |
| 30.4 | 1 | 1 | 0.0 | 0 | `e614179ce99e41099c1ce5d79459591e` |
| 31.4 | 1 | 1 | 0.0 | 0 | `e0d301e6b8f5464f944ef96fd67e5ad4` |
| 32.4 | 1 | 1 | 0.0 | 0 | `988f19897ae04b34b481e23329e9cdc3` |
| 33.4 | 1 | 1 | 0.0 | 0 | `b639c353fe6642beb55ce11017069066` |
| 34.4 | 1 | 1 | 0.0 | 0 | `ff63e0c0e43e4774b68e253c69535be5` |
| 35.4 | 1 | 1 | 0.0 | 0 | `c2edfff3c81e44ab812529ec80cd2495` |
| 36.4 | 1 | 1 | 0.0 | 0 | `d591e66f2ecf4c5994b943d11a6fd07f` |
| 37.4 | 1 | 1 | 0.0 | 0 | `03bc2299fd074d5a89db577c2b042207` |
| 38.4 | 1 | 1 | 0.0 | 0 | `e3268c1840124204ac02879910cc6e98` |
| 39.4 | 0 | 1 | 0.0 | -1 | `fa86ef6b98f94ff98d55f446dcda5e11` |
| 40.4 | 1 | 1 | 0.0 | 1 | `4d9b58003f484abe8a15c841408eb63e` |
| 41.4 | 1 | 1 | 0.0 | 0 | `b9594d82e9c84318b14cb9926ec8105c` |
| 42.4 | 1 | 1 | 0.0 | 0 | `b4ce74f9540841159e758d7654245319` |
| 43.4 | 1 | 1 | 0.0 | 0 | `0c230927663f44ebb5faf2a4a45a27a8` |
| 44.4 | 1 | 1 | 0.0 | 0 | `e588df05cdaa4e46b95dd0bbc56aecdb` |
| 45.4 | 1 | 1 | 0.0 | 0 | `98842f95b1a84752a4abaeb09e9fe298` |
| 46.4 | 1 | 1 | 0.0 | 0 | `8b89dc32b2e34132ad5f3a0f380ff14b` |
| 47.4 | 1 | 1 | 0.0 | 0 | `cc08c200e50b47ffb505de9f1d1860d6` |
| 48.4 | 1 | 1 | 0.0 | 0 | `d8e669cf60174d4b866ae5cba527e2e1` |
| 49.4 | 1 | 1 | 0.0 | 0 | `7fdec9b3328540369a9cd7e58597478e` |
| 50.4 | 1 | 1 | 0.0 | 0 | `eedd1be17db04ee299392e2d2380de03` |
| 51.4 | 0 | 1 | 0.0 | -1 | `8ee8c3ba7b30400dbe548ca0a1cd2f92` |
| 52.4 | 1 | 1 | 0.0 | 1 | `899d3c1eac5540329539262428e256aa` |
| 53.4 | 1 | 1 | 0.0 | 0 | `731c1cff61ae442183af49e03b490fdf` |
| 54.4 | 1 | 1 | 0.0 | 0 | `e405009fbe194800b5cb4b36ee90f152` |
| 55.6 | 1 | 1 | 0.0 | 0 | `77ae490aa3a9444089e95e170c6dff0d` |
| 56.6 | 1 | 1 | 0.0 | 0 | `3441fb60b35746fb8bc4949db1e6bead` |
| 57.6 | 1 | 1 | 0.0 | 0 | `ab59e5c34b604674ab8ba12200f22912` |
| 58.6 | 1 | 1 | 0.0 | 0 | `ab2e00bd78e94709966975acf19201ab` |
| 59.6 | 1 | 1 | 0.0 | 0 | `2a43dc4bbd144c428540abd4a644c6da` |
| 60.0 | 1 | 1 | 0.0 | 0 | `f21cb9e94dba4999a33ec623c1b232e5` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 2bfa390cd0644fe4ae4b202704c04f15, 246026a8468e46a98eb830e3f2675954, fe105f234ea942d38e53a27d1796940c, c3a6d3a576994f6b9f7bd6e002eaa45d, dbda314259264f5cb837bf39968d1a26 / action:88dec47c43791522, action:2ddac5e22c8f2383 | 870e62c58bd24646ad1a4bda3a5147a0, 0d77a3add8534d72b5e9da61cd988f8b, 84e358b0ed8a40acbe8d28e2ee0bdb8e, 02f69c2f5e7044159e253127eb1e093b, 6c4b763abae1466f8c84f575c17ff1d8, 97725c15b6b14493b40df4042b46df9a, dfe9097db4b149d9a996d13b080f9c5d, b8ff3418419a42f28e32e09aea2ccb60, dccf7b51bdf848eb997d2f105f1eff93 |
| repeated_stagnation | ineffective | 0.9 | 2bfa390cd0644fe4ae4b202704c04f15, 246026a8468e46a98eb830e3f2675954, fe105f234ea942d38e53a27d1796940c, c3a6d3a576994f6b9f7bd6e002eaa45d, dbda314259264f5cb837bf39968d1a26 / action:88dec47c43791522, action:2ddac5e22c8f2383 | 119c64724def4cdea08ebc5c73ebdc17, 0d77a3add8534d72b5e9da61cd988f8b, 84e358b0ed8a40acbe8d28e2ee0bdb8e, 02f69c2f5e7044159e253127eb1e093b, 6c4b763abae1466f8c84f575c17ff1d8, 97725c15b6b14493b40df4042b46df9a, dfe9097db4b149d9a996d13b080f9c5d, b8ff3418419a42f28e32e09aea2ccb60, dccf7b51bdf848eb997d2f105f1eff93 |
| repeated_stagnation | ineffective | 0.9 | 0714caef28634b8caea1af48ea8e657b, 6c1fc3bc8e31414f830f44d3802e65c5, 269b5479163c43ef85735d7144161a4d, b9e57411a1b548cfab26bbf482e0ae78, 4dfb370d968c4d62a1b924a2a16dca21 / action:0d44223ff9a2d01f | 337bbe5b2e824298a5b442725c863631, 0275027dc18542789d8aef0b571cd56b, 706a1c472c4f4580a01a132af078b731, e49699014681460b8835adf7f54366b6, aa0a39588d4d4ac39ba9ba36f707bcbc, 91ccdaf005994c1584702244362dbe1b, fee8e341fa9c4a0a95fbe7ff51c7dbcd, e7dbc2ff01364ebdadee9e6cd912fa11, cee8f526fe9a4d1d832074f2ed5752bb |
| repeated_stagnation | ineffective | 0.9 | 0714caef28634b8caea1af48ea8e657b, 6c1fc3bc8e31414f830f44d3802e65c5, 269b5479163c43ef85735d7144161a4d, b9e57411a1b548cfab26bbf482e0ae78, 4dfb370d968c4d62a1b924a2a16dca21 / action:0d44223ff9a2d01f | 68b6edc0d195433e86d15459e14f9dd2, 0275027dc18542789d8aef0b571cd56b, 706a1c472c4f4580a01a132af078b731, e49699014681460b8835adf7f54366b6, aa0a39588d4d4ac39ba9ba36f707bcbc, 91ccdaf005994c1584702244362dbe1b, fee8e341fa9c4a0a95fbe7ff51c7dbcd, e7dbc2ff01364ebdadee9e6cd912fa11, cee8f526fe9a4d1d832074f2ed5752bb |
| repeated_stagnation | ineffective | 0.9 | b21ca93fe70f4e888cb7f02b1ccf3390, 41d56145255f4edc860faef49ee5b012, d5dbc33aa1eb4e9a998f1a60eaa88b2e, 90ce3d0da8d94b10bb93ed8593d1839c, 14b712c27e504f6894e1954d3f29da39 / action:2ddac5e22c8f2383, action:79f5e0b637a7b713 | 018c8d71ec44431d99763d733a238e7a, dcfa0258044d468193b4147b27f1e311, 4979907614d54fd6af1525317d63067e, b728b99af2324e1882be980d36c6bf52, 7191e63b34064a3e9580a6eee20011db, 13c8030c78aa434d9c21d50ccad43813, 5726a52e5f074fc280c58fddd0e9ea2c, 41ef8139b4434be483e686c517241c95, 37e38de1374745ee88514b8b52c4ac4f |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5a69fa0cba094b33970456963993cb10` / `gga-1:blarglike:412` | d791cd2f5969405bb8e39c84f21564f4, 5175fa1b651d4fc5801b4c744ccc7e2a |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `10396b3d0fae4957b189c3bd84b436c3` / `gga-1:blarglike:924` | e62bab0eb3a44d37a52ccbbd22c2fb2e, 30965cc5aa0c497e834ca84701cd97f3 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `ec89093f21814ba7bf92c1930172297a` / `gga-1:blarglike:932` | e86adb78ad024ea2bc46627c453965e6, 9dbafa2b5c9544d782a6b1019b5327b6 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `3ac5fe277fb34ee9929c2c7cc6211e28` / `gga-1:blarglike:948` | 1ae010923fc247e3907f5d2deba0daf2, f90f8fc913cb4749a9451c0f5cedb2f5 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2f2c34a041dc41b39e08442527eda65f` / `gga-1:blarglike:956` | a7ed64e318b44f8fbf44cee44f490fb8, 3217828ee4cc4c08b5653fd3aebd2e88 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `db8352c89a1144cc99e7a8e80f106d3f` / `gga-1:blarglike:964` | a66fe97e5fb6413f8ba4de3659724f42, 4567ee5f7f694f5c9f6e6dcf38717915 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `1fb68314516d423d9088d57d45f7620f` / `gga-1:blarglike:996` | 433b0ccf230a479f969de97e2552b98e, 2015d347e1ed443c8761817224c33e64 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `0e2f656f133643b8b43c58e66c7d3167` / `gga-1:blarglike:1044` | 193b2d221e914947be899acbd80b4af6, 6c4fac625b344e1c8c13d877bb37f9ee |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `23f68614fe4e420f9f7a9dadb93307b7` / `gga-1:blarglike:1048` | 9e291d2b37a642dab395b88a5afa7a99, 9637e1316c924acd9fc430a655e39230 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `a65606dfba214ab28890ce5b370f20ef` / `gga-1:blarglike:1060` | 74d717c2cdc2472580a7393fd4eb17be, 956c14ea11d54065a5b7c90c57a0f801 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 4 | trace_explicit_signal | 67b41d0c3bb142849b070ce00f5b9b49, 01cbfe1206a148f198c5d9aa3a9dbc49, c373a162934c4156b543f082035eb835, 8a143037e542441f9bd15d4ccaf946b9 |
| objective_misalignment | 4 | trace_explicit_signal | 67b41d0c3bb142849b070ce00f5b9b49, 01cbfe1206a148f198c5d9aa3a9dbc49, c373a162934c4156b543f082035eb835, 8a143037e542441f9bd15d4ccaf946b9 |
| stale_guidance | 1 | trace_explicit_signal | d2581781753249b0b7d84c35b2965ee3 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=296
- **Tactical LLM:** insufficient_outcome_evidence=292
- **Strategic LLM:** insufficient_outcome_evidence=3, invalid_or_erroneous_recommendation=1

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 1 | 9 | 5 | 5 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=1 | 0 / 0 | 0 | 0 / 0 | 0 | 10 | 0 / 0 | 0 | measurement_applicability_or_extraction | lifecycle_state_not_applicable:uncertain=10, alternative_visual_anchor_missing=96, lifecycle_state_not_applicable:active=24 | 222e3ecbd375463ab3a69157ac8fc7e8, b54b688d18f445389e9644dffd331284, 91098c6267bf4877b59c2221826275f8, dc90cfda067447e88551376a8bcccd96, 533616600346427997859487e15c1e12, faa8d46303df4ea7ae10bd5a20498dc0, c8258fa00caf4fa9bea8fe2116324ed8, 926af3824a5d4819baffea847f5744a4 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 186 | 6 | 80 | available (115) | no_positive_active_gameplay_evidence=110, two_frame_activity_or_title_transition_confirmation_not_reached=110, no_confirmed_post_dispatch_gameplay_input_interval=102, feature_frame_not_fresh_valid_or_same_episode_scene=84, current_terminal_loading_or_overlay_evidence_blocks_active=18 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 34 | 13 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=12; assessment_returned_unclear=1; not_sampled_within_assessment_budget=21.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261209_0622_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 0e24020af1264b6da66f4e7a1084cad7
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 8639b5a3073d4b1694a76c031c6406a2, 58384e4db2f04ae6aed870e728c7cf97, cfe57dff55184887af0cd8768df7a2cf, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 72c93cde7de84b35a8fe6918f640544d
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 55.0s; refs: 222e3ecbd375463ab3a69157ac8fc7e8, 91098c6267bf4877b59c2221826275f8, 533616600346427997859487e15c1e12, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: f4bd18e384614ac18066fa97f2c86835
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 88d3529c98874f8190daff53415f4397
- **0.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 6717c020f40f4d3abfabf211a3cefe21
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6e25ebdef9be449597a9d07bcded5496
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 5d811e2133c14809a5577415ba8139d6, ca427fbf0b594308891aa062b1ecaa7c, 547d405d1fb1400ebc96bae09fbae2aa, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 053021c47f6e4a06908eb3cb361be0cd, 2a86821bc56741acb9b579a1939ab70c, 41abc11942384f36b674be4e63648122, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 94286e0396104d83b53a9d12e551d11f
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 78168bbba6ac4f15b57c6e7f88d17b4d
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 8f764960b5154c4fbbdc52b890cad237
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 8f89ac2313fe495d890c8987ad125b0a
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a15a382d8c954f92aa2db769b4b1096d
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 21ef5fef12174d6ab73aec06deee8029
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: e8bcd43b6b014fc093add7847199b68c
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a424b0401da54ae3b8d6f551fa36ae1b
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 4a6886a8a3e149e9ba1bde691a7c5235
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 7c4b6e4fcee24477b2f81e475e0157c6
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0032889b7ce14113a35cf4dbf6363702
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 6d469fd05b3147cd93ef8cc1d4bd75a5
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 5fc86ebc2cbb47fda44af8eb956b15bc, f254ece9a1fd4387b12d8ab1224f0acd
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 42e098ae579c4e0ba86e2c001167ee59
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 82362d2a905845ea9db480eb1813d8bb
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 519656117fc64883b5090b0283296311
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: ce58c2ee194f4e05ab0a5bc4cbd3f6f3
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 597486590f5c457fbb6aa4b34c113307
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 763d7d726bce471f818d89fb36894d3e
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: b519ef89a85147ed9130a48ddbd32e51, 4b392d0a31784bfbb9d216bb36bcf88a
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 467819084dab4e9ea90ec9c7eebf05bf
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 2 times through 2.2s; refs: 161545ae3eed4e098d54280bc0f156d8, f3437b9573914ee9bb59516b71ae378f
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 94867f4847f940bab9bc8a8e122c3915, fea08d51e3fd493e926dd7710085659f
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: d91d10565bd346879d167ce2c007ea61
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: c9645ac2610e4d67928788bdf6da8c6d
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: f2d6e7fe6c574c7aac421a1d102df666
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 07ba1a6d17ef487a9e5e2bbda3360a26
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=4 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: ea01bfbd3845418f9152e5fd9d30b8ea
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 115d04780eff463cbb00777a8d6e04cd, a0ce43dc96c64c5c95461a145bf2989d
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 84e358b0ed8a40acbe8d28e2ee0bdb8e
- **2.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:48; state="uncertain"; refs: 41dad6bc9d6b4e31b27fa1c0cfd1b305
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 5a710df351bb47d4bc67b397c947b66b, 2e8877b1f3b946d5b6d4e73474c955fa
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: beac10b85d1742dbb62be8a0f74d6c92
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: 6336d815bea84191ac873378a2e204cd
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: eddee889ef214fac835fb69171c0ea38
- **2.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:52; state="uncertain"; repeated 9 times through 4.4s; refs: 5fdc31abcc1d446091ae521495fdcda1, e7397c94141444d4b58ea56855a67948, 851c85ba519b4feb9939767a74a69b9a, +6 trace refs
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: fa6d5392030340c08a9cb7b7292bd36a
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.36; entities=[]; refs: 6ee22c47fdf4489bbe01fe73bf20f07f
- **3.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:60; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.2s; refs: 06deeb549ba14e079e2211852a795a7e, 8b9e0c5688e4488ca348351558e0c99e
- **3.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:60; expected_effect="produce the documented effect of ArrowRight"; refs: 1d17729b07b74bee9cf2d3898d71a364
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:60; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 8.2s; refs: 84546bd56bc243019edf3718fa9a235e, 0c6528e801494fa6a5b55835ec2f5c7e, 139beb003f8042f78abe087f6325ce1e, +24 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 4bbf0cb048374dc48cc577ad7a160066
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.36; entities=[]; refs: 75b36a6bfb5e4080a95bcc7b5146e13e
- **3.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: e7078dcc580e4f33989d40e9d93771ff
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: d242a1f9fd2749898d6e82289faf40f2
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.47; entities=[]; refs: 001474d3dab042f589c4f5585870f60b
- **3.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:68; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 25 times through 8.2s; refs: 11627eeafc0543dea666213f1f468634, 0fb62616a7254376a8abe476681523c4, 52a6f8bbd2e34182964a8c7934c49b92, +22 trace refs
- **3.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:68; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 5.4s; refs: ad644325e57f445c925e8fe8ac8c0dbc, f76f4886bc524864956e5716106129a6, e24711d5c6964416bd731edd34238223, +3 trace refs
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: b0ef79909f384a23b17756335cf4c99a
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.47, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.47; entities=[]; refs: ec8afd0729984c5eae4642ee22d4ebdb
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: e3ad56db8d9f4c899ec406056979d316
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.47; entities=[]; refs: e5feae25f6bf4c83ba811686caa962be
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: c308c0bdf63a402f827ea709b1d63b0e
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.47; entities=[]; refs: 1b7ef8b1b4a2442b9c6ec3a942a99256
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: ebbe27b9730d49a7b103e9d95939ede9
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.47; entities=[]; refs: 7dfcb46993fa452b9d748b13be97fabc
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 20466da973204fff89133d6013ac86f7
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.47; entities=[]; refs: da1faad827ce4cfa988040865694fbb3
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 02419bc7fc8146b1a7611e44f2407d64
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.47; entities=[]; refs: 2e31d02451794e11882e34603f638ed2
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 29272325425146c08dbae6191a07a717
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: e6932ee69e6a4d8c9e6c7415c01f20f4
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.47; entities=[]; refs: 02c593c317014d319827d441d5ec0729
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 1e31ccbc54bc44b79de495391d25e0d8
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.47; entities=[]; refs: 27200542a87e465b88756b9b0d47faed
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: b38cb5fc48fa4c729ee79c37b334b47b
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.47; entities=[]; refs: 94e7be9baef44bd68d1ff4d3689bc577
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: c6473f9655254dbd810f87fa49d9fc27
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: b68880698d28421bb039944bca2d38a7
- **5.60s | G1/G3** Objective refined: unavailable; obs=gga-1:blarglike:112; reason="verified_lifecycle_transition_completed_entry_objective"; refs: c580ad9e1ba14e4cae9b4f3b58af2e47
- **5.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:112; expected_effect="produce the documented effect of ArrowUp"; refs: 14fce6faa04744cd9be9981bc3fdd943
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 45dd719bc2f04ec786ef6bc8a16a2133
- **5.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 883ef8e5d9fd41449f35a61a437c8126
- **5.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:116; expected_effect="produce the documented effect of ArrowUp"; repeated 13 times through 8.2s; refs: cc614d47a1fe4293bd9fde82d44df0b3, fe69fbcd7e9a44f6806dd05dfd71898d, 974184abdf1e4311ab9324cda2aeafef, +10 trace refs
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 74088a72882d4fd68e6cdcd6b7cc0df5
- **5.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:116; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4423dc92dd54497d85755e3c8bf027fa
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: d13eaa3fd2bc4a929c532184f45c5013
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cbe85d66e2c34ea88a982ee33ebae51d
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: e1152ab10e164b2d82214133af5217a2
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 0ef452e8eeb64b9da11cc47e6dee52a9
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 819f0a271fcb4a798601dd8b7cb2fd67
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 489ab1e4678b4a54a288b70e1fd52222
- **6.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:136; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5175f8782cd14fab8a0da68f96e656a6
- **6.93s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, collecting nutrients from flowers and batteries, and reach the stairs down before the battery runs out; score is floor number; obs=gga-1:blarglike:8; reason="The documented run objective remains primary; the title screen makes beginning the immediate prerequisite."; refs: 38abbd09d3834fa0aec78435e9e6943b
- **6.93s | G1** Objective validated: Traverse the turn-based dungeon, collecting nutrients from flowers and batteries, and reach the stairs down before the battery runs out; score is floor number multiplied by nutrien; obs=gga-1:blarglike:8; refs: a8a5322de14d435290712e50ddbcc3db
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 377c66558bec4d48b0f9c0329433a1e4
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 6952bef332e44d538e0f7cbe566b38d2
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9a706e8a5fef48c2a47e5a613d09a236
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: cd86b8d671214cc0a0841c651f515b3c
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c48884ae0c3f4813b1f3dbc516c79e7c
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 67dc69bd5e6b4f51910bef74c59b8a3b
- **7.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:152; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a692d486d49249cf93921cffe9a01ef4
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 747d40be7ee44b078e899f227cb2b9c2
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: e6272992ba1a46abb756600b6e0ecf21
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0882dd1fa9944a3195b3cfed63496a4e
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.0s; refs: 6031c98c5bf943bda3d2e5502d23f0ad, 97042654767148f0a8020e6a75bea49f
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: a07d06aaea574fd4bc0d9c2bab31c052
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b7021584f6ab473f8af01b75921119e0
- **8.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 27 times through 13.6s; refs: f97371f072a642a79311ed7cef4c46da, c7f25f548efd4d40abc8aace35213979, f59065cda0824b4ba1f1268a07482cfe, +24 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: 5acfc13ccde44d0f9bbd16cafa597c9b
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 13.6s; refs: 4558ee360946410e956d25065d5bddd9, e04ff92b46ec4691aa39b41f9c4dea81, 91381fd70999462ab414e8a4d645c814, +24 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 326da0a9f7f249a298b953a606b7b464
- **8.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 04c141e2311e47069b5f1e27c8ab1540
- **8.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:172; expected_effect="produce the documented effect of ArrowLeft"; repeated 26 times through 13.6s; refs: 691fdd1a38884de1b1fd993de782157a, 3f2f01e076ee43a68a4fc8edb8d0aec9, 10a582cfeb1e465ebcc6e1b553a88006, +23 trace refs
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: c500e268417d4452a3a3bafb8a89c979
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: abe3819319c9455885c0c53be473aecd
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 69c1025b1eca45eb8cc09f1e62a68aa6
- **9.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b68f55cf58584f96987c10a477983f08
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: b6fbefa586f1471b92de93e6077e5c50
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 817e214c137b4e4b9757808205057935
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: c908aead362f4c0990c40c018787f2a2
- **9.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 10b5358794bb43b4b6cc2fea7a865ecf
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 2b2cbdaa58e24425adf84bfb3f7d5dc0
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 7730996fd0474b56bc3705cca539f6bf
- **9.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:196; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a032117f67d64759af1295ccdc8bd07b
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: beadbdfc06d74e77a89a905788781446
- **10.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:200; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5776d325f681472b896eac06cc7afb75
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 2f4584b6842a4b66abc29db1a9609772
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: bc648edd16ea43369beb20db8a7fa6ec
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 8e6b929e19264beeb49f5b6fbdaef606
- **10.69s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 257 times through 79.52022842608858s; refs: 972ebbee46574df984a37ce9093f486e, 0478b6d5307d4ba689bd025ed71d033d, d253bf1bef954576bcadab6e6606cdb4, +254 trace refs
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 1db2832fa5f14b94962c4b1d2b0a5f1f
- **10.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 27db4495f29c48a2a5488e2bcd60b553
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 534090ad2b1747eaaa2342f37f75bad3
- **11.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:220; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3f05a67679c94493a394f84d344aa977
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 7350db7f020f48f682dd77dc554e949a
- **11.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:224; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 09c4dc59040142d1a04c646400ed5754
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 43fa798e0be44b4e850ac865f2003f73
- **11.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:228; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3115a566124f4193823cb19c8a811fe6
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 1b8f985960ea46dbaab657f356c01669
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 45e9bbaa2d814a9ba65323ebbb816c47
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 42b042747c044b0fae0faa1bdef283a0
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: c00da948c737465cbb9fc4744d639fed
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 3e90c07e16ed4fb4bc314c4f67fc1aa0
- **12.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:244; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0705aa7ab1ee40b590cb17ddb8d0d700
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 9ea70409e2814ab1bbdfc5c11c49b04c
- **12.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4de3b562783e4b09a3da2ec0144f187c
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 7a19332cb2da40beb010e8a2b5866006
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d325df3558fd4b04b5641318ba5286a4
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: e34b415678704ca78e9cdf6702dcf1a3
- **12.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fe9fe5c5a0b249fbb29ee22dd972a273
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: c54cb01f3132465eb09da959ecfe0616
- **13.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f10a3fadd67e4690a4ce148133203dbd
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 43e2048b165b4c779af88e8c5f9673ec
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: a14a5158298c46869a0e31c5ab69f2ed
- **13.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8396fe87c808413a9800d81c3c1de45c
- **13.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:272; refs: e9497733781644fb83e69218ee27893e
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: 13223f66ea7e446d83896b1f95c3d58a
- **13.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 51326b6616ee4d07869715dfe254e89d
- **13.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:276; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 33 times through 20.2s; refs: c2f94577d20f459ab2782121f92c29d4, fd79812dcfac4ad2aa05f617a95be57c, 2ea90c8dcc5f4f25a20cd62ad9ca2f43, +30 trace refs
- **13.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:276; expected_effect="produce the documented effect of ArrowLeft"; refs: ed48e3eba6854355a130b18bd1997621
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 6e44e6036f784e11889e3c173ba05985
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 59cdadd50a3d4518b5d7a0c1e6a3fbc5
- **14.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: e762525e3fda4fb4ad6c0ca45068fda0
- **14.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:280; expected_effect="produce the documented effect of ArrowRight"; repeated 32 times through 20.2s; refs: c0e933c1ffd744b5a2a6e1bb25a62a04, 982449181cc84be9891934cf867b9874, ced286c25a5b41cbac077ba181786bc2, +29 trace refs
- **14.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:280; state="success"; refs: b7b055a2946c463b96014871e5c7a63b
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: cd00937b4e944ea8bac767f5c25ac79e
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 886a9bf547fc4be2a8649205e9c34a04
- **14.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 9817674f83a34a7fb9f58afbda0a7e75
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: dead5df8ad7b4d42a306aabd7a8d63d0
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.0s; refs: 2cee2d04264d4702a24a4c1605a89e1c, da2a2e4879fe4510870894d5e15217d6, 96548ededc814d95969639460f988deb, +2 trace refs
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 026849163ae54ed19c1172a5651266f2
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cf33ca92a2fb4a0c9ee30dee3dbd732b
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: 57ed80cd47cb4462a79f8b8e2a896330
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: cd707d19005a4899b39a15c775b12e0f
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eca89bb3ed9848d38561f28148f70703
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: 57c2a7cc0e1848df8ec84537796991d2
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 2157743d36064e53ae0eecac2403cffb
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1f906c25e26a4108b9b1521070c11016
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; refs: 5efc56169b2f484a9010ae022c87ec0f
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: e04b9fe5082b488cbe4e65cb1a782f22
- **14.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6e3a3d4a69a746f19a2a701546bda019
- **15.00s | G2** Lifecycle success; obs=gga-1:blarglike:300; state="success"; refs: b090638e9ed740b5951a299331234e9c
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 067b9c6bbe024a289e8c119a72aca556
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1ba8a2e6fe7f43468e1854ce0b37ac39
- **15.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: c7a83b7ca70444debfca2a6c6b0fc78f
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:304; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 20.2s; refs: 0ac337852ff044eca76ae47785b8e287, 4eaeb4e1c6b946aaa14a41b8e34a674c, cb5c30a816f54aa5b9c00a291774aa53, +23 trace refs
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: c873af9fd5324c53bf491bf0aadade62
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 698145de32d740f6969a2c20658f23d1
- **15.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 116354023c2d40bc8cd8a490e0d98a5c
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: d08014f6d84043bf8c71a19098676821
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: a5699dc399a842b084e64783b6d43bf8
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1e2a3bc9f20f42ec8410a18aff38a679
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: b7d3ee01201b4d29a84f5c88b4979bcb
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 36cee52ba5384b51bd8684b27d434dba
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ca4599390db24b8da6857d1804c74ccf
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 420aa9eb1e7f456baccaa912f40aa8a1
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 6ca5d6bba2fe4518abac1dab47386203
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: d85a7c6d8cf0481c86e30c9bd1d7e950
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: ea9f97f4ad77482592b792a328001be1
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: 70c5e8879be04582951912bd99564225
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 7c42bb6edc6e48b2ad3782810a7b62c4
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: 5d0e639c64d24227914addbf367a4507
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 577af20ae2e9425494ed1d6035fad182
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3fbf688a9cd3466f87684d9757307e1b
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; repeated 10 times through 18.2s; refs: f56dbe2599d942ec94d4d0b56dfbe637, a99a4711e6e0400a94704a87c677e401, e9769569ead44e719e528a43b925c6d8, +7 trace refs
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 4835675c5d1c4303ad29cf26e1d8a5c7
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4947c44bd2a141ad854a804425e6b96a
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 1324e742da534be6866ffef7e4ab41ad
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 15fdeae9c34d4079b4906c0f54e3c4ae
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 7c380f52d24b42749c36f2fd3a4e1215
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4446, identity=0.69, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4446"; player_identity_confidence=0.69; entities=[]; refs: 1ede66155a94498bbc7e2d873c92ad9d
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: bbf29d6f607d4152b13a53f2711cce33
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4446, identity=0.69, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4446"; player_identity_confidence=0.69; entities=[]; refs: d586cd777b6a453e8036a5e2275673b9
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 79a51bcfb19544c786574019a14d9415
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4446, identity=0.64, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4446"; player_identity_confidence=0.64; entities=[]; refs: 67ebea746eab48c6bbf555da451668ec
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: cdf9268643ee43f9b14a46d51a9e4971
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4446, identity=0.64, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:4446"; player_identity_confidence=0.64; entities=[]; refs: fb2531a8e4ef451dbccfccb025ef9fbe
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: d6893456856f478cb47aa78a86b29891
- **17.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4446, identity=0.64, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_track_id="cpu-provisional:gga-1:blarglike:4446"; player_identity_confidence=0.64; entities=[]; refs: b8dd123456ed4f8fbaba7ddf8e80fc94
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 82c67f278e694e53a4a928068e0fd920
- **17.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4446, identity=0.64, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_track_id="cpu-provisional:gga-1:blarglike:4446"; player_identity_confidence=0.64; entities=[]; refs: 3e9488db8f604af38b47f1c0bcabb15d
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 4c9853ba60734151aa89771bc836e233
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 4f19cf87c55449edb5e079a2a69741ca
- **18.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4446, identity=0.64, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:364; player_track_id="cpu-provisional:gga-1:blarglike:4446"; player_identity_confidence=0.64; entities=[]; refs: 0d7dbdb09a0d46bda6861881f66d140b
- **18.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:368; state="active"; refs: 63a9b7b2871b44509f58d96fa62d4cb9
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 1cbef6d92d6848f2b79abfdd7c837e64
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: ae595d825c5f4d18b4db16924405e08b
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 18fff585ff514bc48ad3195a3696ec10
- **18.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4446, identity=0.64, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_track_id="cpu-provisional:gga-1:blarglike:4446"; player_identity_confidence=0.64; entities=[]; refs: 9bd24a4e821e416a8dcc15d9636cd205
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: e36408e420fe4205a4d7a34e94b264b4
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 50634855467c491b9f842c18b73c6c44
- **19.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:384; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f33cfe8b994947de866a56ab44f450ce
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 170630ee10324539934d12648ed665b3
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 75483e99e7a64fda9839b032c52f8c13
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 7618a32ccac34ad58f2db9fa61974169
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 506ae2e414f84c018d089c8e4a3f5a05
- **20.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:404; repeated 2 times through 22.2s; refs: 332a01a2434043909e0cfba8e459dac8, b2478f11ff3b46be83e8b436583bfe97
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: dd644991f4d7400c8f45a8fdbb6dab40
- **20.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:408; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 6ea3a218663c478a8cf0a29a457d2da0
- **20.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:408; expected_effect="produce the documented effect of ArrowRight"; refs: 4eca802a32ed4c3bb79ed68527f140f8
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:408; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 29 times through 26.0s; refs: 9684b57a26164a5b962e75f932c60f0b, 90b631fca30f4e8592bd8d6d138fafc8, ff5aef38f0234d858ab8c54ce3350bd3, +26 trace refs
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: fc93a351084249c9a5504623b0c22fc8
- **20.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 360529119848499292c4f082feec0271
- **20.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:412; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 46b82afa530f47d5a9d933db1240760f
- **20.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:412; expected_effect="produce the documented effect of ArrowDown"; repeated 14 times through 23.2s; refs: 80a7f3e074a44ba682dfa74bce65aaa7, 3bf2982a1e2d40c4bf2c99e3d1846fa1, bbaa0af88ec8456281ef6e6b11951fad, +11 trace refs
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: f5fbb4c8c1764215a06a0626e9b7de87
- **20.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:416; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 51 times through 30.8s; refs: d5969b02a5dd4aa396c1844b4ec1ea94, 4abe583e0c034973bc6d60d87959dfdd, da677252eff74c0c92bf732e39dfd78e, +48 trace refs
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: 190582aad9f8481187e0411bf260934d
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e997f47902c14dbaa19d5120dd47c8a1
- **20.91s | G6** Learning update: action_sequence; obs=gga-1:blarglike:324; outcome="repeated_stagnation"; repeated 5 times through 71.37843589403201s; refs: 870e62c58bd24646ad1a4bda3a5147a0, 119c64724def4cdea08ebc5c73ebdc17, 337bbe5b2e824298a5b442725c863631, +2 trace refs
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 73d0df5892ba44869a8cfd662bdee1c0
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 09c8eafeaa9f4d898b600814b683c61d
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: 141905c6b9c242febf85f98bcd18e76a
- **21.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:424; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5ce314677d65445198e92a67dcfcf00f
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: cd28b7f4edae4e5eaee075944b29c33c
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: ca297459dae341bb8f9aca31a4edaf4d
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: 197c7ab9685141b29703db2cf3edf83c
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 9226f31585c94b818b6568d015435fed
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e80b057f9781462281aa7f45e241a627
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: b4fc9dbeb3394219806467f04b61f4d5
- **22.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:444; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2aa8fb8e54ab4211b410f5b4a596c6da
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: 771ec811ae7242b6a160acfd1a311fdd
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c05d152ea81244959aeaf40ccb8c16d0
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: 1d802ff80ed741768c0a22cd716a4025
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f9f9703c5ded4c5fb4d3b765d143c0e5
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: e7edf22a45b24ef5b2c092838f4d7caf
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 80e7b4b9294e45afa482eaeb724c70b9
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: 7a6659d0ce4e495da54ca8c40648fe32
- **23.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:464; refs: beba49353dc94c3dab2266f09aa091c0
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4b525a48533b4e1b9bd300b5b964bd11
- **23.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:468; expected_effect="produce the documented effect of ArrowDown"; refs: 316f2ef0b4bc44a9a14a37d90feaff40
- **23.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:468; refs: 14dc757f83d346fbab3ad091a13cb6f9
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3e30e0692dc9425ca8918f07bb77817b
- **23.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:472; refs: be5993f791764c6496a42017ad02848e
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 82eeb86e6d4d4d0c8c48133674cc48b2
- **23.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:476; expected_effect="produce the documented effect of ArrowDown"; repeated 6 times through 25.8s; refs: db36cdbb0544416b87d9b6e0b73b4d48, 97ad0115c33b4934a73aeae59c30d3ef, 0e25392ef87b44d18b50a20ed136a523, +3 trace refs
- **23.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:476; refs: 7b5c09092d964b4ba0f466b52b946937
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ecebcb9d005b4d26b6a46c8c6b22beff
- **24.00s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:480; repeated 4 times through 58.6s; refs: 433d22ab5ddf49cab0bf06067c6c531d, 6deb95ee6bda42b89d54d87ddca9c707, 38f206eb21fc4ff2b3c4817106b7c1f8, +1 trace refs
- **24.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:480; refs: f38abae4f45c44019e17fc6907bf5a34
- **24.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:484; refs: 5792ce3dff1248f795020d3adabdd297
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 699f202a26c54afe97ac34fca59046d9
- **24.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:488; refs: 62ad7e075ab34709a67f77647e3852b1
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ef18f7b41ba5465da82acb401e459b88
- **24.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:492; refs: a5b05b05af8d4ad39742896cb4f4f6e4
- **24.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:496; refs: 7d48b9417205469b82b1c31e865cf878
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d1710856baf140998e7aee7c622ebe2d
- **25.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:500; refs: 8a9170794a5c48bd949290be4f25d49d
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c7cca2223a4c40799a37ce24afde1ab2
- **25.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:504; refs: 31d06ab17f514e2593be0fb6bab2485e
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5d81e9853a294bc7b861ad94dfacd55e
- **25.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:508; refs: 655a678fc21a426290722fffb08e2ea3
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 972d04d89ccb4c129d407a597b527fe8
- **25.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:512; refs: 8e1342f994d34c8ea7768597fb3c5f8e
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9526512998034d2b882257b48ee288d2
- **25.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:516; repeated 3 times through 32.6s; refs: 6e4d8efa788f4ca78770de53ea81cf0c, 4d79e6fd4486404bb98cb281daafc62f, 9a5074c3f1a74a988e3f9cd22eb53f75
- **25.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:516; refs: 5dab31e355c3465a8d784550711a6bff
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e5ee482aac5646d39bb2911beb38ec1f
- **26.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:520; expected_effect="produce the documented effect of ArrowDown"; repeated 26 times through 31.0s; refs: 61c23a08a436497b9e104541824ae8c1, 250bbf182b7140df971f94acf2bf35d6, d16fb32ed4394c5d91731923d97ebeb7, +23 trace refs
- **26.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:520; refs: 93ca9ed5eba04eb1b4956afd9cf3e14b
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 60ea81ee3b0c4659a612c15f99869f76
- **26.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:524; state="success"; refs: 9794ca3dea68464b93b2bd693165e515
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 79af141767ee435e9a94aa52dbdbea69
- **26.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:524; refs: 59baf00732e445d0a6b73e701d68095b
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b70a044e1f1448aaa3e63640f35052ff
- **26.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: d04ea60f760c45e8a98cb524ef136117
- **26.40s | G2** Lifecycle success; obs=gga-1:blarglike:528; state="success"; refs: 66710c0d64f241a1808638aa321f07cf
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:528; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.2s; refs: f52c4da8c77449f4ab04ff10f02b43c1, 42ceb0052fb3493089853061e6d72a6f, 42158146467e4646abad0e319cef3074, +2 trace refs
- **26.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:528; refs: 612ecaa9e9274878876112502ce0a1e2
- **26.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d6a37bf497f54dabb0a1bdb767c8cf2e
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; refs: f3384e2688894486ada63ace19f6437d
- **26.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:532; refs: 39f0c33475414c14a48da7b004d94175
- **26.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c47e0070398a45769a1a24bc0a81a6df
- **26.80s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:412; repeated 2 times through 70.02968263602816s; refs: 52e273c2af29402686e0d63948ac7bb1, 7dabb2075d04403c9fbc0f67f7542899
- **26.80s | G2** Lifecycle success; obs=gga-1:blarglike:536; state="success"; refs: 43252fd0bcd143418cbe0c9d0ae40552
- **26.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:536; refs: 2d0043e44f634ff188a280f54449f36a
- **26.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:536; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eed92219a5a744b7baa596a2b62a7ebf
- **27.00s | G2** Lifecycle success; obs=gga-1:blarglike:540; state="success"; repeated 2 times through 27.2s; refs: 49263fcb10bd43d88683da2cf6ab7308, 5641fb7d62f24c32b501447654ba384a
- **27.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:540; refs: c50daf7f6005450ebda43aa104347469
- **27.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:540; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fc6864c770b84546852214d55b6d6474
- **27.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:544; refs: 5956ac87e6284909bb6e75911844671a
- **27.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:544; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 33ab302a965842768e8ab5f39ec5707d
- **27.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: b877f91aae6b4859b0c88b36eee384ed
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:548; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 30.8s; refs: 4b5b36e2c61340828ca3267f1461f7af, 8fc5eb7742e742bdb8a25a98ccdbf6cb, b2b53a299e0343d6b2e024a5fbbdcae4, +15 trace refs
- **27.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:548; refs: 99d6157f186c47c2843a411e290e477c
- **27.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2fad95ae9db24156996bd9edd22bd9b8
- **27.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 41197745d57b4033833604557b295a5c
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; refs: c38c2060d5414de7ac4f907605aeb8f7
- **27.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:552; refs: a74d350910384f91b39e300ec00dae28
- **27.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:552; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 65b2476806b34248821b262ba65a54eb
- **27.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: be4000437ccd4f4298228d35d774ba07
- **27.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:556; refs: e539d6d898c74de9a3fe3edb95c0c987
- **27.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:556; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 759700e917e24da499cfcabafec0b2f8
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: 6b665e2244b34a69a56f3d8ba7999976
- **28.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:560; refs: 4e2804aad6bd4d698bf2eab14811059a
- **28.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:560; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 6f109d1025134417a4594e26b8b6c2cc
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: 4a07467b83fd418988e7c817149ba055
- **28.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:564; refs: 2f1d4f67eb4c48d1b28418fa9f340960
- **28.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:564; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 13495444975741788306dbce2256573c
- **28.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:568; state="uncertain"; refs: b42b3ded42d64eee8b4dc0ef0c7cb478
- **28.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:568; refs: 9532b2a2f1054a138f947f3777353603
- **28.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ff9cfcd2bca74c2f9aaf710be12f2699
- **28.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:572; state="uncertain"; repeated 11 times through 30.6s; refs: 0ce57d1684d1411fa43874916276bc7d, 341f0a65d08e4c96a1b38b9603a7733c, 25d6d91dfdf54c79a7e1e49fd8d8d2e6, +8 trace refs
- **28.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:572; refs: 0d5cfa771a4c466cb6a1ac2268122968
- **28.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f1b42697a0844046b263749de53720d9
- **28.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:576; refs: 554fdf8c10354fdca4da786edda9bb4d
- **28.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2e18b613e82847448afbc20e968e48ec
- **29.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:580; refs: 6706902d6b5d45f8823e9a5ee34783ee
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.6; entities=[]; refs: 3267dc7be44b41f68391950b9751aef9
- **29.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:584; refs: e0cdd445856a4cb299ba40bff6e8c8a3
- **29.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.60, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:584; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.6; entities=[]; refs: 2fc05cdb163c4d97bc080cc50edff219
- **29.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:588; refs: 7ed6ef6612d849f0a09cb8706b9067cd
- **29.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:588; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.6; entities=[]; refs: e3f27817add54956b494c991c5cb984d
- **29.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:592; refs: 3ef61969130a428f80d52605ba69c9ce
- **29.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.6; entities=[]; refs: 1dea4c5996584c659bcc514f6cecf60f
- **29.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:596; refs: 2e7ced52dcad43bcb6d509aa62140a61
- **29.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.6; entities=[]; refs: 7d568aed535f48e4b51930f4225e02f8
- **30.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:600; refs: aac1f7966b0a420c818d52661c2e2720
- **30.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:600; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.6; entities=[]; refs: 6570acfbc4f748e2a87a8b58a8985ce6
- **30.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:604; refs: 3c26f95331864102883661d5bd9e8ddf
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.6; entities=[]; refs: 0b4e7de36b9f44078db02639c48f55b6
- **30.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:608; refs: e55293f1e73d43fca995d6dd8475410e
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.6; entities=[]; refs: ceca50a976514f1c9fef967717151d9d
- **30.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:612; refs: d048047381e745b8a18756affcd08e7a
- **30.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.6; entities=[]; refs: bec1719e56944ebaa33215ca464fa16e
- **30.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:616; state="active"; refs: 0b1133425bf344c4a27683f8dd720706
- **30.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:616; refs: 4c8f8d3013014f7ea8bd68717438f099
- **30.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.6; entities=[]; refs: 33c2210876d945e2ab3520a8a839ab1c
- **31.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:620; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 9 times through 32.6s; refs: 39180f780c0544188f3f65cb06db3295, e25a50289ca44997906abb9d5872ff28, 3a99a798ed0143ed9fc20cdfd5cdec98, +6 trace refs
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:620; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 32.6s; refs: e0980db1985241ea91492fbbc4347471, 4cf6f621e72845bab26b0638e3661ee3, 8fed804901114264b1fe6fae066b0bc7, +6 trace refs
- **31.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:620; refs: d90db6fcc38e42aaa4dab65f86628738
- **31.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: e5cc379cce8c4bb49a6e88c07cfd5a2c
- **31.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:624; expected_effect="produce the documented effect of ArrowLeft"; repeated 9 times through 32.8s; refs: a49e5e581e3242398d98ad7f2f188e1e, 8bda5c7676e4408a946aa9ca42af9d03, 0895d114d5df4f599cbca5371263d0e8, +6 trace refs
- **31.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:624; refs: 206ffd3d4f2443c5b0d7b940276b0425
- **31.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.60, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.6; entities=[]; refs: d4281bee893d4a5d8922f39c2f4527b9
- **31.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:628; refs: 2d8426f465b84cf58eb8b8ce7f25caf2
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 2beb630dd1bc466aac5d5d3693f28cc8
- **31.60s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:632; refs: a4b42131047744b7a0c0f2ced733547b
- **31.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:632; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 0c9bcbaa7180447c8f21b09851528615
- **31.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:636; refs: c5d6e5b3677a4568b3b5481ac3de02e9
- **31.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:636; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 77b271d51e1444c593912a502ca146d6
- **32.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:640; refs: 4bfd5ce4abe54280bb9b68e9c8e5c710
- **32.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:640; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: a30099653926456cac3701c3e65a6a84
- **32.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:644; refs: 760e6e352ee8470a92d0969b7e65c663
- **32.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:644; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 3e13d3e025a044158c6aa9b40f91f06e
- **32.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:648; refs: 823725be28174c68b749d74bd7198ecd
- **32.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:648; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 5f7edb5e69fd47aba72c0e67172dbfb6
- **32.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:652; refs: f8fd9a2708da4a64b5d9011400b0367f
- **32.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:652; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: f84460871340413b9ead5799ac60e705
- **32.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:656; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 27 times through 38.0s; refs: 3b46561700a24517874a5d6042b717c3, 5186e6fd77274887bc7b43029b86714c, 58e160664663492e834a58b29bc66288, +24 trace refs
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:656; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 38.0s; refs: 45195960c9c340c890d77d3bbaddc1a2, 14569bfead7c46c78904346ac24fbbe6, 8aa497e21948420c820b2bfbd3ecf3f1, +24 trace refs
- **32.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:656; refs: fdb39936a05f4e408d848184dce27148
- **32.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:656; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 6b0619c94f054fb891922e8b4aba54b7
- **33.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: e8de6e9ae0fb444285951371883fb371
- **33.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:660; refs: a55740828d14467da98121927cea6b73
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 02a4407885074cbba79f8ba81ca4878e
- **33.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:664; expected_effect="produce the documented effect of ArrowUp"; repeated 13 times through 38.0s; refs: d41d58909e86405c9a27aa1694f31919, 428fa5298ad04e72991bc0ea19a65a7c, aca10476a637407e9390e09723984731, +10 trace refs
- **33.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:664; refs: 4292e8f5c52c45d599406cbf91013325
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 7a5d0edf6e764c52b829c5a3754a1d78
- **33.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:668; refs: 890b2524c71044ad8cff76219e53d125
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 42608e08e6234bc1a853f58d605bc041
- **33.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:672; refs: bb624193c2a7442994ad7549ab4b2526
- **33.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:672; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 01e57291f5d44156a0ae9f4313c1e833
- **33.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:676; refs: 41fe92346939444bbe2090b2670f6fb5
- **33.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:676; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 53dd1832b3cb460699f7de87d5f48f34
- **34.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:680; refs: 32b2df4e7ddf4422bcd05173097367ab
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: aa44fe67f21745b5aed465b120b58748
- **34.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:684; refs: 86c1ecce036649048dd9781d7d708a56
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 87faf3b84e124f50ab49809ff0b48ec2
- **34.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:688; refs: 89d137a1ae4c4380a85d1f9406b61075
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: a36a1345eca74e4c9fecf3911d3f2b17
- **34.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:692; refs: 8104c8d3aebc452ebfe6ef8e09d70edd
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: de50193cb1ff4e2c90dcdfa9dfc3fbdc
- **34.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:696; refs: b7cec4fb099148109bf6f23e75a0f71e
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 396b643790ab445a899e0795d711b1b6
- **35.00s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:700; refs: 2ffbd9c7fe364dd4aa0387bfab5f005b
- **35.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:700; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 377d54486fe24328b2eb8a9abd3c5862
- **35.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:704; refs: be31b597150c4716a78190084fcfd8f0
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b7ae274f470447d1994c6667872f3353
- **35.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:708; refs: 03a8c40abf3b4edeb5f49ef7df739164
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 2e03aa1d7c0c4d76a8fbc1d9cfde3919
- **35.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:712; refs: f379257e13744a9099ecc79f4a26a2e0
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 0662cc1e9bde43bf83a7c71dd6a5404d
- **35.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:716; refs: 71a24bc36da44d699a7a9033a518e3f3
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: af900f932f77430dabd98844c933d0df
- **36.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:720; refs: e91b4ad320524a5d96b7b4f0a2386bd6
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 30210ddfa07b461fa8d720c32a7fa6ab
- **36.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:724; refs: bcbd8a25ce364cc2abfe821e812f37c0
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: c50a99c61563421a93ee47d53b4c2f72
- **36.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:728; refs: 94183edec6d644aab63cfb1dec0bc7a7
- **36.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:732; refs: f9013aedf737487c8b2a03487f7e2ce3
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: a627254266804fb994ab191730735631
- **36.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:736; refs: 81b150d1bd5442fda1d571986b1b63b8
- **36.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:736; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: e77d11a6048e4351979a43ae0a316699
- **37.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:740; refs: 9f006980a7f943db8243b927037b9660
- **37.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:744; refs: 8f1a9c69afa54baea9be178136397ecd
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 85f89e196ed4470aafdf53850ff4c5ac
- **37.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:748; refs: 95b8a771bd6c4351bb98cdeebba17acf
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: dcb194bb86844692a7b0fa6733a2a012
- **37.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:752; refs: 7bb9ca94cc99413c90dd1aefc431e3a9
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 2592af2c1905491ab7027cb60cbe94f3
- **37.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:756; refs: 704d7d505aee4d12a866a04085e9cc0f
- **37.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:756; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: caab0067c2774371b1a20e1e94fa161d
- **38.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:760; refs: 8b34788c98a145ce94fc73f89c3a1990
- **38.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:760; refs: 4097b1f5dcfb47b1833bcc5d74f1f6c5
- **38.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:760; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 548beaf6f5904ed795c0001824901e8c
- **38.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:764; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 33 times through 44.6s; refs: 377079f6ce4b4c339aa3d2c1749bfd30, 22b6acdc86654114bcec6eedd2035182, 7d4cf975eea14cb2b91b8164085a4ef3, +30 trace refs
- **38.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:764; expected_effect="produce the documented effect of ArrowUp"; refs: e3279f48f075499494affff832398837
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:764; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: daa5e76865a8466781b6508e63f1bfce
- **38.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:764; refs: 1636b78484a149499ad749f57d9f8384
- **38.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:764; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: cba7cb68cc5b44f1bc22af733d05942a
- **38.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: eb61d81db4d94cf08412bf936ccd4c4a
- **38.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:768; state="success"; refs: 5f6945fe1dbd4cbc9b74287496f49da8
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:768; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 56792eb6082649858e2667e5e42e2903
- **38.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:768; refs: dc90e2bf5e33479e86b652ed0e479824
- **38.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:768; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: e95d86a6c3ec43e7a3799ebed0cf113e
- **38.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: b3979e46d6ad459db3f168f4164daedd
- **38.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:772; expected_effect="produce the documented effect of ArrowLeft"; refs: f6a24ad9155642b39f39b1e964d6b197
- **38.60s | G2** Lifecycle success; obs=gga-1:blarglike:772; state="success"; refs: 22369e6830e24005afde672cb602cc2d
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:772; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 39.4s; refs: ea4ac30227d44dcab92f2abee695c8ab, 58c3038d164e4e5895a72416bec8addb, 8a2be1ae372747e6a62e9106e450c271, +2 trace refs
- **38.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:772; refs: bacd02bf69f24ff7809b293f64bffb69
- **38.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:772; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9ef1042d026249eaa34056ba41ca51c2
- **38.80s | G2** Lifecycle success; obs=gga-1:blarglike:776; state="success"; refs: f9d79b2051e54b9d98857f1238cce26c
- **38.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:776; refs: 39fceb49260c4a2b8ca7e13becb37c48
- **38.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:776; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9cca758ecec24587818bfc94ef94a507
- **39.00s | G2** Lifecycle success; obs=gga-1:blarglike:780; state="success"; refs: 417a0ac470704bb6ae934bc14afd7163
- **39.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:780; refs: 487214fc2a8d45469d3eb0652f1da1bc
- **39.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:780; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 316dec08c4a44f1f9dcea4865a5d9eed
- **39.20s | G2** Lifecycle success; obs=gga-1:blarglike:784; state="success"; refs: 956a807247914cbebf7897fa4d3fb8e8
- **39.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:784; refs: 8e003455cc6047c7bd32f28b3eaa0a77
- **39.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:784; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 17d7c31b3c314411813a5988729ad3f6
- **39.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:788; expected_effect="produce the documented effect of ArrowLeft"; refs: 6867cee25ea4436285b50ad1c55a04e1
- **39.40s | G2** Lifecycle success; obs=gga-1:blarglike:788; state="success"; refs: 40fd4cb6b92540ca8f98888777d67ecf
- **39.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:788; refs: dd496c143d524e4eb9c12aeae43c958c
- **39.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:788; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 81698b4c38744c3ea9ad828edd7761ff
- **39.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:792; state="uncertain"; refs: f3c112ace1124b8eb333219f05b35e55
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:792; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 44.6s; refs: 13969ebdd9964b9685775eb897ae7ed5, 16b5ffc385594339a3ecd029d618498c, 40baed2a3b244fbab82dbc8a81760ecd, +23 trace refs
- **39.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:792; refs: 2949a2a208ff4e6fbd0888b9525141e5
- **39.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:792; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a88eb65fcf354b928110bd83bad8a77c
- **39.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 5eb1aac6f4214821ae10271065897a37
- **39.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:796; state="uncertain"; refs: afd64d4dc873425eb62693a41487e2f0
- **39.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:796; refs: b977fe026696495291daaebdbe1fc6d2
- **39.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+54 provisional); obs=gga-1:blarglike:796; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1eade0547040483abf60a9bda29e1ab6
- **40.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:800; expected_effect="produce the documented effect of ArrowLeft"; repeated 12 times through 44.4s; refs: a1a7a371d48e43f98e3fa2ecaeab4b6d, 44b9ade4f6ac42818fa0886fdeaf2cb2, d7329140cd594ddf9b33df92b588ca70, +9 trace refs
- **40.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:800; state="uncertain"; refs: 3cb9d6576fc24a0a90e84e67c3151ed7
- **40.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:800; refs: ad66878e0dfe46fe99a368a0f6d59446
- **40.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=54 (+3 provisional); obs=gga-1:blarglike:800; player_identity_confidence=0.0; entities=[]; entity_count=54; refs: 6e448a6b3c574fde985e92eab1effd60
- **40.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:804; state="uncertain"; refs: 4fa753cf456144958b0652524cbee940
- **40.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:804; refs: 420a0ce095284a15972d286c813027d7
- **40.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:804; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 321f9b2f69b04c008732d87a2e4fd4e9
- **40.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:808; state="uncertain"; refs: b1bf9cecf4394c3ea69f69165cf2cd40
- **40.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:808; refs: 8c56b4c8f2d9487da6cdd6bb332d0de2
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: c72f8901bf35427e8bd73bf3a0622fc1
- **40.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: fe4558390e004badada55f1ca23f03ca
- **40.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9e5229b47a1d4ef584478d86674f4c68
- **40.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3c9321e63e6046b08d3219e3d3abde3c
- **40.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:812; state="uncertain"; repeated 11 times through 42.6s; refs: 91e044186b584950be35cbab2e1410a9, d2d39837154244f6b59861eadf07b28f, bd591b2583024eee855151393cbd064b, +8 trace refs
- **40.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:812; refs: d0e892c51e354cbc9644ab1e2ff26523
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d104ca9ce6c5462994b020dc04f08456
- **40.70s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5508c918e62a4237bdebd2539ce97506
- **40.70s | G2** Entity state changed: resource appeared; state="appeared"; refs: c67fe9e32f554b3f93bb1645d5317734
- **40.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:816; refs: 10b6b1da5992453a8b4f65432aa23321
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c76f2c2736354f00937ef84c29ebaa87
- **40.99s | G2** Entity state changed: resource moved; state="moved"; refs: 3e7a4c758cc4489592d5f002bd592e11
- **40.99s | G2** Entity state changed: resource moved; state="moved"; refs: c5209e1db9d8406c9fe557e64c065bf5
- **40.99s | G2** Entity state changed: resource moved; state="moved"; refs: a17f13c70c904e84b4d12e92ba57eda7
- **41.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:820; refs: f4d578bd9c744a229a67ec957b55e4ff
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 488d4977e9134ccb8a439cb1e38c2def
- **41.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:824; refs: af1f8729272641f7a4413c20042358f0
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 175c8687875740c9957c388584497b05
- **41.28s | G2** Entity state changed: resource moved; state="moved"; refs: b7eff745f2e040a1a59e2c20c74af53b
- **41.28s | G2** Entity state changed: resource moved; state="moved"; refs: a9518a2ff3d24d15883b6630cf1aae5f
- **41.28s | G2** Entity state changed: resource appeared; state="appeared"; refs: 76f4475f9e874395aa5ce8cc71dd31b4
- **41.28s | G2** Entity state changed: resource missing; state="missing"; refs: c5af188cfac743cdb117f9957bd9fb83
- **41.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:828; refs: db19984e13ef46ac9e18e2459caa2780
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ae7f6ce465a040a79a73e4a18427fe84
- **41.55s | G2** Entity state changed: resource moved; state="moved"; refs: 1e0ceb3ad3da4954bd28a58179b3a1c7
- **41.55s | G2** Entity state changed: resource moved; state="moved"; refs: 989a1a607bd34d0891faaf64045fa0b7
- **41.55s | G2** Entity state changed: resource moved; state="moved"; refs: 14d72f43b81d421a82e8b0acbc791bdb
- **41.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:832; refs: 69d3a43aa50148bbbf01b7986a3508d8
- **41.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:832; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6d888cab33484963ab2b04ea363dc27a
- **41.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:836; refs: ea75bbbc07e44d01bd9d90f352252a93
- **41.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:836; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 18691f910efe4d5ba7202fdb5bd9b470
- **41.83s | G2** Entity state changed: resource moved; state="moved"; refs: 6124516147714639a67dc8c12e5ecafc
- **41.83s | G2** Entity state changed: resource moved; state="moved"; refs: 36610d259b314bf289b96949ae39c8df
- **41.83s | G2** Entity state changed: resource moved; state="moved"; refs: c2c04bc491804753b656aa6368ceb281
- **42.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:840; refs: 41c2a804b88f4a158b68ab713d43fa10
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: afc27745b6b344a985cc435639284e17
- **42.11s | G2** Entity state changed: resource moved; state="moved"; refs: 2d81055aabf1433799d046bd4af88c21
- **42.11s | G2** Entity state changed: resource moved; state="moved"; refs: 719e1a8a3b8a4771b20aba69ccb1166f
- **42.11s | G2** Entity state changed: resource moved; state="moved"; refs: ff91f4c6c78049bfac40f40f382a2444
- **42.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:844; refs: cb19d543f1be471a9e0f9c9773851aa1
- **42.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:844; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7be7232a3f62470db49348bd49244bf9
- **42.38s | G2** Entity state changed: resource moved; state="moved"; refs: be7f34488c3f43cfbb66221c2b27166f
- **42.39s | G2** Entity state changed: resource moved; state="moved"; refs: b67f0ab0259b4575ab1ddf90ebfbde19
- **42.39s | G2** Entity state changed: resource moved; state="moved"; refs: e8f99ef61d4d42c6b65e8bd18c2f890d
- **42.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:848; refs: 5f5645e23280416685c02af7b08b0f5f
- **42.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:848; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3d740e7d87bb47ff8c82ba93f3a11d83
- **42.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:852; refs: db63d4f862ca4f2bb3d905abe21e9b23
- **42.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c6b0ec7582d548ee8376f2aed9f80352
- **42.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:856; state="active"; refs: 5d5cd960c41b47ec808e6f6358c5ae9a
- **42.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:856; refs: 6700c7be60014627827f16fd8f1de9f4
- **42.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:856; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 868baa0476534b43a8dab3bf907eb16b
- **42.94s | G2** Entity state changed: resource moved; state="moved"; refs: e6f321fdc76e4a8fa2988b6eddfb4693
- **42.94s | G2** Entity state changed: resource moved; state="moved"; refs: b7f9ac2e95d04578847caba913b44fd5
- **42.94s | G2** Entity state changed: resource moved; state="moved"; refs: daec16b6e2014788b07460a87bf8691f
- **43.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:860; refs: 0866e45494d14eb89a711b4ca4a16f24
- **43.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:860; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a8c4984463b54ac39c0110e6148c1cdc
- **43.20s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:864; refs: 9e396c1b9eca46a0928e03dbecdf93de
- **43.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:864; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 290fbb57b2034ab4aee629090110ec0d
- **43.23s | G2** Entity state changed: resource moved; state="moved"; refs: e1c09464aa0741e480426b8324ed864c
- **43.23s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 00863e53bfa048f3b061b74640888185
- **43.23s | G2** Entity state changed: resource missing; state="missing"; refs: 0d5d5693ca1643f9b79c0ddf5300b74f
- **43.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:868; refs: a750ab45ae4e41a195d8f8d216a56655
- **43.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:868; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 445f93d915364b2e8ce7c6c99364fd48
- **43.52s | G2** Entity state changed: resource moved; state="moved"; refs: 87fae395f0d244399fe3d07c4b4e37c4
- **43.52s | G2** Entity state changed: resource moved; state="moved"; refs: abbe4af789d84b019722f6607325f5d7
- **43.52s | G2** Entity state changed: resource moved; state="moved"; refs: 71e6e7f80fed4ea39460f58070544eb5
- **43.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:872; refs: 239d59bebc574349a3e68692547bab5b
- **43.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:872; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 6a5f19dd1ced418f81442057b3201761
- **43.80s | G2** Entity state changed: resource moved; state="moved"; refs: f45da1ae9f27459fa425276c11b7647d
- **43.80s | G2** Entity state changed: resource moved; state="moved"; refs: be4516421cc14588943dd18421c68cd3
- **43.80s | G2** Entity state changed: resource moved; state="moved"; refs: d60a3f56ee7d48d5809b4594a605662f
- **43.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:876; refs: 034058acfd164bb5b2f117d565e05ce2
- **43.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:876; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: f8c6838864734b73b20d4682503afb43
- **44.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:880; refs: e455122a6b2c46c9af548cba29cf609c
- **44.07s | G2** Entity state changed: resource moved; state="moved"; refs: 4f4dccc4535d4991871075b8d88bf390
- **44.07s | G2** Entity state changed: resource moved; state="moved"; refs: 0f54df49421e4a7fa1ac292ba16e21bb
- **44.07s | G2** Entity state changed: resource moved; state="moved"; refs: 3f72a8b8e5584139951b33879db8de8b
- **44.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:884; refs: 4da92380dddd4e829e18d920a6368bdc
- **44.34s | G2** Entity state changed: resource moved; state="moved"; refs: 875ef45a39cf420eab5d95d87476fe6f
- **44.34s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e5bc399943e343a7a6713081cf80802c
- **44.34s | G2** Entity state changed: resource moved; state="moved"; refs: 6561162af9054052a5bd6d5332cc10e1
- **44.34s | G2** Entity state changed: resource missing; state="missing"; refs: 5cd38b04b6884845b0b1d26c05517852
- **44.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:888; refs: e52b4e40885344418d0780f3286ff67c
- **44.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:892; repeated 2 times through 46.4s; refs: 5e1929d682f9415eaa5b78e857cd43db, 4d9d4497495c46da8c7be89bf44b4523
- **44.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:892; refs: 90a05124b30d4d408812048eb4323c61
- **44.63s | G2** Entity state changed: resource moved; state="moved"; refs: e68d9415712a483d8afde6e09cbc6d1f
- **44.63s | G2** Entity state changed: resource moved; state="moved"; refs: 64d8251e39784f1c906d1cde2124e400
- **44.63s | G2** Entity state changed: resource moved; state="moved"; refs: c43e9c9f3df04d328fae374993a20573
- **44.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:896; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 36 times through 51.8s; refs: 49b6517e49f44432941fbb8116f48ad6, 1126de77984a4ec590965eae525befa4, 4450171d32964363a56d846e8578f409, +33 trace refs
- **44.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:896; expected_effect="produce the documented effect of ArrowLeft"; refs: 917af7eb797645aea07b783c3260b0a2
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:896; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 50.2s; refs: 1015b435771f4a408e651c0cd3a54ed7, 63cd8f9dfe1a441a94712a819d71624a, df6aef7dae17473884536eba99638ddf, +25 trace refs
- **44.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:896; refs: 6f4c55afb07d4d7596beba5c481ec458
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: ef039c14042c4082abc43b18c3f46c5b
- **44.89s | G2** Entity state changed: resource moved; state="moved"; refs: 98db803c2e10452aa0feb49a51c8989f
- **44.89s | G2** Entity state changed: resource moved; state="moved"; refs: 0c0317ec41754db4bf1fc5302bbc5dc3
- **44.89s | G2** Entity state changed: resource moved; state="moved"; refs: 11ea35f088f24829af4d90916b3721af
- **45.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: aeaaa67ea01e45e8915cdb9b214ea810
- **45.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:900; refs: 2735d89fb40e4b41a90a33c64d8e57ae
- **45.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:900; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 4e360a1fdd7a47caa039296566f4b7b3
- **45.17s | G2** Entity state changed: resource moved; state="moved"; refs: dccd7b2f46ac4c688119e9f74450c81a
- **45.17s | G2** Entity state changed: resource moved; state="moved"; refs: 6f7380500c1b4f9480637f4a7d7faaf6
- **45.17s | G2** Entity state changed: resource moved; state="moved"; refs: 9b5cf7665d59458f921f5b6650267d60
- **45.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:904; expected_effect="produce the documented effect of ArrowRight"; repeated 13 times through 50.0s; refs: cd8dc0a33a6c456898804bd681991f73, b3a39e240b3c42ae97bd6660470ff194, eabfdc38fa444947b93f8b564435ee46, +10 trace refs
- **45.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:904; refs: dafa0f50deee437cbc5e0bd2f4ea2dbf
- **45.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:904; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: e8bdadcb5a654c7b93449866e85344e5
- **45.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:908; refs: 067ef39451614855b8758bf62a52ef15
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: f0e079911b8643f8bfce9469d670a60c
- **45.43s | G2** Entity state changed: resource moved; state="moved"; refs: 7eb675a7a1c246fb9fed02d1933c1c71
- **45.43s | G2** Entity state changed: resource moved; state="moved"; refs: af5ab7bf67b64cb08e141098c51a4449
- **45.43s | G2** Entity state changed: resource moved; state="moved"; refs: bace81f7a53842a1b5d619851a47b758
- **45.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:912; refs: 583d3c0208da47fdad85f55f903c16f5
- **45.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:912; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 920bd821367f480aa4d9a297e0d1f6cd
- **45.71s | G2** Entity state changed: resource moved; state="moved"; refs: bb82c99e55cf42b4861cfb96c14fe849
- **45.71s | G2** Entity state changed: resource moved; state="moved"; refs: f6f3800d21a54861bed56b8c8ba9b902
- **45.71s | G2** Entity state changed: resource moved; state="moved"; refs: 251cc51974ed42ce8a00503c8aba400b
- **45.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:916; refs: 6550391fef7346b28525ac377a3d47e1
- **45.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:916; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 17cba2371c8a473c96b637f87b227196
- **46.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:920; refs: 8d70c0c6f40e49cc918a9adc3d9f2cab
- **46.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:924; refs: 18097992329041ceb1e9e10b822dac59
- **46.30s | G2** Entity state changed: resource moved; state="moved"; refs: 83ff6e55b6584fbd8742f37467bede02
- **46.30s | G2** Entity state changed: resource moved; state="moved"; refs: ec9c64b95a504d1ab07b888dfce06034
- **46.30s | G2** Entity state changed: resource moved; state="moved"; refs: 9e28f493ec52497fa74e7ca9060b000c
- **46.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:928; refs: 6eeaf6f5dea54a93968eb9f74aa449d3
- **46.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:928; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: de61e3d3d71e4354bfbf9f1aeaba53fb
- **46.56s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 46.86480185505934s; refs: 349dccdb269d4695b15d81dcbdbc0ba0, 494de8bdbcdf4db19800a0dc2f28d127
- **46.56s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 9507c6eb9ca049f4931238bfa7d6ccb3
- **46.56s | G2** Entity state changed: resource missing; state="missing"; refs: 18766cc68ee54c72bf8b0b6132195f95
- **46.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:932; refs: 2784170f25234b80bb6f0d02fdb75de8
- **46.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:932; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 26cd2d9bc15c4f4e832176cf50235206
- **46.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:936; refs: 01173c3ec12542ffa15d97f2bcc57616
- **46.86s | G2** Entity state changed: resource moved; state="moved"; refs: d6d81ac946f442a9ac0a0395c370d7fd
- **46.86s | G2** Entity state changed: resource moved; state="moved"; refs: fe3ae268dd5a4783b243811f95f2c967
- **47.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:940; refs: ece5e38420034a398dc48bc7f91e1833
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: a3ae182957c849759c41635f863e9f44
- **47.13s | G2** Entity state changed: resource moved; state="moved"; refs: a857e0cd003849b2b1af5cfce2853ec2
- **47.13s | G2** Entity state changed: resource moved; state="moved"; refs: b263925003ce4958b517f8f996d19a34
- **47.13s | G2** Entity state changed: resource moved; state="moved"; refs: 48e87ce2dd584b408c5ab2604c32ee41
- **47.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:944; refs: ff06e87d493f43f9a0e1f8826915354d
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 3cee4582efd0489296871973c60533df
- **47.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:948; refs: b204a5de8fb24218a2ec9d39621da2ba
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: d180c50459a041d5bf0c3eea061a62b1
- **47.41s | G2** Entity state changed: resource moved; state="moved"; refs: 8d491e609a7a474dad197a0b93c6a979
- **47.41s | G2** Entity state changed: resource moved; state="moved"; refs: b208a563b6bf45fa8bce4cad886ca1a7
- **47.41s | G2** Entity state changed: resource moved; state="moved"; refs: 84d34c40f7b24f7899c85220384fdc40
- **47.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:952; refs: 9c27d460b6034fcba620845a798d060b
- **47.68s | G2** Entity state changed: resource moved; state="moved"; refs: 7a515662252b490a9ec5fb5a0a7640ad
- **47.68s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 4fa8ff3066a84d14b6436c4a858b7f61
- **47.68s | G2** Entity state changed: resource moved; state="moved"; refs: 9bdc34732c0f4d71b0e09e02d5d835cc
- **47.68s | G2** Entity state changed: resource missing; state="missing"; refs: 249ff6bcac0c4219a285d57d6eeff6b7
- **47.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:956; refs: bd3c204fdfdd41028b23d6aa12143a34
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 6e1579d763b84020bb37e7bc2f753f1e
- **47.95s | G2** Entity state changed: resource moved; state="moved"; refs: e961b6acb1d8414c917b74737479090a
- **47.95s | G2** Entity state changed: resource moved; state="moved"; refs: 29ec8815f85749a988a0d6694ffd92cf
- **47.95s | G2** Entity state changed: resource moved; state="moved"; refs: 13f330795a074eb49f43897fa37e1b31
- **48.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:960; refs: b8c28793b53e432495a2ab4f84aea0f1
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: e14316d6b87a48c4a19f75b6acbe57b2
- **48.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:964; refs: aa3d01343a5d4bfbbad2b7b309294981
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 6348893c8bfc41a9ba3f590bdcf49bbb
- **48.23s | G2** Entity state changed: resource moved; state="moved"; refs: 794919f49e454525b7946f09ff4293ff
- **48.23s | G2** Entity state changed: resource moved; state="moved"; refs: 2aac741cc77346fd8fcf593294bfe47f
- **48.23s | G2** Entity state changed: resource moved; state="moved"; refs: d6e8bf0902d543828cd8fdc566c36db3
- **48.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:968; refs: e54043fc659e43738a6587dab703fcb4
- **48.53s | G2** Entity state changed: resource moved; state="moved"; refs: 8a4ba7017b22423ba6c76ec55d92d972
- **48.53s | G2** Entity state changed: resource moved; state="moved"; refs: 4d675ae813fc41959bfad57100955981
- **48.53s | G2** Entity state changed: resource moved; state="moved"; refs: bf1a1321a4fe4a73994f3b630a4bfc79
- **48.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:972; refs: 98d6cea761004aaea3da367ff37efe66
- **48.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:972; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 750368ce24124ee493138d0391b40246
- **48.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:976; refs: d4ecf95a82a145d28991c5b88f8ebf37
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 1ee74e5d9b5a49e8ac39e36e136a88aa
- **48.81s | G2** Entity state changed: resource moved; state="moved"; refs: 4162c93c4c5c42d8b07b0e5b8bbb373a
- **48.81s | G2** Entity state changed: resource moved; state="moved"; refs: d9211a913b8042cabcf9847a8cfdd1ec
- **48.81s | G2** Entity state changed: resource moved; state="moved"; refs: 237dce5250bc4fceb54dbf00dd2a80d4
- **49.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:980; refs: d0e3cf236d224c82a9be4fd15e1f50e0
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: e4f9d65e7384436394220f1e99883219
- **49.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:984; refs: f07e83f28c6a42b397eeaa10c698f103
- **49.36s | G2** Entity state changed: resource moved; state="moved"; refs: 069c738355cc4183b8d157751a9563f0
- **49.36s | G2** Entity state changed: resource moved; state="moved"; refs: 514cd2d216f5462f876eb8c3dc50eca9
- **49.36s | G2** Entity state changed: resource moved; state="moved"; refs: f91a6081550e4715814f7697bdda9c62
- **49.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:988; refs: fda9c0efe01e468aa5794c93b082d1d4
- **49.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:988; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: a09bc1e783d649f1af0f8d85cd48b044
- **49.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:992; refs: d84ece4cce2a4feeafeda595cf826ddc
- **49.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:992; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 9361689e0d114606850df2d0e16b5fb5
- **49.64s | G2** Entity state changed: resource moved; state="moved"; refs: b245ea52713b473494c20a8e7a8efc68
- **49.64s | G2** Entity state changed: resource moved; state="moved"; refs: bebce8ca90b8423cb60c6eaa1fad062d
- **49.64s | G2** Entity state changed: resource missing; state="missing"; refs: c8c383fc653249b8a6cb656f61302969
- **49.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:996; refs: 480768082a9344bf9bfb7d3f5095f8d0
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: a5357d6c6be7455e900ee8c861a1a93e
- **49.91s | G2** Entity state changed: resource moved; state="moved"; refs: beec73a10e804ac6883bbf1593f85531
- **49.91s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 50.20168767799623s; refs: d1b6833710614aa4b08801194b069f11, c36a1d43c6a6461da73becb85cef116a
- **49.91s | G2** Entity state changed: resource appeared; state="appeared"; refs: ff503e7791db416c82981a3833f3fe54
- **50.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1000; refs: 4cd127ca2daa4e768b9e508050398e7f
- **50.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1000; refs: f777d196114e42198b922c258d146b75
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 0928fd04235c4f9ca0332e3c31222611
- **50.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1004; expected_effect="produce the documented effect of ArrowRight"; repeated 10 times through 52.0s; refs: f66ba080c2334ee98b707e95a6373b23, 7d1edf5b0b6747049661e8620a053c44, 584082c638854f9d9ff0a56edb744e5c, +7 trace refs
- **50.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1004; refs: 4f19b78d64724c5cb66915845544aef2
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 2572b183ebcc4fea8fb1682bb9e5e2eb
- **50.20s | G2** Entity state changed: resource moved; state="moved"; refs: 486335c30c3f432797ef64d82e55f110
- **50.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:1008; state="success"; refs: b4e1726a9abc4aa49e946a6244fe68b0
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1008; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 7c06c329acb449a6968cf89fd7fb5741
- **50.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1008; refs: 2c208702b5794ccf998f11a5d0ad5a7c
- **50.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1008; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: aa161c2252714528abd007ca9600de5e
- **50.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 515e7934eadd48508e067ebeffc6ee00
- **50.60s | G2** Lifecycle success; obs=gga-1:blarglike:1012; state="success"; refs: b2edf8125030473889eed6dc64921d3a
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1012; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 51.4s; refs: d3a274fb147c4b63821063bc40391c2b, ecc895fbbb084d9f93bc6a0ae4b09b3c, 8be578a0541a49588a4801fe9034070a, +2 trace refs
- **50.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1012; refs: 31a3ec9b66ed44cb9e72603d3396d494
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a268389f37e24743bd02872e4b321b58
- **50.80s | G2** Lifecycle success; obs=gga-1:blarglike:1016; state="success"; refs: ceed9ab51ac6488db18e96192ef57cde
- **50.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1016; refs: 208b3d948077413ebb5db1c8c5d7631a
- **50.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1016; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d9ecfaa936ec48328be02da91ba851ca
- **51.00s | G2** Lifecycle success; obs=gga-1:blarglike:1020; state="success"; refs: dc8eabeb7f8d4b419724e2a05ee6f36f
- **51.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1020; refs: 2cac569f75e64f98a749e70d671601ba
- **51.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1020; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 61d09d30b6d44ea6b87fe7be2c89eb1d
- **51.20s | G2** Lifecycle success; obs=gga-1:blarglike:1024; state="success"; refs: 043789649ed143e882a18e2953e3ff7e
- **51.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1024; refs: 8cba205cbd6f4e4982cd985071627228
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 10ac7cf3fed24390986081ed49750b93
- **51.40s | G2** Lifecycle success; obs=gga-1:blarglike:1028; state="success"; refs: 59ea419d1c9a40a3b744eabdc9714ebd
- **51.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1028; refs: fcac2c8fa6e9428a9e7ae70db0dc5839
- **51.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1028; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1ffbb3df32554c3ba9db895eb019c244
- **51.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1032; state="uncertain"; refs: a115e5bfef57411daf63da70d86fd77c
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1032; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 51.8s; refs: 66b4a02968a34feba0d01324f2020f36, dbe03818b9c04e82867434deccbc9685
- **51.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1032; refs: 00b46308e58e4633be85668500a37bc3
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0b35a47ec8024cbe9f2187651a74e7ee
- **51.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: b8b9f5a0943f4f9f92d140bfd389cf3b
- **51.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1036; state="uncertain"; refs: c76a7a1c169648fa9cfe358721b4e514
- **51.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1036; refs: 29fb954fb50543c49b66f2f68fbe16d1
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ff86086493a247428c6e1264207986e4
- **52.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1040; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: da8f6a40f4ff49a49440390329465a29
- **52.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1040; state="uncertain"; refs: 6becf05704844ad4877d5f1b7a8c60d8
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1040; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 15 times through 54.8s; refs: dc42750a44574461a5c878a25fa0ac09, 47f8b3f171d74eb9aeabe90ee1c48cee, 7d3c4a96a9124d1d83ced1cfe6f9fd8c, +12 trace refs
- **52.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1040; refs: 62f7fae46660423cb6901a64c166479c
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d53cfbcbb0fe455ab160639b1a565c4c
- **52.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 13f685cf391241bc89679fc9161a6f97
- **52.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1044; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 52.4s; refs: 9bc7332111c9458695a3e21309604a51, 07e3fa699427428caa42e8c6254d624b
- **52.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1044; expected_effect="produce the documented effect of ArrowUp"; repeated 15 times through 55.0s; refs: 5726a52e5f074fc280c58fddd0e9ea2c, 37e38de1374745ee88514b8b52c4ac4f, 311271cdb0bb42aa92430cc7db44cb12, +12 trace refs
- **52.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1044; state="uncertain"; refs: bbe2194476574d3dbc0022f7ed4e9136
- **52.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1044; refs: a93b0d13c8fa459d8b8fdeeffc86ab36
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 8d1ab803f0dc47bc8c0944c5fd5b90e9
- **52.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1048; state="uncertain"; refs: fc5bc3c9596e40b8b42918af39cb74b7
- **52.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1048; refs: fb4a9955067743b38d6c5d6c05d477fe
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 141c84739db447d9a6cba99fbf6baa6c
- **52.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1052; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 52.8s; refs: e146a50f5d3945f9bd91d8ebcee25c8f, 47cc31ecd1084876a190d12d2de141b8
- **52.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1052; state="uncertain"; refs: aa10f560684449c6b1c528417bfa96d2
- **52.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1052; refs: 05fcb5b94f8449d3917c9eb340444c54
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d22921ec281d42aeb51295a281cd80f2
- **52.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1056; state="uncertain"; repeated 11 times through 54.8s; refs: 32fb08598dfb4d8fb114e504532d3fb2, 7d900ae1b09c4952aea08f6ed92f6f00, eaff4027590846efbb1ee772a2300847, +8 trace refs
- **52.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1056; refs: 527b12aeedc54797a1506a750032afd1
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f9540f44c1e7460a91f56edcdd2135fe
- **53.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1060; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: f6faf311a6b8487582caa3a4e7f827cf
- **53.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1060; refs: da581c84f7f74e6ca64046d2b2ab399c
- **53.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1064; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 9 times through 54.8s; refs: 5a8dff0319764a649cb34f9e022489a1, ea203da278634fa283164e42eedadbdd, 15a66e1f02a648d989e1952c73d677cc, +6 trace refs
- **53.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1064; refs: 1b0e4cefe6174685a5cab393a598480b
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1ef192cb95de4938b3c95af14f492d2d
- **53.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1068; refs: f8c0e2e866a54bf580b1253428fbed9c
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1889fa55a67344d087648bbff1e37903
- **53.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1072; refs: 7338b1fd77bb48988866b44e8ed770ac
- **53.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1076; refs: b0ee63f54db64b71b6b7d1a79c6cdb56
- **53.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1076; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 723426ae712842cb8a6e2e7a9d3e37fd
- **54.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1080; refs: 7af662ef9daa4820a6137e959b3848dc
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1e069d9ee2074d4f9ddc3f44b2541d27
- **54.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1084; refs: a5e50b8208494cb19e41a471715141c5
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4fd88a8a9f29491fb08846f077ec70c9
- **54.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1088; refs: ad5e62ea4dd4480e8b9bc7e504a95833
- **54.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1088; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1dcb7074fbd245278a4c5f7b62426777
- **54.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1092; refs: 88313f0c78ca41f3a7653a7f8f2eb108
- **54.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1092; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3fb3695d055144f7b6c5dbf03cfeb214
- **54.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1096; refs: 8dab15a8b6e24a75baf39e2f58d3515b
- **54.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1096; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8246f2e83fef4c27970c7b29e3a4c5fc
- **55.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1100; reason="lifecycle_state_not_applicable:uncertain"; refs: 926af3824a5d4819baffea847f5744a4
- **55.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1100; reason="lifecycle_state_not_applicable:uncertain"; refs: 9c24d9b3e12a4e5097f843cf54381796
- **55.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1100; reason="lifecycle_state_not_applicable:uncertain"; refs: aeab8da9a0ea4e70b9c4ceea2510f2cf
- **55.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1100; reason="lifecycle_state_not_applicable:uncertain"; refs: af34cd7fd7a847e282a84f6745b4eb77
- **55.00s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1100; reason="lifecycle_state_not_applicable:uncertain"; refs: b0f12f8bae954e6e9625a2854b38a426
- **55.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1100; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 24 times through 59.8s; refs: 0771d14b63dd43fbbd9bfe25c3ca41a6, ec33dec6b7084224af98eea16a238c35, c7ee9bea3e594575b77495c1aa2b663a, +21 trace refs
- **55.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1100; state="active"; refs: fbc5347b7917429b8b43678644c0b924
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1100; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 59.8s; refs: 089df365c29f4f7784740c6bd80809c5, ae2591faad6c4e91ab98ebe874035179, 346954b9207b4c3bb327f4171a448ef3, +21 trace refs
- **55.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1100; refs: 441cc803725e46b48756aa011989061d
- **55.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 9356c049b715463085a6b4c3964f3134
- **55.40s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1108; reason="alternative_visual_anchor_missing"; refs: 83128119150545cca3499acc45fe0e0f
- **55.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1108; reason="alternative_visual_anchor_missing"; refs: 6c49ea9c5fdf44e1a6c8506fd2c91e74
- **55.40s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1108; reason="alternative_visual_anchor_missing"; refs: 5e0b85e6c4bf4aacbdaf80689270e889
- **55.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1108; reason="alternative_visual_anchor_missing"; refs: 4faab57387e6496ba48325d8c1525165
- **55.40s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1108; reason="lifecycle_state_not_applicable:active"; refs: 2730608b68f743f8a466b744ce5c8b45
- **55.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1108; refs: f2306f4fda01430b9794649b5b74d36c
- **55.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1108; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ff17a50962144895bba0b8cf9003aa04
- **55.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1112; expected_effect="produce the documented effect of ArrowDown"; repeated 11 times through 59.6s; refs: 2e9a6576caca4e2f983b09f71ae06284, 9a1caae1ea31434195794ef11f0d1ee2, 03c2824c11944f1a83e48beaec5f3e0a, +8 trace refs
- **55.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1112; refs: 85384033b14f4d66bc325335338f9279
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 4d926bd182df40338081a22fcec4ccc9
- **55.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1116; refs: b042e12a02d54e6191b4aaa304a5cd84
- **56.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1120; refs: 705ddd0561204e5b849ee61e59784461
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: ba2d027af72b418b894575db0b1a567d
- **56.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1124; refs: 052b0548601a432f8c01e7fe167f67fa
- **56.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1128; refs: c8710c12a82d42768d2da69e897c4584
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: e98cc186d22942e799281c99207ddc34
- **56.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1132; refs: 4c19541a1f2e4087953209e3fc8c09f1
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: a293a1a347004f24bb929dfd4affa032
- **56.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1136; refs: 2b5284a2130648e1a1f9f48df340aa24
- **56.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1136; refs: e30761ef8ab545168e12834070d99d11
- **56.85s | G2** Entity state changed: resource moved; state="moved"; refs: 5354fca33f424096824c02b51bd1c72a
- **56.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8f81b61318a546e6b227bc2d5bee5027
- **56.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: 45a1917f987d4221b291acd923e2724e
- **56.85s | G2** Entity state changed: resource missing; state="missing"; refs: 649189dbde014dccb6e67d50d90b3a8b
- **56.85s | G2** Entity state changed: resource missing; state="missing"; refs: 193ab45e45f64561879ff208bb164e98
- **57.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1140; refs: def6fc69621f487c80e77602fb455c61
- **57.15s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: d267abb172d54df1ab28da27cdadce17
- **57.15s | G2** Entity state changed: resource moved; state="moved"; refs: 6dfb6941a76a47cf882bd5a0780bde52
- **57.15s | G2** Entity state changed: resource moved; state="moved"; refs: 3947bd4566514e5e94c4039d250a3d0f
- **57.15s | G2** Entity state changed: resource missing; state="missing"; refs: f3c4c90ae92d4a9a822af0f3ec5c1930
- **57.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1144; refs: dcb751ab516f48188f78ee3e1734242c
- **57.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1144; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: b282141cb0484698abb5de2a84a1b62b
- **57.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1148; refs: f2d8a395f6794509aa930259024000b8
- **57.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1148; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 2a2abe65763b4bf2837d2c440e2131f5
- **57.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1152; refs: 4049cd6466fb428199bdb94a733a6638
- **57.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1152; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 59abd81adc9946e796086e5cc1bc2fb3
- **57.71s | G2** Entity state changed: resource moved; state="moved"; refs: e8722ad804a1441fa66b3b38d643e6a3
- **57.71s | G2** Entity state changed: resource moved; state="moved"; refs: f8a256e2e9d4441083d31f009539a483
- **57.71s | G2** Entity state changed: resource moved; state="moved"; refs: f684da09762d406886dbef83a2a54135
- **57.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1156; refs: 1910348f8f4b4be083d113304882cc4d
- **57.99s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e695b58b108c4f8fbedd858df405b9a6
- **57.99s | G2** Entity state changed: resource appeared; state="appeared"; refs: f7efdb79d3d049ada37dc6d484d54b06
- **57.99s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 58.26037069398444s; refs: 3197bbb63e4d428aadf441fb6c39a6a2, ce139f0ad7a94e4691fcc64d3bddaeef
- **57.99s | G2** Entity state changed: resource missing; state="missing"; refs: 19ab4bea74b64101a1a0b702f67ada83
- **57.99s | G2** Entity state changed: resource missing; state="missing"; refs: 3068aa5c43384efea79db45e3e0a3c2e
- **58.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1160; refs: 7dd66cf19876411c8c18236e50207eba
- **58.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1164; refs: 0bdd4d93816d4e25b6e30f93ce90f9e3
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: dbcb26320d78416db75762aa1703c05e
- **58.26s | G2** Entity state changed: resource moved; state="moved"; refs: 93129912d30e4907bb8fc05a9eee7fa5
- **58.26s | G2** Entity state changed: resource moved; state="moved"; refs: dfae02198dd443b694c0b65ae1abc1fc
- **58.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1168; refs: ea51762537c84f66a6c586c6785168af
- **58.56s | G2** Entity state changed: resource moved; state="moved"; refs: 4c687867d08c4193b441570af7b36aa3
- **58.56s | G2** Entity state changed: resource moved; state="moved"; refs: 0123ee1c739e488dbb476504b23165dc
- **58.56s | G2** Entity state changed: resource moved; state="moved"; refs: a559c42910094671889bdeceb667c5e1
- **58.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1172; refs: 6981874359cc46af9ef8cf52b48cba74
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 8dc91b44cd2e474ea5ab7b9d4bc39684
- **58.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1176; refs: 004d09c90ea94c7bb275aa7b12bbda59
- **58.83s | G2** Entity state changed: resource moved; state="moved"; refs: 796127e39b5b4ea5ae06ce4f90690eb5
- **58.83s | G2** Entity state changed: resource moved; state="moved"; refs: 2b54594509314518bbe37b87ce6b555d
- **58.83s | G2** Entity state changed: resource missing; state="missing"; refs: 023d8fdabb0e4cdea191fac0540445eb
- **59.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1180; refs: 0a7953b8a5704d159c38b3516633bb3e
- **59.12s | G2** Entity state changed: resource moved; state="moved"; refs: f2685f106a1b41cea67a13e60742f70d
- **59.12s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 386cbba5d8434360812f4b8ca5a48280
- **59.12s | G2** Entity state changed: resource moved; state="moved"; refs: ce12e8b7a9b84241a19058604a49acb2
- **59.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1184; refs: 3a140373d1604537974bf52f841deaaa
- **59.40s | G2** Entity state changed: resource moved; state="moved"; refs: 87e33dbcdfd347bc874e391dd0d91e69
- **59.40s | G2** Entity state changed: resource moved; state="moved"; refs: e18cda7df12c46169ec448cf434e9678
- **59.40s | G2** Entity state changed: resource moved; state="moved"; refs: 09d267e81c0f4a89b0555fd55a59094f
- **59.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1188; refs: 5e52da8f622e414c8e6ed896ea589ed5
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: b9586fca32b5450bb72298548f25a667
- **59.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1192; refs: 23d750e7627548a7ada776c1b4698d27
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: cc24c831dc7c4111bc32a89ba71bd51e
- **59.68s | G2** Entity state changed: resource moved; state="moved"; refs: c559aaf6fe1143a98bdc75bf9baa6471
- **59.68s | G2** Entity state changed: resource moved; state="moved"; refs: dba537c5ac934b1f84b4f1cc65b3e95e
- **59.68s | G2** Entity state changed: resource moved; state="moved"; refs: c292737813e5441abd7db9cf04d87265
- **59.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1196; refs: 33c2368c178448b88acd4284419d98c7
- **59.96s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 1ebd970c0bba4a8da25f9d0ff8d9a8c8
- **59.96s | G2** Entity state changed: resource moved; state="moved"; refs: 38fc70a1b0924656846c098ba053c80b
- **59.96s | G2** Entity state changed: resource moved; state="moved"; refs: ad7db356e44f41e3bb2d51302ee90431
- **59.96s | G2** Entity state changed: resource missing; state="missing"; refs: bb155726495246f7965fc7bcaa92520e
- **60.25s | G2** Entity state changed: resource moved; state="moved"; refs: b7a59b1e437348409ecb743be8f8ebbf
- **60.25s | G2** Entity state changed: resource moved; state="moved"; refs: 1b8791f753c64f6994ec47de3b85d8b4
- **60.25s | G2** Entity state changed: resource moved; state="moved"; refs: e2f3416e7bba48bf9f0c7fba1f8a63c1
- **60.49s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 38f5adb9c82d4499b76e43fea752cbed
- **60.49s | G2** Entity state changed: resource moved; state="moved"; refs: 600cdd13fb2e45d982f90ea9e4373b43
- **60.49s | G2** Entity state changed: resource moved; state="moved"; refs: f2dcf464f97048e38f74ebcf4937caba
- **60.49s | G2** Entity state changed: resource missing; state="missing"; refs: 0f949e8644ed42358db3a302f9b9c32a
- **60.77s | G2** Entity state changed: resource moved; state="moved"; refs: b67312eaa0084bbdb9b61433df7cb32c
- **60.77s | G2** Entity state changed: resource moved; state="moved"; refs: 3feac1ae6fb54ba59f17e1f2cf4ccbf0
- **60.77s | G2** Entity state changed: resource moved; state="moved"; refs: 1ca7ee48b4924144ad59e3b97b5c28e1
- **61.05s | G2** Entity state changed: resource moved; state="moved"; refs: 1f197c430d294c64a6091bbe4b78e0be
- **61.05s | G2** Entity state changed: resource moved; state="moved"; refs: 4557731b7a4944969e82327639b0a03b
- **61.05s | G2** Entity state changed: resource moved; state="moved"; refs: 5739d1440e7c4b3fa202f92d1b6abf4a
- **61.33s | G2** Entity state changed: resource moved; state="moved"; refs: 27073bdc038d4e0085c5c23a519f3d2d
- **61.33s | G2** Entity state changed: resource moved; state="moved"; refs: f5563efda2494c1f9da32aca8cc6cbd0
- **61.33s | G2** Entity state changed: resource moved; state="moved"; refs: d477da25ce3e4458bba2d09c3c2980df
- **61.58s | G2** Entity state changed: resource moved; state="moved"; refs: 0b8ad6d365c945a0a9a5ec8a0f2f59e9
- **61.58s | G2** Entity state changed: resource moved; state="moved"; refs: 4d14ecfc3e6c427e839636fa508aec8b
- **61.58s | G2** Entity state changed: resource moved; state="moved"; refs: e6d4cedd487e4428a5f41498b0ab942d
- **61.87s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7d685fcee9db4c30945b6dea9365bf79
- **61.87s | G2** Entity state changed: resource moved; state="moved"; refs: 03938df2e3654179940e50a57aead339
- **61.87s | G2** Entity state changed: resource moved; state="moved"; refs: 28d653b5cc294696a9246e85b533a5b2
- **61.87s | G2** Entity state changed: resource missing; state="missing"; refs: 98039622e13a4eb38503e8919c24105c
- **62.17s | G2** Entity state changed: resource moved; state="moved"; refs: 0f04be8cb0f74b4eacc52ae5d220e408
- **62.17s | G2** Entity state changed: resource moved; state="moved"; refs: 636529982007482bb33b090586bc3f30
- **62.17s | G2** Entity state changed: resource moved; state="moved"; refs: 89dfae14009d488ba0f34871cac3ac1d
- **62.45s | G2** Entity state changed: resource moved; state="moved"; refs: e98e4392a613415894e810e871be1b5f
- **62.45s | G2** Entity state changed: resource moved; state="moved"; refs: 97c60388e1594df2a2ec314fd7fe18d3
- **62.45s | G2** Entity state changed: resource moved; state="moved"; refs: 17d35ad6c7954e93bc873703bad665c8
- **62.71s | G2** Entity state changed: resource moved; state="moved"; refs: 69ae7789afce485a8d739a58343f5d1e
- **62.71s | G2** Entity state changed: resource moved; state="moved"; refs: 1d3b55a8e98e4c9fb314373cd102d535
- **62.71s | G2** Entity state changed: resource moved; state="moved"; refs: 853e8100137f4ab1bb1ea152ebca6548
- **62.98s | G2** Entity state changed: resource moved; state="moved"; refs: 5651d0c8e4994ac7b9232fdbb0edf353
- **62.98s | G2** Entity state changed: resource moved; state="moved"; refs: 5ac4c149d2b24dd1a5055feb9d0daa44
- **62.98s | G2** Entity state changed: resource moved; state="moved"; refs: e840a94ad2924cc0827532723029a773
- **63.25s | G2** Entity state changed: resource moved; state="moved"; refs: e0355dc754de4c048376b54ab0637430
- **63.25s | G2** Entity state changed: resource moved; state="moved"; refs: 3b415b35b87d4fa8a7bd4c92559ed158
- **63.25s | G2** Entity state changed: resource moved; state="moved"; refs: c50835f4b6444e459102295bb930149c
- **63.81s | G2** Entity state changed: resource moved; state="moved"; refs: 9006d7f08a1442228e660207134ad082
- **63.81s | G2** Entity state changed: resource moved; state="moved"; refs: cff41761b7e447c9b0869e90d9efad06
- **63.81s | G2** Entity state changed: resource moved; state="moved"; refs: b77f1ef3fa9749d6a80cd56b82df2981
- **64.09s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 64.38071627705358s; refs: c5d8c0b76e1b4ac4845a2c5d5e0e7cd5, e991cfdb61eb409fa6f83935082d63e0
- **64.38s | G2** Entity state changed: resource moved; state="moved"; refs: b6b80de9f40f4e1fa0be0542a03db0a1
- **64.38s | G2** Entity state changed: resource moved; state="moved"; refs: 0cb584bbd96041d6b4a5a53e6047621c
- **64.67s | G2** Entity state changed: resource moved; state="moved"; refs: d7301b6c56ad43f785d11eb8b3d78080
- **64.67s | G2** Entity state changed: resource moved; state="moved"; repeated 3 times through 65.23214327404276s; refs: 797bf71af3ef48819b14051b56e21a7c, 2180a760b4b1445da58b20256f318421, 5dc7757d31d849a6932437209f81346d
- **64.67s | G2** Entity state changed: resource missing; state="missing"; refs: 69295d4e144b40e287ab5532a3d3da45
- **64.95s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 4075defb2eae4d1d80a7895d5fc9734a
- **64.95s | G2** Entity state changed: resource missing; state="missing"; refs: 0b8924c77d9e410ba27cb480178536fd
- **65.23s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 6a74f1a25b2943fcb8bcb9e280c15f35
- **65.23s | G2** Entity state changed: resource moved; state="moved"; refs: 46440ee9a2a24c8fbaeb74136416f8a2
- **65.52s | G2** Entity state changed: resource moved; state="moved"; refs: e7a17060a55d4403b0d2ddd40005b1a3
- **65.52s | G2** Entity state changed: resource moved; state="moved"; refs: c626e429b04847d289acf850675fd5bb
- **65.52s | G2** Entity state changed: resource moved; state="moved"; refs: 3ed9071c00894a77a6e678a3115be668
- **65.78s | G2** Entity state changed: resource moved; state="moved"; refs: c8c3cb8578dc45c4aaf2a582cbadc7aa
- **65.78s | G2** Entity state changed: resource moved; state="moved"; refs: c4869d0aae1645df8738807bf7015f07
- **65.78s | G2** Entity state changed: resource missing; state="missing"; refs: 6f1ab6714dca4f7fbecb53a784ccacaf
- **66.07s | G2** Entity state changed: resource moved; state="moved"; refs: 5bc9700282cd4cb291457c65f418ba92
- **66.07s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a111d3d42ff44c44a4674ebe74ca3b45
- **66.07s | G2** Entity state changed: resource moved; state="moved"; refs: 07e871c81820439fa245f8eab8efe45f
- **66.34s | G2** Entity state changed: resource moved; state="moved"; refs: 31bc648be86e47ecaeb9c90f20941eda
- **66.34s | G2** Entity state changed: resource moved; state="moved"; refs: daec9967cb954a8886d296e45439c5f5
- **66.34s | G2** Entity state changed: resource missing; state="missing"; refs: e7076296221649aa94c9d1f32e1f028b
- **73.27s | G2** Entity state changed: resource moved; state="moved"; refs: 1c34ccdaaeee48c58d8f17f30b3068cb
- **73.27s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 3e1dee7e7156425d96fc5ab087700c37
- **73.27s | G2** Entity state changed: resource moved; state="moved"; refs: 9ee31add024c46ec96521b413a026172
- **73.83s | G2** Entity state changed: resource moved; state="moved"; refs: 2f459ed02e0c4491a70900d371bb646c
- **73.83s | G2** Entity state changed: resource moved; state="moved"; refs: e1c4174e684e4744af09c54f6c911e5c
- **73.83s | G2** Entity state changed: resource moved; state="moved"; refs: 6367acfe03994e0bb8b15e75416434af
- **74.13s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 74.41563117608894s; refs: e54ce111c9484e33bda2a3ce16d10ba2, 3442d51f332d4b7c84097c6440982861
- **74.42s | G2** Entity state changed: resource moved; state="moved"; refs: f8ce4c0129334eed9ac5b1fe43edc6e1
- **74.42s | G2** Entity state changed: resource moved; state="moved"; refs: 7a22d27d6b3249148f687395a76c4936
- **74.70s | G2** Entity state changed: resource moved; state="moved"; refs: f76af630fe0c44d7b52d4273d43cddcf
- **74.70s | G2** Entity state changed: resource moved; state="moved"; refs: 2862977b2fc84bb8b35023fa4d5d9d20
- **74.70s | G2** Entity state changed: resource moved; state="moved"; refs: 30f408aaf1cf495eb7173195ea5ee88e
- **74.98s | G2** Entity state changed: resource moved; state="moved"; refs: 568937f77d53416b8cc26edcc4cc25c6
- **74.98s | G2** Entity state changed: resource moved; state="moved"; refs: 6c6dc5e4e21f485fbbf560d17ab8cca8
- **74.98s | G2** Entity state changed: resource moved; state="moved"; refs: b4c93eb45228427391eea969fb560336
- **75.54s | G2** Entity state changed: resource moved; state="moved"; refs: 73a5e6f05db6458f9d2d26a7caaae000
- **75.54s | G2** Entity state changed: resource moved; state="moved"; refs: 5222ebfb51494100955c7d77be24d484
- **75.54s | G2** Entity state changed: resource missing; state="missing"; refs: 11ebe2a08f134246952b937a16a067ff
- **75.83s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 39dff24363b643669f72a28b001cedb0
- **76.12s | G2** Entity state changed: resource moved; state="moved"; refs: f3eb367d028d4c6a9a13a2f5f64b9c3e
- **76.12s | G2** Entity state changed: resource moved; state="moved"; refs: 30995d7c31b14d6da40b410ae961e006
- **76.12s | G2** Entity state changed: resource moved; state="moved"; refs: 9a0fe6026eab4a3092f9974d9df5da80
- **76.42s | G2** Entity state changed: resource moved; state="moved"; refs: 2a3dce1903724e55ad145cf6d43fed8e
- **76.42s | G2** Entity state changed: resource moved; state="moved"; refs: 53f6a7bb2ce7401b89de289686b9c9a2
- **76.42s | G2** Entity state changed: resource moved; state="moved"; refs: 7d57d9bf877e477985b8d7e06b3ca98c
- **76.69s | G2** Entity state changed: resource moved; state="moved"; refs: c706962a45b64da085fec298ca761cd0
- **76.69s | G2** Entity state changed: resource moved; state="moved"; refs: e68eb42fce89490996782ef84d0d05cb
- **76.69s | G2** Entity state changed: resource moved; state="moved"; refs: 8ea64b7fa9214ee4926b8dbbc46a741e
- **76.98s | G2** Entity state changed: resource moved; state="moved"; refs: af3ed12dede041daace636bf0677a9d2
- **76.98s | G2** Entity state changed: resource moved; state="moved"; refs: 1e6f9bb213b64ce08b61e4156ae7c852
- **76.98s | G2** Entity state changed: resource moved; state="moved"; refs: f724d2100caa4930a5929a518869f3ed
- **77.26s | G2** Entity state changed: resource moved; state="moved"; refs: 167de0e0d02649ad85b579168c8692af
- **77.26s | G2** Entity state changed: resource moved; state="moved"; refs: c823edb20e7e4c6c9ce0aec358dff119
- **77.26s | G2** Entity state changed: resource moved; state="moved"; refs: 64e1e0910b974e52a5d0914124d59dc4
- **77.55s | G2** Entity state changed: resource moved; state="moved"; refs: 47e1bf8efcd44780a303cb629a833ae9
- **77.55s | G2** Entity state changed: resource moved; state="moved"; refs: 45f128f467014c2dbd93b8ed95130b51
- **77.55s | G2** Entity state changed: resource moved; state="moved"; refs: ec9c44d34b15443b871d18ab15b2ce16
- **77.83s | G2** Entity state changed: resource moved; state="moved"; refs: 04cce54844734349b5967b0d55cb5dc0
- **77.83s | G2** Entity state changed: resource moved; state="moved"; refs: b57453cdf2a94ab2a9549ca8431e8d6d
- **77.83s | G2** Entity state changed: resource moved; state="moved"; refs: 866b05caf2d1443193a3a8cf2c30be0d
- **78.12s | G2** Entity state changed: resource moved; state="moved"; refs: 04c993e3c5524fd397fdad1171726a4a
- **78.12s | G2** Entity state changed: resource moved; state="moved"; refs: 3e9c97b1479b424eb261fca81a2470b3
- **78.12s | G2** Entity state changed: resource moved; state="moved"; refs: 2b83e7ee46d34440be793761fe66956e
- **78.40s | G2** Entity state changed: resource moved; state="moved"; refs: b058365060074ed8a8b2e15075f822cf
- **78.40s | G2** Entity state changed: resource moved; state="moved"; refs: bcfec2e0c1c54a119b423c4a8fc285b1
- **78.40s | G2** Entity state changed: resource moved; state="moved"; refs: fd833adaea3e4f8a9e80a91b5eb18d47
- **78.96s | G2** Entity state changed: resource moved; state="moved"; refs: dbe451935ca247c5a4074f96e3765672
- **78.96s | G2** Entity state changed: resource moved; state="moved"; refs: be76afe026174d1188f38734783d5dbf
- **78.96s | G2** Entity state changed: resource moved; state="moved"; refs: 675922ac56a74906860f803fd67c3c4b
- **79.24s | G2** Entity state changed: resource missing; state="missing"; refs: 80cd2734bf0e4d578ff636157bb6b82f
- **79.53s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 883c407eb6b947d9bb8eee882959472d
- **79.53s | G2** Entity state changed: resource moved; state="moved"; refs: 2894df7ab9624d08913e001c1e63e844
- **79.53s | G2** Entity state changed: resource moved; state="moved"; refs: 865d427825474f5d88835fea796ea9ab
- **80.48s | G4** Inputs released during interruption; refs: 14b7925e11f54d4794b9fecca096a24f

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 1 | 0 | 0 | 0 | 1 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | unclear | inconclusive | 0.32 | unresolved | `da8f6a40f4ff49a49440390329465a29` / `gga-1:blarglike:1040` | The pre-action frame is mostly black and does not show a clear player position; the post-action frame shows a scattered playfield without a legible player or unambiguous movement outcome. | cpu.action_selection da8f6a40f4ff49a49440390329465a29; observation gga-1:blarglike:1040, input.dispatched 13f685cf391241bc89679fc9161a6f97; execution ca48213362f54865889e0fdea3c5db20, action.execution_feedback 0de1cccda548472982c03f7fdbbe6d88; observation gga-1:blarglike:1044, data/experiments/V10.2.42/20261209_0622/episodes/20261209_0622_r01_01_blarglike_blarglike/screenshots/frame-000001040.jpg, data/experiments/V10.2.42/20261209_0622/episodes/20261209_0622_r01_01_blarglike_blarglike/screenshots/frame-000001044.jpg, episodes/20261209_0622_r01_01_blarglike_blarglike/screenshots/frame-000001040.jpg, episodes/20261209_0622_r01_01_blarglike_blarglike/screenshots/frame-000001044.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `46.502s`; investigation duration this resume: `295.854s`; cumulative investigation duration: `295.854s`; per-issue limit: `200s`; new calls: `3`; recorded calls: `3`; reused results: `0`; remaining budget: `1323.339s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-PLAYER-IDENTITY | complete | complete | 129.369 | 200.0 |  |
| V887-01 | incomplete | incomplete | 85.716 | 200.0 |  |
| V10-VISUAL-ASSESSMENT | incomplete | incomplete | 80.769 | 200.0 |  |

Codex reported 3 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


