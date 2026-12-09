# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.46", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 94.31261499412358, "source_observations_complete": true, "updates": 295}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `486c0feb237c4955bc8731efbd95cf83` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bf65d8c3af734820a5215b500453ec0d` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `112750dc522a4af28d336199cac4ddbf` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `90a09fbe51d642bdb8ccbd84564a1fb8` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1be0c82179044ab8bab4e458788255f7` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fbadfbbbf8744f74819f4544656325fb` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0da11e8bb82f4ad79a821f2558980e95` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0e6ed2231b4e44ddb83bf989a39f2688` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7778634a79be49e6a4f9ea869e8949e3` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9746004bdca24dd298466e0b8005f6bf` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `098fdeaa210c4aa8b622f04dc0081cc8` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7b13e467226d4130876896691b5b5bb9` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 93, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 98, "motion_identity_observations": 97, "physical_input_events": 282, "semantic_identity_observations": 98, "spatial_updates": 295}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7a00adfab49f4760834e20552f8d611f` at `31.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1bcf167fb9df4873ab7b92b996e12230` at `31.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `464fc3f838ee44c9a19e875c3fdb0558` at `31.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1a5cf369837f4181997bf48bfa637854` at `32.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `95e9d2d6b84049148816166154b1e1c7` at `32.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ebf41190038c40f5bb44b1775c1fc78f` at `32.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ec48ce4b4012493e9e3878c026e171a9` at `32.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b7b90f3391e1434fa417d75cda9b5308` at `33.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1578ac4387b2420a98cfb7ca1c36f9bc` at `33.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `80eef001da3e48fabb79cf99b7ff4bd6` at `33.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3fa87adc226f49628232e6e71cdab8d4` at `33.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e74787cbe8fb4326810a168330253ed2` at `34.0s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261209_0706_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.45"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6162, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 3, "samples": [6.432364366948605, 29.204574895091355, 33.72929362603463]}, "macro_acceptance_attempts": 0, "macro_compilation_attempts": 0, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 4, "rejection_reasons": {"expired": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3248, "prompt_tokens": 64882, "total_tokens": 68130}}, "bytes_written": 22203443, "dropped": 0, "dropped_essential": 0, "events": 6100, "finalized": true, "flush_complete": true, "flush_duration_s": 7.877801544964314e-05, "instrumentation_overhead_s": 1.4815560881979764, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 26, "saturation": 0, "serialization_s": 0.21760772250127047, "total_instrumentation_overhead_s": 1.4815560881979764, "trace_bytes": 22203443, "trace_writer": {"bytes_written": 22203443, "dropped": 0, "dropped_essential": 0, "events": 6100, "flush_complete": true, "flush_duration_s": 7.877801544964314e-05, "instrumentation_overhead_s": 1.4815560881979764, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 26, "saturation": 0, "serialization_s": 0.21760772250127047, "total_instrumentation_overhead_s": 1.4815560881979764, "trace_bytes": 22203443, "write_errors": 0, "writer_busy_s": 1.2885703667998314, "writer_terminated": true, "written": 6100}, "write_errors": 0, "writer_busy_s": 1.2885703667998314, "writer_terminated": true, "written": 6100}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.075364, "p95_s": 0.0857, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 295, "mean_s": 0.014944913764721004, "p95_s": 0.018734168959781528, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.111254, "p95_s": 0.1249, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 1, "trace_errors": 1}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c879e61cc52a426ba505f1bb436fc5a5` at `30.2s`.

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure or response parsing failure occurred during gameplay.
Value: `{"completed_requests": 3, "failed_requests": 1, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 4}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e37966698b484f2182b78e0268bbd710` at `80.46892337803729s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.3212462730007246 s; successful requests 296/296; stage samples 1180.
Value: `{"recommendation_age_s": {"count": 292, "mean": 0.2909158991939988, "p95": 0.3212462730007246}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 292, "mean": 0.2909158991939988, "p95": 0.3212462730007246}, "inference_s": {"count": 296, "mean": 0.08192527029117432, "p95": 0.13858976494520903}, "preprocessing_s": {"count": 296, "mean": 0.03177649690848272, "p95": 0.07590803795028478}, "queue_s": {"count": 296, "mean": 0.03583104060561635, "p95": 0.08202341594733298}}, "submitted": 296, "successful": 296}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 1, "cpu_agreement": 1, "dispatched": 4, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 292, "selected": 2, "visual_view_counts": {}}`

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
Value: `{"blarglike": {"decision_count": 295, "lifecycle_samples": 295, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 249, "completed_programs": 8, "completed_without_physical_dispatch": 0, "cpu_opportunities": 295, "cpu_suppressed_by_lifecycle": 30, "dispatched_actions": 262, "effective_actions": 251, "physical_inputs": 282, "selected_action_decisions": 263, "selected_decisions": 295}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 8, "interrupted": 2, "started": 20}, "terminal_executions": 8}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 29.204575, "p95_s": 33.729294}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 6.775092866038904}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.32659932659932656, "lifecycle_s": 59.4, "observed_s": 19.4}}`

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
Value: `{"gga-1:blarglike": 6.775092866038904}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261209_0706_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 6.504672624054365, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.014134475961327553, "provisional_before_first_decision": true, "request_id": "a9a264ba81a54c149fb688ac4585a787", "stage_timings_s": {"commit_s": 0.056233934010379016, "eligible_wait_s": 0.0009634909220039845, "inference_s": 6.432364, "request_preparation_s": 0.0002630740636959672, "route_to_request_created_s": 0.0007118480280041695, "scheduling_s": 0.01273471605964005, "validation_s": 0.000489410012960434}, "validated_objective_delay_s": 6.503115728031844}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 89, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261209_0706_r01_01_blarglike_blarglike", "guidance_event_id": "ac37a4e172b045bfa2caedabae5b3ddd", "guidance_request_id": "a9a264ba81a54c149fb688ac4585a787", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0706_r01_01_blarglike_blarglike", "guidance_event_id": "052bdbf88cba4e098146b8e82e404233", "guidance_request_id": "a9a264ba81a54c149fb688ac4585a787", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0706_r01_01_blarglike_blarglike", "guidance_event_id": "a820abaa0da34302af2e85c8baf8e54f", "guidance_request_id": "a9a264ba81a54c149fb688ac4585a787", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0706_r01_01_blarglike_blarglike", "guidance_event_id": "2f9235780f5d4dedab0b650e2d990c70", "guidance_request_id": "a9a264ba81a54c149fb688ac4585a787", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0706_r01_01_blarglike_blarglike", "guidance_event_id": "1de8253ec09f4ecbadc09aab6bb8cb97", "guidance_request_id": "a9a264ba81a54c149fb688ac4585a787", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ac37a4e172b045bfa2caedabae5b3ddd` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `052bdbf88cba4e098146b8e82e404233` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a820abaa0da34302af2e85c8baf8e54f` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2f9235780f5d4dedab0b650e2d990c70` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1de8253ec09f4ecbadc09aab6bb8cb97` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `be5fb0fa1fa442b0863d6a05e594638b` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `086059301b9a4db28a11c4b5c2784578` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f5d022169162457899071eea93065ea6` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2d9eb800cf5e4b50b0b3ccbe77b0bfad` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9b9f782f845e4be982457a53a11c742b` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d8341294d657403e9b64273d20f84c1a` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `91a7bcf857c149aa97f61deb4c1cfab1` at `7.6s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 79}`

### V82-03 — Indicator temporal consistency: FAIL
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 1, "reward_events": 33}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `99fc1cd01a5f4d71828e1f3e8a60e26a` at `56.8s`.

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 33, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 113}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 33, "pairs": 0, "reward_events": 1, "score_samples": 61, "uncertain_measurements": 32}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 311, "malformed": 0, "scene_transitions": 0, "trial_events": 311}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 296 | 220.706 | 0.009614661512927883 / 0.013321476988494396 | 296 / 0 | 265 / 30 | 0 | 0 | 265 / 0 | 255 | 0.23603663646158077 / 0.2629941860213876 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 296 (100.0%) |
| Tactical LLM | 296 | 220.706 | 0.11544034121608412 / 0.20590020902454853 | 296 / 0 | 2 / 290 | 13 | 0 | 1 / 1 | 4 | 0.24350142819457687 / 0.25236738193780184 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 292 (100.0%) |
| Strategic LLM | 4 | 2.983 | 23.122077666666666 / 33.729294 | 2 / 1 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 1 (25.0%) / 3 (75.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 242, "hybrid-cpu-explorer-async-vlm-v3": 13}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 296 | 0.009614661512927883 / 0.013321476988494396 | 296 / 0 | 265 / 30 | 265 / 0 | 255 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 296 (100.0%) |
| Tactical LLM | 296 | 0.11544034121608412 / 0.20590020902454853 | 296 / 0 | 2 / 290 | 1 / 1 | 4 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 292 (100.0%) |
| Strategic LLM | 4 | 23.122077666666666 / 33.729294 | 2 / 1 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (25.0%) | 3 (75.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/296 | 0.0% | no attributable action-effect or objective-progress evidence (296) |
| Tactical LLM | 0/292 | 0.0% | no attributable action-effect or objective-progress evidence (279); recommendation rejected without an execution outcome (13) |
| Strategic LLM | 1/4 | 25.0% | no accepted, applicable guidance influence record (2); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 148 / 1 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 147 | 148 / 1 | 150 | 110 | 0.0 | 0 |
| 60.0–80.46915786899626 | 0 | 0 / 1 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `9ebf0c3e9d8a4bd1bc65cdc8e08b9cae` |
| 1.2 | 0 | 0 | 0.0 | 0 | `ae071e7e548a468cbd6a735750f17fe0` |
| 2.2 | 1 | 1 | 0.0 | 1 | `aafa7f8725f748b2ae10bfedda2c88c9` |
| 3.2 | 1 | 1 | 0.0 | 0 | `3a8bdcb4e202428ea1495f3bb2c0ffd7` |
| 4.2 | 1 | 1 | 0.0 | 0 | `9a90ac6e5fb948e497e04e1925c8931e` |
| 5.2 | 1 | 1 | 0.0 | 0 | `c63cf85d2ac747c4a3baad4a81a0a769` |
| 6.2 | 1 | 1 | 0.0 | 0 | `3e910f08c3af40f6814ce42e12a7b62b` |
| 7.2 | 1 | 1 | 0.0 | 0 | `cc5b4185cf544ad9853689c5a64edcc1` |
| 8.2 | 1 | 1 | 0.0 | 0 | `327cbe5f3cca4d678b6476583af04f6e` |
| 9.2 | 1 | 1 | 0.0 | 0 | `64f754c07a3b47f4a67c97e6f14531bb` |
| 10.2 | 1 | 1 | 0.0 | 0 | `f05b911617e94287b5cb206df1b161e7` |
| 11.2 | 1 | 1 | 0.0 | 0 | `14b0f473161c46b3a749f43af6b268a2` |
| 12.2 | 1 | 1 | 0.0 | 0 | `4fcfdbe81f7e4e2393ba66795fd580c0` |
| 13.2 | 0 | 1 | 0.0 | -1 | `fa6c8f1d9b7142d6bbc2356ed52adea8` |
| 14.2 | 1 | 1 | 0.0 | 1 | `a1f1b92710c244e78defa3f1ebe80c6c` |
| 15.2 | 1 | 1 | 0.0 | 0 | `837872d196ea42a78770c251f9b8c8a9` |
| 16.2 | 1 | 1 | 0.0 | 0 | `b745a3a08d864f339286efa85f627347` |
| 17.2 | 1 | 1 | 0.0 | 0 | `ce12a615318b4da98e94091cbfddb3eb` |
| 18.2 | 1 | 1 | 0.0 | 0 | `f4362fb1fb9c48c9a92ada6a18a9d8d2` |
| 19.2 | 1 | 1 | 0.0 | 0 | `4c9561e6c51943c69e6327dd6e0a7123` |
| 20.2 | 1 | 1 | 0.0 | 0 | `5f93fdd904534c36a1b31f3138bfbeea` |
| 21.2 | 1 | 1 | 0.0 | 0 | `65b53c922d89494786d074d956781737` |
| 22.2 | 1 | 1 | 0.0 | 0 | `5de99eb87a7e42a18864146eaa7e42b2` |
| 23.2 | 1 | 1 | 0.0 | 0 | `18ec466ffd254decb595aca4241d1788` |
| 24.2 | 1 | 1 | 0.0 | 0 | `be289bb5f7f045f89766c27fb6a84306` |
| 25.2 | 0 | 1 | 0.0 | -1 | `f2fb5096dfb64b778fcf9c9f8c4ad344` |
| 26.2 | 1 | 1 | 0.0 | 1 | `cb57cf18f6354e8bbdec804d1f3405bc` |
| 27.2 | 1 | 1 | 0.0 | 0 | `7abd9dc1a97749f19d2d3711d11d0c6e` |
| 28.2 | 1 | 1 | 0.0 | 0 | `4300291d8fed434caac0136fe716117c` |
| 29.2 | 1 | 1 | 0.0 | 0 | `e82792dfa7584903b2e76508649a50bd` |
| 30.2 | 1 | 1 | 0.0 | 0 | `bada10a0de9f40c6a8002cce63f87857` |
| 31.4 | 1 | 1 | 0.0 | 0 | `b5a6baee56c7429193dc035b30f866cf` |
| 32.4 | 1 | 1 | 0.0 | 0 | `d7d9657072974192bd96bd19636ca224` |
| 33.4 | 1 | 1 | 0.0 | 0 | `5c09825e74a44bc29845f507a94e6608` |
| 34.4 | 1 | 1 | 0.0 | 0 | `9ea61fe20ddb4e5399cd26a62f7e5714` |
| 35.4 | 1 | 1 | 0.0 | 0 | `084e214690ac41c3bfba4c6bf2ce5075` |
| 36.4 | 1 | 1 | 0.0 | 0 | `d223540880144d8ea31d650506dfefa6` |
| 37.4 | 1 | 1 | 0.0 | 0 | `66a90c407cbb41ae8ca67137df48538b` |
| 38.4 | 0 | 1 | 0.0 | -1 | `a6fdbc5d43f0434e9ff086e6ffc6257a` |
| 39.4 | 0 | 1 | 0.0 | 0 | `bb207eb8d00846e3ae87f4b9fc0302df` |
| 40.4 | 1 | 1 | 0.0 | 1 | `31c5bdf91bb94ca0a843eec1b226c618` |
| 41.4 | 1 | 1 | 0.0 | 0 | `dc55212563ce44f99578fb6f887b69fa` |
| 42.4 | 1 | 1 | 0.0 | 0 | `55ea5ee51293436b9f12acbd44231465` |
| 43.4 | 1 | 1 | 0.0 | 0 | `97c963a80f0e4a598b072d07628f25a8` |
| 44.4 | 1 | 1 | 0.0 | 0 | `130626ac6b55437baf06623289488b7a` |
| 45.4 | 1 | 1 | 0.0 | 0 | `9cb464e37b1041a1a49516a84a0002d0` |
| 46.4 | 1 | 1 | 0.0 | 0 | `850942c3b1bf4e288e7c03d5699d261e` |
| 47.4 | 1 | 1 | 0.0 | 0 | `ff6c29885a1a46849fb71860d25c83d6` |
| 48.4 | 1 | 1 | 0.0 | 0 | `7b267a9e0d4140c3a33e14a98a93e6ba` |
| 49.4 | 1 | 1 | 0.0 | 0 | `dd8c406345f94d819d654f36035b3ea3` |
| 50.4 | 1 | 1 | 0.0 | 0 | `ee66e70f0f504c45a1898de9214a1088` |
| 51.4 | 1 | 1 | 0.0 | 0 | `b218c40bc5944b5489853c9ef9557ec6` |
| 52.4 | 0 | 1 | 0.0 | -1 | `1cb1ae40ce3f4e81bd9a8e8f392bc3f9` |
| 53.4 | 0 | 1 | 0.0 | 0 | `0d78d41c7bf846f9855141105954b60c` |
| 54.4 | 1 | 1 | 0.0 | 1 | `5487ef60af26464e98b35c3254eccd59` |
| 55.4 | 1 | 1 | 0.0 | 0 | `cef0002b064c494aa6b51599c995e18d` |
| 56.6 | 1 | 1 | 0.0 | 0 | `96832f5594d14b7fa616e00af273f2dd` |
| 57.6 | 1 | 1 | 0.0 | 0 | `5963545143b14784932f1a5f05d10e5a` |
| 58.6 | 1 | 1 | 0.0 | 0 | `1f8b7d981ffa4ba9aa493c6633a07328` |
| 59.6 | 1 | 1 | 0.0 | 0 | `913290cd28464c19840932e171690958` |
| 60.0 | 1 | 1 | 0.0 | 0 | `d56e39c1991b47edac4ec3a0a9fcd958` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | c5471d70c7cf40fa8111ed319baa8adf, 810cd037c8c34a22907e153122b2e38e, 225a619113784da5a43a601d8521a354, dd2199265316421181df084d4d664ab7, 9bd080d6204b4cb2b10c6175389dc678 / action:79f5e0b637a7b713, action:2ddac5e22c8f2383 | e1aca0aa12624c06bb5a2cbe9d6dc074, f92a3e4298b946389e42b68626df660f, 7e28668d2e9c4d109808a865558dbc4a, 5d0d28a7bddc4f6fa264f4060b2e20e6, 6ddff60b326a47e688fb348bfec7f44a, adba1705ee614e00ac035d43b86793a0, 594a06488269465789f1e0db53a904c6, 01a8ef0b39804227a100942b9965795e, a67547998c244f7db2aae242b7428c24 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `fe7eb04b09d9483b9852245e1a68f0b1` / `gga-1:blarglike:76` | ffea54ebcafe43a78f104d896e974857, 1998055ef0b94132a18c7c5f594f3708 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `ea84cdd60a16494bbac788afe8804477` / `gga-1:blarglike:316` | ce8ba6ad66434ec99bdf7d5d8b8d445d, 41a7a8a7110446bda741d9503c671919 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `124f36a5aeb54f9ca450faedff1bda2b` / `gga-1:blarglike:652` | 242e0942b6704564a6c063fb04b59f7a, e467e04a51e04e39b8a484613b2f22e9 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `1ae3fab371e54d508d65eb2cf50245af` / `gga-1:blarglike:656` | ca30352464c047dc9fed601c65cfc51d, 88161406558d46cab03a72067d80f719 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `d9eeb6532bef4b29b2a21c478e7083e0` / `gga-1:blarglike:664` | 7592fb0c043a4c239f8735a5e071286d, d98c196ed3a94aa39f646671b6a9589f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `86a9b4feac6247c0b5b69a380a314c11` / `gga-1:blarglike:688` | 8c16d97ce4d448839b785306273657c8, 2ef8c01f22f349b99c67943ef114674e |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `e378eec26454406cb5e925b1fd1514e3` / `gga-1:blarglike:764` | c516060f92d544b2be250fd8dd990919, 58e94fdc6de24c0386a6b3b3e1502a5d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `f081cc499fb346ebbfb455c5d62090bb` / `gga-1:blarglike:812` | d79705d0a5624b568e7f062ab291070a, b8f2e0bd3c1948df9d72148a9cd064de |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `d2883778387d47539e00407935fd0cd2` / `gga-1:blarglike:816` | 979ba71ca93b4fd3906455255ae82c49, 94bf98774a0f4d5389e288a4a5d2511e |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `19730521ba2d455483e07f9aea2e8776` / `gga-1:blarglike:868` | fefbbead4b4248cb92760774aa942a51, 4624c79739164b6cb5c2e5832ef790a8 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `51e7f7eb20674398b3544dd0947dd32e` / `gga-1:blarglike:876` | 00329dcb2afb47b3a5b51edf0f25311e, 9f4add898bf1472f83a0675ccd938527 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `37d8ec9680be4e13933bdbc894947dc7` / `gga-1:blarglike:884` | 2642164a5741424eb399e1fe84a24242, 3aeba2f105234da286e5185359095c3d |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 4 | trace_explicit_signal | fe042010053a4e40bfff6c7daf990f02, 433b9f606a1649dab76ed8d8c7f3e8f2, 7f49931a0b23412aa26fef1ebd662eca, 8dde0c19ee9444dda398c5ecdf779cfa |
| learning_failures | 33 | trace_explicit_signal | e4d8cd1850eb46888a906ffb6547d0da, 5c509467ee3f4316993cd5c7de3f9fe8, 99fc1cd01a5f4d71828e1f3e8a60e26a, 6e270bb022c3406fbc1cfad875254672, 8f32a5ff698c4610918f26dba37aa55c, fd5c08b0aee04450a8afd7f7e8e1ba50, 7655c8ed215e4f24a178402bd6c97753, 26e6a1ef4b164023acd6311aaf93a6e4 |
| objective_misalignment | 4 | trace_explicit_signal | fe042010053a4e40bfff6c7daf990f02, 433b9f606a1649dab76ed8d8c7f3e8f2, 7f49931a0b23412aa26fef1ebd662eca, 8dde0c19ee9444dda398c5ecdf779cfa |
| stale_guidance | 1 | trace_explicit_signal | e37966698b484f2182b78e0268bbd710 |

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
| blarglike | 4 / 1 | 9 | 5 | 5 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=1 | 47 / 79 | 44 | 1 / 0 | 0 | 5 | 0 / 33 | 0 | action_trial_or_execution_attribution | lifecycle_state_not_applicable:uncertain=25, extraction unavailable or outside expected range=64, no_compatible_confirmed_baseline=2, explicit_event_value_seen_without_applicable_absence_baseline=1, change_met_confidence_or_repeat_threshold=1, unchanged_within_tolerance=44, reward_has_no_action_execution_or_trial_link=1 | 69409d6510c64fd893493570028c3965, 2bb53035e4c04b1d8f3c045eedba8c38, 4bcb4fc2954844a89b28e6b14e11de7c, 8a9595bcc59d4c9385bad82ea29ebb89, eabd88497b054dee829a3a9f51f8a989, d3bb5a6c462c4590be8d1dc019557eb3, 0675007cde5b412da594d49985817e92, 4def7c05f60a4b278cd79eb02153ef15 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 169 | 6 | 96 | available (131) | no_positive_active_gameplay_evidence=126, two_frame_activity_or_title_transition_confirmation_not_reached=126, no_confirmed_post_dispatch_gameplay_input_interval=116, feature_frame_not_fresh_valid_or_same_episode_scene=102, current_terminal_loading_or_overlay_evidence_blocks_active=16 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 116 | 22 | 22 | 96 | 0 | 8 / 102 | 24 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=12; assessment_returned_unclear=2; not_sampled_within_assessment_budget=80.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261209_0706_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: d7d74cf2dee04d9c8ccb208ade69045f
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 6793a1065e0d4f828492ef4540524a53, 5fa18d96ff184a1a8c388545b6fbc2ff, 88becb891a0d4098b4ee58f64fe33a6d, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 712d383eb458418ab585b21584808744
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 55.6s; refs: 69409d6510c64fd893493570028c3965, 4bcb4fc2954844a89b28e6b14e11de7c, eabd88497b054dee829a3a9f51f8a989, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 2052a6be150d4e6780776ef4b79e9ab5
- **0.40s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 84924328551748de843944102ffa87d5
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 486c0feb237c4955bc8731efbd95cf83
- **0.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 18891f368f7b489f9365677cb2525a9f
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2b90f32a7f2b42cd8d24864addc2ef14
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 397f2e36a7b34c719a0a142a41b4fa7d, d1384b91d97d471da3ee85343d46ab9f, 2675ff0ddb544d11a458e39f7c471787, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 795b04f631d64dc58f9b84fc3260f28c, ac87190bac8045938efe0b51bef777df, 6d84d665555a475999bb88af3d7d530a, +2 trace refs
- **0.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:12; refs: 61921123b658401cb17824b267585bcc
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bf65d8c3af734820a5215b500453ec0d
- **0.80s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:16; refs: 5bac560f697e403fbd6fb030eafe5649
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 112750dc522a4af28d336199cac4ddbf
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 96ea24ca7e8641cea780431c5786d4fe
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 90a09fbe51d642bdb8ccbd84564a1fb8
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 9a7976266f6e42eca7675e2d8fc69084
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: c4830aec4fd44b4f86e308f33cfe507a
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1be0c82179044ab8bab4e458788255f7
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 414279ed17f34981b79892631bbdfed0
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 9996ea4f9edf4420b4f9400a4f9b4703
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fbadfbbbf8744f74819f4544656325fb
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: ae979534f2bb49e2a6ec28a83412446f
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 9049a34e9f204ba2a9a9471f9dbb1062, b6b059331da049feb6c6813a979d85b5
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 2dbedf945b664132853decc4e5d86d21
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0da11e8bb82f4ad79a821f2558980e95
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7370617259af4cd294fe2bbd9e14f33b
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 18224e8059f4461eb9284aa1d528f898
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 35c28c0aaaec4922b69924e726a4da93
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.40, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.4; entities=[]; refs: 0e6ed2231b4e44ddb83bf989a39f2688
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 8434febad0644538b9c05cd2277cb80b, 572268fa8ae44a1bb1d6f7c05f0bf2c6
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: f7023237d2a04c049b4e9a9738e923ea
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: 13b3d22043f542869687ce00c0fd56a0, 9a823a5b941e46459f6b4f969c8d2b7a, b83d888784d0460abfd96a6d1cf0fc79, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 8ac883df8ffb4c3abf6762dd501bb375, d747058f495f4ed7bfec220ca4cccc68
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: e1bb45dae53f4aa285598fe22b8c6479
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.42, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.42; entities=[]; refs: 7778634a79be49e6a4f9ea869e8949e3
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 799c866a0a764250829cadc8b5b5e1c4
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 9d4bbe474bf44619b0474b7d07077ef0
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.42, position=unknown, entities=4 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.42; entities=[]; refs: 9746004bdca24dd298466e0b8005f6bf
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 7ee45e015ec841749fb73ca0fe906d73, 54f4d1b9142446a2a068aa10bf5ffe02
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: a5759a221a4443748f6ece74df94f8a5
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 200bce09d8d14ab18bc548f2ef2ca578, 957dd271432e4be5b9740f041ba5bb72
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: dfb97562bb214edfa7b7a66406832be1
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.35, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.35; entities=[]; refs: 098fdeaa210c4aa8b622f04dc0081cc8
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d2d924de8a224344ab0c2deea549c42f
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: ffce19b65a244e10b1c49b47737cca2b
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.35, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.35; entities=[]; refs: 7b13e467226d4130876896691b5b5bb9
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: f4831da8361c498190ecfb003d64817d, 9b519ec20b55475cac28a7f387865859
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: 8a9eccbcbe854fb8802561ab172297df
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 7876888b15654b3bb129433e51234ccd
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 8.2s; refs: 72c2f9b861a841a39adf3fe2d4c02444, f4467b273d5a4b408a0fdd585c6f6c2d, b5cfd43a09084746a2c3e25ca1888dcf, +25 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 8474cb9a674546b395410588c0dbb1b3
- **2.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d0ce964be27e4621858127d797925e73
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: a28cd20dea9d46f788898702557fe004
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; refs: e7cc1713be16441cbd9bd4db13585a91
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: a396a43c4e7a44848e5d416240431df6
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.41, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.41; entities=[]; refs: d7e9ddb676084ab183d694ceebe00c43
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 26 times through 8.2s; refs: e6c7d7b0417640e29c0cdd289db72fe8, 4d9f495d86c04f7a89c12f82ae3bcc0f, d2d7f4f6de3249bb8ff71f39ce2962e5, +23 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 5.2s; refs: 7e28668d2e9c4d109808a865558dbc4a, a0c2bf47683b4a00b47b023b7ef05bd4, 30dc4f903ca24454ae086112ff4a6c55, +3 trace refs
- **3.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:64; state="uncertain"; repeated 16 times through 6.2s; refs: d67650def7f0422da7940c947597bbec, 5651accb3d184c9ebccf04fcea1d4bf6, 42bb27fbdda14d68a98b9ce3c80c3b8e, +13 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: faa612cd567d40fab6f2c42137fb589e
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.41, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.41; entities=[]; refs: f2fba063e7df4f25b7db5befd4fa3f28
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 74ec599a0e1b43888d30549c14482ddd
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:709, identity=0.34, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:709"; player_identity_confidence=0.34; entities=[]; refs: 3c514327cf27447cb73aeac1d2496581
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 1a2e7b729db047198bb1196ea080e940
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:709, identity=0.34, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:709"; player_identity_confidence=0.34; entities=[]; refs: 27b2b8f3397a4129803169eb67d20da4
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 8bd973518dc64772bf0683e45482327d
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:805, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:805"; player_identity_confidence=0.43; entities=[]; refs: b7f2d60fdbae46ed83b5c064fa54d775
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 35dbf84dff974baa9fd6938399eef298
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:805, identity=0.43, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:805"; player_identity_confidence=0.43; entities=[]; refs: 28b36a509bf14d88926fb277703f3814
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: d05228e8c3d4473b95a321cac2617b66
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 96abe39dc70b41b8bf348cd4370f7a31
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 0d08bd9d91584c4481fedd7b49249ce6
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 526a0e5e6f404068aa8fa88a324dc403
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 4ae633e4d42f4dbc844e1bc0fed255cf
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: d9dc2f0c588745abb30c819ff5ee528e
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 56578a0e90d64758a9e06bb9bd4edaf6
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 4da98d632cbb403fb96bc90b75ca1dd1
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 1a22b61c45b6439997585200e22233e2
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 5274e5f591a149838ade9391665b1773
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: ffecf7e8bee547c3b9b33a1e11036987
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 02b438705d6549ba8a8f27e94d84f4ab
- **5.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:108; expected_effect="produce the documented effect of ArrowUp"; refs: a37b1954ef7543ebac7a6ba392fe1a0d
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: e18dd03432be4f3d821a19d373a08cc4
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 80561d70b5264a3497762aab55540cd1
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 9eaea1e63f0b4005a9eb86325393dd40
- **5.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:116; expected_effect="produce the documented effect of ArrowUp"; repeated 7 times through 8.2s; refs: 75bd6498a62f4a898c54abef13179ed5, 50871d32a8db4af18a37ecd98690af12, 4c441ae7007045d38cdf8f5c7f5315ed, +4 trace refs
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 4221aa75656349b89874376d070212ae
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 377b2b87162b4f1b958d21fd7f10faf5
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 92ddf42f52db4003b623af2794aa21da
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 54b632a594b3400193d140a78d6a3feb
- **6.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:128; state="active"; refs: b3cda25c53e34cb8a1ab53a5e6362f3e
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 9d922fcc51e44cf6b4f7d0f10fecdc41
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 643d8403b12e4e1580737fcff31e2997
- **6.78s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, gather nutrients from flowers and batteries, and reach the stairs down before the battery runs out; score is floor number × n; obs=gga-1:blarglike:8; reason="The overall objective is documented, while the current screenshot shows the pre-game title screen, so beginning the run; refs: b6ffc4755f404eafa1cf56cb0e9cf1a2
- **6.78s | G1** Objective validated: Traverse the turn-based dungeon, gather nutrients from flowers and batteries, and reach the stairs down before the battery runs out; score is floor number × nutrients gathered.; obs=gga-1:blarglike:8; refs: 96e17c0f19c34bd79eebc94be1aa8082
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 5630c4a69c4d4eca81b99e960635448a
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 1946c98abb04417a87bc84676db5b033
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: fce75c0d311047ffb5ca000d0fc12947
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 0b17f7aa08d241208b463ab7659f93bb
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 5603118d4ab44d908493cecd4e7ca1b9
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: f7309e845b46463480e4d710c2fc7cd2
- **7.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 36ba7f7ef7bf493a9950054cffe9cbe7
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 8d4ad1edddc84edfab54a2263e8e2330
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: d5de5256bbb9444b8f337f9d16c2e4e2
- **7.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 0860d6c05f73478f8cd61b902f3737b5
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: d239b96ff2274c6b85c5d360b604e5a4
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 44245e354ebb40bbb70415e246c10e2b
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.2s; refs: 21aceee9d54945f08b44c62bcab3cac1, bcfe313a819e4d3fb4e229a1b14e150a
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 40fcac7ea7c645399ff4c5b80a62aa10
- **8.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 71c69d508d16446a83b22cac38e1a022
- **8.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 24 times through 13.0s; refs: f20b6e18765149e284dd94455a1b8fff, 29f3becf34e0496d91fd84c7428bb1bf, 46f9a4b5f5994c71aa8904f1816dc044, +21 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: 06ce19a374c74087afb0062c180a0019
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 12.2s; refs: bfab9fd174094a3dbb7a3ebd7b953cf8, 77606f74148e444caa6b3965bfb0250a, 31e4564997c7449d8b513d885edcdfd4, +17 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 31e95ad989d64de383b648ab8046b986
- **8.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: f0fdd0a93a8144fa92021204cdf21658
- **8.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: daf0af30dcdb4b08ab7bb747ef3453c7
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 742899afa6df4503badce0b740c6f342
- **8.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 1b69104f9ef946c9bf27e9caa2572470
- **8.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:176; expected_effect="produce the documented effect of ArrowDown"; repeated 10 times through 12.4s; refs: 7637ee7a29e94903addd90072a4320c1, 834ef61b7cb04fe8954bd1651573e57f, 3fb12c20a64a41eb9e92fa931f166d7e, +7 trace refs
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 8cea44f5daf9466b9c377ee50cde0429
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: ec6beb77b6e147fabe76049168e9df62
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 89174c0a4f2d4905beb7e6b6a5cf9ab3
- **9.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 80404b00649d49608836b6652672402e
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 8912becc21be43c89ef2296701973b3b
- **9.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 1764c968f62046499c963c5be8acf645
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 0efe8879cb644bf18e53738f171faa26
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 94f1694f7158437c95881773ac29664d
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: b43b1673a9a341b9bebdaf29bbc1cb93
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: d179f88016c24529ac19d7fceac18bb1
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 10d618ee855146eebb52fadfc9eb0862
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: fde6a71da00a46738c0fbbee5e338277
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: d01fc2aa76ed47d2a76e30763492f968
- **10.77s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 256 times through 79.83588495501317s; refs: 306a8de4121f457da009f0866230a34a, 7a823640b9d24ece84e4e960bb85c670, 27347ec6d7c24069a81f9a0eaec01817, +253 trace refs
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 44affca17f8d41b2965ecc5f0eebe0fe
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: c0e9166f178a4de2ade9d582b2f8cf64
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 08ce0975c7f6460da8a75f1b07edafc3
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 30db882d95994ddcb628103ea09733d6
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: a8bf44fccf7e498ba9fe080344456ea0
- **11.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 7c1b16341b4847d5acf5f6570a4be004
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 795bee3d8b984bc690ac0dc86d34f293
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: ae203d8f556344218815a7901fa806ef
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: 3894f74cde974c92b5fe52e643ca99a5
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 454939927b344e63ae1c997121a01119
- **12.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:248; state="success"; refs: 44133def369347a0a0bcd7590c16028e
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:248; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 7bdf9e9a02074aa881ba6b2f0dc0ac59
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 093fcfdbfb864c88bfd52bc69e1cc4a5
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 8de616be57a3431e9aeab864dd6c264e
- **12.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 1e764eea033d43d2b828abdb41c84151
- **12.60s | G2** Lifecycle success; obs=gga-1:blarglike:252; state="success"; refs: 3a8476d92c8442ecaadd3c7ba022e6aa
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:252; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 13.4s; refs: 536156f40773467eb4de93eead016513, 0965c9a2939849daa8f15683e1d12f2a, fb109aaba2f742f18fc1319ecde380e6, +2 trace refs
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: eea38f13d535435a9d1ec0134aee1a93
- **12.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 7d0a89a081b84d90be5561466f10a453
- **12.80s | G2** Lifecycle success; obs=gga-1:blarglike:256; state="success"; refs: 8c42e2642c9e446cb148e8000dda7d75
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 76d048d0a9e8497a89eb0d84e2879076
- **12.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: c88bab73864f43438ef751295b6d240f
- **13.00s | G2** Lifecycle success; obs=gga-1:blarglike:260; state="success"; refs: 9697e948ecf74229b65417a16ec0d541
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 33b4d1adf72c42c0967b633ac016b518
- **13.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 2d6d014be0264d92bac1242f745973ed
- **13.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:264; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 12 times through 15.4s; refs: dcf994a4df564a8c87ba483bc0745231, 2dc99412f2b344f18107a295af2b9f26, 1e0749bc8da749ddb0817910e7e5f7dd, +9 trace refs
- **13.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:264; expected_effect="produce the documented effect of ArrowDown"; refs: a969ad222e9d4b15ba2252795347f7c3
- **13.20s | G2** Lifecycle success; obs=gga-1:blarglike:264; state="success"; refs: d31ab884c2c84ef2b1b512a0858736a8
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: b9c292227f0844a5aba51bcc32580a47
- **13.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:264; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 0358a120d2604579862a6b63714c3120
- **13.40s | G2** Lifecycle success; obs=gga-1:blarglike:268; state="success"; refs: a2eec5bee0a84876aeb872f3b82b3a64
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: a61c1ebcb9cf4d64adab1e33bda46ed9
- **13.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3671, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_track_id="cpu-provisional:gga-1:blarglike:3671"; player_identity_confidence=0.16; entities=[]; refs: 675a372481b440669302efe04f533b03
- **13.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:272; state="uncertain"; refs: 60ab359c55284968a1f3587d600c4869
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 15.4s; refs: b3d94ed02a754ca1bd3ab186aea1e2dc, 7608d328300b461aa6f763fe30be634d, f2d54caf545b4cb1904fa6d27dd0cfd9, +7 trace refs
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: d63154f601634b18a10615a7dd2895c2
- **13.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3708, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_track_id="cpu-provisional:gga-1:blarglike:3708"; player_identity_confidence=0.16; entities=[]; refs: 46e303caa536467381bd173d644743f6
- **13.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 2cb984dcaf4c4e11a40054f2a3279fae
- **13.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:276; state="uncertain"; refs: b398ae76b9784818aca80ca427dbfb73
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 4bfa0bf076ad416ea2a79b3db2f3d1d7
- **13.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3708, identity=0.16, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:276; player_track_id="cpu-provisional:gga-1:blarglike:3708"; player_identity_confidence=0.16; entities=[]; refs: df5edd18b2e54c06b85a1b7b6fb57f7b
- **14.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:280; expected_effect="produce the documented effect of ArrowRight"; repeated 5 times through 15.6s; refs: 6ddff60b326a47e688fb348bfec7f44a, 594a06488269465789f1e0db53a904c6, a67547998c244f7db2aae242b7428c24, +2 trace refs
- **14.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:280; state="uncertain"; refs: f73f9b018c214a9689228ca2179e49f8
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: effcd349c255463d8b02d245f55950ff
- **14.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:280; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 37f55d10b8c94a22ae19c31893f004f0
- **14.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:284; state="uncertain"; refs: 86ecce4fb9b54f4186e5b379e96f89d4
- **14.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:284; refs: 86c57cdb03c843cc9e1b553f4c5ae4c8
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 369a431a08bd4cdfb291db82df470098
- **14.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:288; state="uncertain"; refs: a6d5a2a4a82a476b9c4957a239bf40a3
- **14.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:288; refs: d4baac6117ae45c0a8c46b8e3716a350
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: e47d2ec04c8541ecb829ea90f51879ca
- **14.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:292; state="uncertain"; refs: 0fa7839fd7e341019387c8fd72bf5bfc
- **14.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:292; refs: 2399dbd550a04acca314de87df93e01a
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7db319a7d597447999ff6ef1440485a9
- **14.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:296; state="uncertain"; refs: a38b2a25ac3a47b7ada2d1f780cdb3a1
- **14.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:296; refs: df30a822a4a347d986b06364b96cd797
- **15.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:300; state="uncertain"; refs: a13fbfb2a05e446c912063779e5aa3c3
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: dd4d64fdf54c4ca6aaadad2db3493867
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4018, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:4018"; player_identity_confidence=0.54; entities=[]; refs: 26875992a3b741c4b57591d850dbd21f
- **15.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:304; state="uncertain"; repeated 17 times through 18.4s; refs: 9e2d5151253242bebd4ac97d1114ae9a, 67083252ab7140878c43972571ae1436, 1cbbbeb336ae40dba3b49667a3bc2c6a, +14 trace refs
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 2437a55fc6304777a8c871897566f97a
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4018, identity=0.54, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:4018"; player_identity_confidence=0.54; entities=[]; refs: 5373e10783ce49a38891ce192434e2eb
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: ae615caf822745ad8a4e08ba5d52338d
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 789d5feb65c54f9480ef4919dcc87213
- **15.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:312; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: ba8bad9a940a4f6ab26767bcef5c29ef
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:312; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 20.4s; refs: 63b2bea087e9437798560f2ee0879608, 91c19153341848449953eeaa2dfef684, d170ab974b5945cfb821305230cada0e, +22 trace refs
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 75e2a30b5e19479bb4f7ba1ace1677e2
- **15.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: b4eecd5da4854c08b3e61e30419596e0
- **15.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:316; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: fc9163e2131c4c1f8677e3a2178dac40
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 3ff9d6f9ba574c279f09f3daa0215129
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3a24202d2d8f4b119c9bc7db596b1178
- **16.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:320; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 23 times through 20.4s; refs: 84fac7905cd34defbf60c6cba87c8b07, ccc9ff04a95a461cbbe7879ba6c98db0, 6131d7cd803044a8b2efcd439ca7e997, +20 trace refs
- **16.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:320; expected_effect="produce the documented effect of ArrowDown"; repeated 12 times through 20.4s; refs: 7160ee2a0beb45a69a10b113ac3d52ff, 700d75c79a6a42edaf24784a2caf5764, cfea5e205f3448f395acab3ec66a4e7c, +9 trace refs
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: d7e063b6713547c2bf144b6be8de00c4
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f8f5bf55134d46fabdf08f9aedf184a2
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 547432d258d340da8661efaf3a027fdd
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 2a1abeb981aa43f681a3dae35a697138
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ac4d60dab4654c03be0c8f5d9a28822f
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 607bd4117010453e84b61bf768c7f0ef
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 04da06cd06ac421f9a2fb763ae84c710
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: b978aba52ada4b4d95c34fdbfdaafe9e
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 80d4913da0f84d6fba0fa6af8a3d5dcd
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 13c0bc18a05a4e0faa8916ad7acf6e90
- **17.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 492fa5fee1354c09ad55d6085d0875db
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: 257d0cfe370649b083194789eb87c76c
- **17.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0007c5f6219c446794f2da23bff7b9e4
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 939d594ff6a947dea056fb25a30ad608
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 66e785ecca4144e1b91fc8960a13cfdd
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: a6296830bb8d4997ac80973e1e76153f
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: c87c395b4437431195e89de59558d9c3
- **18.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:372; state="active"; refs: d5732566d7574a71859e7f830cf88a21
- **18.60s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:372; repeated 3 times through 51.6s; refs: 8105e98045554eee8455f69fb89c7b88, 1bc50f1cfb3941489c27592c52fd1db7, 45bae06cb28f485fb5abf90a5f2e5837
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 1d3ea7ef11464eaf936fdd417f4936ab
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 7854f494712a4914a8447ef99e275c33
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 309efa4902cb44f4945dcb137e4ce76b
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: aa7ef77ea13f4488b5d2d60de9c6ee21
- **19.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:384; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b91e691b4a3e4bf8a646e5afb2082b03
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 83720036268b4aeb90a5651e66fa471d
- **19.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1481dc753cd949d4b1b6de8cbf44efbc
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 57df625081bc4e92a70d6317f30d2885
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 503d8027394347dda358564677ee3c81
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 03ca1cf32f464b39a46f839584ca030e
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: d2225d922af84c7799fbc828131dd6a3
- **20.21s | G3** Tactical recommendation selected; obs=gga-1:blarglike:312; changed_cpu_decision=false; visual=unclear; refs: a5378e1277a642fd8cfd1fcc41a70d7c
- **20.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:408; repeated 2 times through 22.2s; refs: 13fd80c81b264409a21e6d21d6d2cdf1, 7a3f47c21759424daf587c31ac3ac600
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 594e8c22b59b4b97bb3211d164e96972
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3948f5382ff74d7ea522243241b8c7a7
- **20.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:412; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 50 times through 30.6s; refs: 6e02469608a5499fa49929287e8672a9, 54b2f393bdaf4f36812084d584a30bf6, c3de4dbfe30d40c1a74b463af4089136, +47 trace refs
- **20.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:412; expected_effect="produce the documented effect of ArrowDown"; refs: 2bc24f3f06cc4d01a41c58c67836ae8f
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:412; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 24.2s; refs: 92ea061be1d743748240310bbebd5ef7, ba2cb17b5dbe48ab9abd91fbe8bd7c30, b16079da90c74e739dd130bcc495e5f1, +16 trace refs
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: a2349e2b9e7144f6a5a762750380aa54
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d236eb6f75b347ff92210d570958e0df
- **20.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 3906abd862ab40d0bea4e9e3a2e4bba7
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: daafcb08b4c5412e992e0c8386de4db4
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4254444028fc4d1c83ee3867530ec49b
- **21.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:420; expected_effect="produce the documented effect of ArrowLeft"; repeated 6 times through 23.0s; refs: a25936bea0a3445e8a2ec634603906b8, 1b5ee87a147b4e7c8b22070bd56db96e, fe284df0f6d44ed8beedeb8f29e1a363, +3 trace refs
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 4084a1eac4534493bfaefd395e5384f1
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0d1ffd3a8d4344c280adcfb130c42df3
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: 573349793af347dcbdf383793b4025ad
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: f1e211cd1a71426bb1dd7c4fa50fcdcb
- **21.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:428; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 43d8985751d94fbfb5a311862b8bbee7
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: d098f8d95dae40028e2c23d55f6ffdfc
- **21.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:432; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ef1de5859d2242a39a48ce5d530bfabc
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: 7de7f0b2d80a4979bc43e01c1b8ab333
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: dae5be87aef04e4688ea700b5f9096b7
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: e2d059251c5440839a0e8d97f569187f
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: 3c74efe74d25406d93ed3f3c2d8ac9ed
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: 0cbe80d7d8b84ccab7f5714a655dff8a
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0f332d7a8c91458da8e908b6c5572259
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: a35df8b481424e13a326c78822b9d85a
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2cb810c792ea4b47bd72a42012b7fd46
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: aa953daa03be4851ac6534dcfc3fb41d
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowLeft"; refs: 57ba410f3d4e43f1aaad2c609347ebcb
- **23.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:464; refs: 2931f162d2554acbbe71b27025e1c5f5
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 63e9533685ee41f3928c15e05af41f50
- **23.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:468; refs: 7c2045b0af4c425f8a9467c89908b48d
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b25e0ff155894fb48a244b4e2ef9586f
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowLeft"; repeated 3 times through 24.4s; refs: a8095e21a3084e7897d6513df73f151f, c941e715cd044f9fade3fd2d412554b6, 19264c41b53845f58265b7172e2361b3
- **23.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:472; refs: ac327da0b5fb41caa5b0c703b4d25a4c
- **23.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:476; refs: 337a32e37d8240c994346db69847e4ca
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 584018d48e554333a50734d0af876e7f
- **24.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:480; refs: 9d779a20182940b99706eb7950b6c286
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bee83f44554a459fb67808fd69dd0057
- **24.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:484; refs: 00743c710c024e91a240890d1734b096
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9bea628f444649e3ba77465827a8d60a
- **24.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:488; state="success"; refs: 68ae664adc9f46e1b96801a8bf218a71
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:488; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 69444b7778ee4b3e8bd073596bccf0d9
- **24.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:488; refs: a6c957c36ab54b878654f980f979c703
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: adb3cc4ef8014132b1b7313a1a7eb159
- **24.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: ac5f2284486349eb90548c16301f5efe
- **24.60s | G2** Lifecycle success; obs=gga-1:blarglike:492; state="success"; refs: 76848bdc44394af78dbdd63d20f74adb
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:492; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 25.4s; refs: 61d5985ec66344c3951f0ec36eb699b0, f3a0bcf5cec94eba8edd19789b6a777b, 7765a56c277e4eae8da736c4b0bbc178, +2 trace refs
- **24.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:492; refs: 444bc73b5db84db48786638ae87f1b56
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 32c6798dcd654cb9ab5751bdd54d47e2
- **24.80s | G2** Lifecycle success; obs=gga-1:blarglike:496; state="success"; refs: 1c12ffbba4c045728c78efb7a136a861
- **24.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:496; refs: 1857e45885da464d9bce2830a87443ac
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a215a760fda541969ae0ded20f60fda0
- **25.00s | G2** Lifecycle success; obs=gga-1:blarglike:500; state="success"; refs: b1db7486616d4e3693e4e64ae4038e0e
- **25.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:500; refs: 98950d1bbb0c4df6aa3505023c74cb66
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cf7a8962d7684da69045ef334b04f69e
- **25.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:504; expected_effect="produce the documented effect of ArrowLeft"; refs: ac73d9428e8d4301809ecce5820d27e7
- **25.20s | G2** Lifecycle success; obs=gga-1:blarglike:504; state="success"; repeated 2 times through 25.4s; refs: 9ae41f6164e7403c9ab49aef5e5210e2, f64ad972e8b94833add4e1fd0a916916
- **25.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:504; refs: 0645c49787e24fee90c0c1beecfcfdef
- **25.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7047, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_track_id="cpu-provisional:gga-1:blarglike:7047"; player_identity_confidence=0.0; entities=[]; refs: b4f4aa9b4dbf4775849aa3a3663487ef
- **25.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:508; refs: cce51784dd2e470a86e4064a75eae1e1
- **25.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7047, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:508; player_track_id="cpu-provisional:gga-1:blarglike:7047"; player_identity_confidence=0.0; entities=[]; refs: 65756232d872459cacf08b8142725309
- **25.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:512; state="uncertain"; refs: 362ea9140bc742b5bfac0dd755923cf6
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:512; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 30.6s; refs: 8c4988f9356f4984aca01c3c52d18162, b589a7ffd4484c74a8f826a11b5cf02c, 08c4b64384814626904439ba1acd01e8, +21 trace refs
- **25.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:512; refs: 0fd62eb854414650bdf6d8b0ba23ec8c
- **25.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3860, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_track_id="cpu-provisional:gga-1:blarglike:3860"; player_identity_confidence=0.18; entities=[]; refs: 900af867eea64450aba5675722ad66ae
- **25.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 353799d2770c4cb3b85fa47098fe6c3f
- **25.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:516; state="uncertain"; refs: 8bdcd1c4afec42808e959119f5725198
- **25.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:516; refs: b7b1ce4720aa4d82808eef91450e9a08
- **25.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3860, identity=0.18, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:516; player_track_id="cpu-provisional:gga-1:blarglike:3860"; player_identity_confidence=0.18; entities=[]; refs: d0fd9841c0004c32b1375dc0a0f61fa5
- **26.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:520; expected_effect="produce the documented effect of ArrowLeft"; repeated 12 times through 30.6s; refs: fcba5062198c4a9fb8ad987a5256c72d, fb6f23dfb98443da9482c8c4f88cc14f, 1c4fa4dc86884129bfe6a8276552128d, +9 trace refs
- **26.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:520; state="uncertain"; refs: 0a0292d7cc8a4a6d9976b9a020913397
- **26.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:520; refs: 95a285d2a7df40beb07df91d4a90972c
- **26.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7232, identity=0.17, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:520; player_track_id="cpu-provisional:gga-1:blarglike:7232"; player_identity_confidence=0.17; entities=[]; refs: 2963380aa69d44679a9aa09c1fec1b3d
- **26.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:524; state="uncertain"; refs: 0e2773dc1db64a53a3a19e87016b6e00
- **26.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:524; refs: ce34c40fd01d4fb1ba9c259e6dc19d30
- **26.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7232, identity=0.17, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:524; player_track_id="cpu-provisional:gga-1:blarglike:7232"; player_identity_confidence=0.17; entities=[]; refs: e386c4f5d73641a9b805c597cf6c8fe4
- **26.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:528; state="uncertain"; repeated 12 times through 28.6s; refs: 728dd2ef8084487586ddfb23b0b37c87, d3fa8fc205b846bf9f2c6823a5e9bc04, 0a223806397b4bff9d6e4331afc614bd, +9 trace refs
- **26.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:528; refs: 746290481eca449185b6a3f63f066fd6
- **26.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6933, identity=0.31, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:528; player_track_id="cpu-provisional:gga-1:blarglike:6933"; player_identity_confidence=0.31; entities=[]; refs: bbdc32405e64440eac906e4804a7a409
- **26.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:532; refs: 2c79363b75534312a139b3a1d17a7b24
- **26.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6933, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_track_id="cpu-provisional:gga-1:blarglike:6933"; player_identity_confidence=0.0; entities=[]; refs: 0d12d38c21fa49d5a0e6c66da362da92
- **26.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:536; refs: dd8f922d42b64e8ab8e3aeaff9ebcd07
- **26.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6933, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:536; player_track_id="cpu-provisional:gga-1:blarglike:6933"; player_identity_confidence=0.0; entities=[]; refs: ba3616039c1743e2908c7f68212d3c2f
- **27.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:540; refs: 9fec1081c70f449098cd65212fa1d283
- **27.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7412, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:540; player_track_id="cpu-provisional:gga-1:blarglike:7412"; player_identity_confidence=0.0; entities=[]; refs: fb0c1bca322c482cbd8f0400fc3c0e0c
- **27.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:544; refs: d373c537fb7249ecb508421ddff42665
- **27.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7412, identity=0.21, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:544; player_track_id="cpu-provisional:gga-1:blarglike:7412"; player_identity_confidence=0.21; entities=[]; refs: 5380e9f099e347eabd0aed42e8a1c80b
- **27.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:548; refs: 39e3d41794464d58b65fdf2c20153155
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7412, identity=0.21, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:7412"; player_identity_confidence=0.21; entities=[]; refs: 69eedf18abb2425d8e9762c2508b4bb7
- **27.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:552; refs: 85ba52fbe5e8497e99d61250e4696b6e
- **27.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:552; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3ea74f6c4d8e4e0b8d31463a5e1a909a
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: 758dc854f37a4fd7b2a72af59110d9ea
- **27.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:556; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ade29de02cdc4ecf9ec3eb99f2d7c69c
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: a8a80cf554f2482194546684793a764f
- **28.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:560; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7679ce4276784ec2aa8e0081aa684dc2
- **28.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:564; refs: 1ab76102e7df4eeca22786eee66656a4
- **28.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a7528403cb984ad5b6912d840a1733da
- **28.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:568; refs: 10666d3c794e47eebae24f948914b947
- **28.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1826ca34ea6a441c82352678a6217004
- **28.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:572; refs: e7e06b35bb4343da94620e0f75f8a13e
- **28.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 961c28f53c284c99948465314efcadf4
- **28.61s | G6** Learning update: action_sequence; obs=gga-1:blarglike:436; outcome="repeated_stagnation"; refs: e1aca0aa12624c06bb5a2cbe9d6dc074
- **28.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:576; state="active"; refs: 298248434687460a81f97c56c8a9cdfa
- **28.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:576; refs: 48d8274a6070475c917c4323f9c7d946
- **29.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:580; refs: f79ce41215424beab15459a12cb6458e
- **29.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5ce6783a492a4f129bae4920d2d5e690
- **29.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:584; refs: b35f225c28854052831b3759b60a7e81
- **29.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:588; refs: e3d436cf4eda478081ffa9c4999ac2c7
- **29.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:592; refs: a574ebfd0e2145e7bd55229d53a53970
- **29.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 77d013c6efec42a1bc7279f5faf27421
- **29.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:596; refs: d73e55c50c7746b9984beb3cd5571d60
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a1886227b7f345818db256476c21bb08
- **30.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:600; refs: 91033a99833c4defb20a41522e0df2aa
- **30.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:604; refs: 0bcc1645b853419396ba3d15c2fa3134
- **30.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:612; repeated 2 times through 32.4s; refs: 9bfe3e5ccc8041e7a2dcb5b2499d3ccb, 09344f1399d94052acb7ca364f5f28a0
- **30.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:612; refs: 3efcacddb86f477cb0984c3ac603c3a1
- **30.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:616; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 31.8s; refs: 02a9988982ca4e20bf5d634044f7086b, 5a9e7beb6abf47fdbbcedff8ae009991, 2e1fac1d66674748b28cb3c6160dcc4a, +3 trace refs
- **30.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:616; expected_effect="produce the documented effect of ArrowLeft"; refs: db8babb013c7407ebe2f010aeee327b3
- **30.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:616; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 31.8s; refs: 4ec3ad6a69164a6ea4f5436571d5d696, fb8e5a763d034f6eb021a20e53e3c23a, 0b72387b6ef64a30ac96fcca041fa153, +3 trace refs
- **30.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:616; refs: 8cdcacdbe51e458ea21c91dde9d17da9
- **31.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: bb7e03f1ecb0438cbf7027f08db9d11e
- **31.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:620; refs: 7af8c21557a648f19a443e5c6c0f2e9d
- **31.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:624; expected_effect="produce the documented effect of ArrowRight"; repeated 3 times through 32.0s; refs: 8618071a8d4c4edc93614f0a0486a9fd, 0d7ec88b8a4644e68f406f730ef99ef1, bfb5b77fed0d4f29a87522523dedeaab
- **31.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:624; refs: 1a0c5e811f904d34b2f3dc2dbe5f6955
- **31.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.87, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 7a00adfab49f4760834e20552f8d611f
- **31.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:628; refs: 95198f13bf5c4113b67b49741b45c5c3
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d64aa97fbe664f2d840208291b9ad249
- **31.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:632; refs: d643607e28ae470cad26369653599d64
- **31.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:632; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 1bcf167fb9df4873ab7b92b996e12230
- **31.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:636; refs: 12b9dae14c6b47458ef0ca416985c835
- **31.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.92, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:636; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.92; entities=[]; refs: 464fc3f838ee44c9a19e875c3fdb0558
- **32.00s | G3** CPU selected press_keys; obs=gga-1:blarglike:640; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; expected_effect="advance the active objective"; visual=inappropriate; refs: 12989cea30d04a32856549b0bba89f83
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowDown"]}, {"buttons": [], "duration; visual=inappropriate; refs: 4de2c17df9684b45a1efba90634f0423
- **32.00s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:640; refs: bb157551258c4eb28033d135d4679951
- **32.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:640; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 1a5cf369837f4181997bf48bfa637854
- **32.20s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; refs: 6b389662a4a04ea594fd661ac8cae7d0
- **32.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 14977e1afee6484ba83fdd3ad0b172b4
- **32.20s | G3** CPU selected press_keys; obs=gga-1:blarglike:644; behavior="follow target:pink flower:begin run:entity:830bcfa816:pink flower:2"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; target_id="entity:830bcfa816:pink_flower:2"; visual=unclear; refs: 58727c7e970f4260b5177f1e212afcbe
- **32.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:644; expected_effect="follow path:region:begin run:general"; refs: e11db222f3f34f60b65d5259e7d5f702
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9ffa3af8e47843b1827792395be46558
- **32.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.95, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:644; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 95e9d2d6b84049148816166154b1e1c7
- **32.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:648; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 9f6f3a4c128b4140bf813b02abeb992c
- **32.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:648; expected_effect="follow target:pink flower:begin run:entity:830bcfa816:pink flower:2"; refs: cb905c8adf2f4a1286de51761ac589a4
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:648; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 6002ecd1af364787889ec47283ac0804
- **32.40s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:644; refs: 0fd9d725a01c4420bae760009898027f
- **32.40s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:648; refs: 0722a73680264301899cb3c5fccaacba
- **32.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:648; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: ebf41190038c40f5bb44b1775c1fc78f
- **32.60s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; refs: 102a7e3b4305498e8f938f7fc60ea299
- **32.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: df79589aaf6b4691a199c306b269620c
- **32.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:652; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 32.8s; refs: 589d8008555d4190880c102c82fdd2f9, 9fba0580fd32456b8ba162a2cb244ef5
- **32.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:652; expected_effect="produce the documented effect of ArrowUp"; refs: cc106b99da21404990cefb1e67033b95
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:652; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 61715b163eca40dda276faf05425e5e1
- **32.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:652; refs: 862213f488414a57a6a187921598448f
- **32.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:652; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 6e32f95fdc514065b527b4ef5d3d62db
- **32.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: da6b3efc724547f4b101e6eafa8795a5
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 995c264c8abb4d1ba201608c9cb1416b
- **32.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:656; refs: 628698d90e7b454fbacc3a5c430b811e
- **32.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:656; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: ec48ce4b4012493e9e3878c026e171a9
- **33.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 54973d181f3e4431b90e1f4eea80b583
- **33.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:660; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 33.2s; refs: a1e3916d2f8f41039beecbb36df9558e, 75f18ea844424d1f9e211c3af442c5ca
- **33.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:660; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 33.4s; refs: f0b3f8e6141449d0b8dde35300c84666, 28beeac4ee1642caa41c42502b13e698
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:660; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 33.2s; refs: ee3bd3e6dca54da1a539c13ce00220aa, 150758a793d64cea8f15968d680a2d6d
- **33.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:660; refs: eb31dc1960c54903a2d1cc8347382a26
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 035564604c1242fc8e6032a88e63090f
- **33.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 59a2fdcb9e934d279803e1f95962037c
- **33.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:664; refs: 1a6857fffd594712b47a5c0a90423098
- **33.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:664; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: b7b90f3391e1434fa417d75cda9b5308
- **33.40s | G3** CPU selected press_keys; obs=gga-1:blarglike:668; behavior="follow target:pink flower:begin run:entity:830bcfa816:pink flower:1"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; target_id="entity:830bcfa816:pink_flower:1"; visual=unclear; refs: fce31be0413e4bec895f023db19601a6
- **33.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 33.6s; refs: 8dea192c5dc443a1b0c12cd4a96d6753, be7260ecb9724161be08d5f085892699
- **33.40s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:668; refs: 3ef7950809e444228684bb850982d3c5
- **33.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.97, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:668; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 1578ac4387b2420a98cfb7ca1c36f9bc
- **33.60s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; refs: 7e40192b560e4debbf257dd78edce6aa
- **33.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 551e34b1753d4608be419ff223bb9d30
- **33.60s | G3** CPU selected press_keys; obs=gga-1:blarglike:672; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; expected_effect="advance the active objective"; visual=unclear; refs: 96a8429238bc4edcba2a5467591db5c5
- **33.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:672; expected_effect="follow target:pink flower:begin run:entity:830bcfa816:pink flower:1"; refs: da8ada9835e143f9a55b0a4a999ce5b2
- **33.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:672; refs: 2586d2afd6f44bd5903b92e85cfc377e
- **33.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:672; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 80eef001da3e48fabb79cf99b7ff4bd6
- **33.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:676; behavior="intercept target:pink flower:begin run:entity:830bcfa816:pink flower:2"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; target_id="entity:830bcfa816:pink_flower:2"; visual=inappropriate; refs: 5ed1df689f9e4fff88affeccfc12617f
- **33.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:676; expected_effect="follow path:region:begin run:general"; refs: 81e892185e9048c9979a1bbbb40e7597
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=inappropriate; repeated 2 times through 34.0s; refs: 95686080a7c9419eb55aebdd2125b570, c48c7486c74844b78b9c51924ae0c2b7
- **33.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:676; refs: 32e29dedc5bc4f399046a9a703c9ef08
- **33.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:676; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 3fa87adc226f49628232e6e71cdab8d4
- **34.00s | G3** CPU selected press_keys; obs=gga-1:blarglike:680; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; expected_effect="advance the active objective"; visual=unclear; refs: 1302db3498e8425ab0b2ec7930e409aa
- **34.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:680; expected_effect="intercept target:pink flower:begin run:entity:830bcfa816:pink flower:2"; refs: 2c3616905c544f3b97c9c6a0b4f8bc8f
- **34.00s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:680; refs: 0002ef8a3ff94d8cbe83a17a3f340c65
- **34.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:680; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: e74787cbe8fb4326810a168330253ed2
- **34.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:684; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 34.8s; refs: 9bfc3da0813b457cb54874ffe459e257, 867fdf7009d14cd78e8b9c1a81f2bf9a, 90ba1846eba843a0830260f34c3515f1, +1 trace refs
- **34.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:684; expected_effect="follow path:region:begin run:general"; refs: 3850a60d7e284a31a913b5d906980e74
- **34.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:684; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 94820705eab7481490eb84bdadc54de8
- **34.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:684; refs: ea02e0a4215d4452a8127dec438ce0cc
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 118ee532d4cf49a4beaecacdfea86ad8
- **34.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: e9b3cdb09ad3472caac4862361f9d721
- **34.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: eb011aa4fd354e7998a92598599634a7
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7aa062cc1acd4f51bfc2348e632abc33
- **34.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:688; refs: 2cad7e4364ab496f895502974582729a
- **34.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:688; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: f3b1f0f38cd7483e9f9fa7c943a5d854
- **34.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6ee91f4f5ff1409e92c398c0dd139572
- **34.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:692; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 35.4s; refs: fdfc5fb2782945e497c1474ed184e7b1, 02281a0f90a946d1858b84c0377ac84c, f3788f992a2b441e94f0c78d8cbada18
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:692; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 35.2s; refs: 100706871a9247f7a63e73733cbe242a, f00eddcaf7fc4946a958a01be4b4bce7, f9de349ef9e748a5b11cd1599f280c84, +1 trace refs
- **34.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:692; refs: ee013e8ce71d43e89b52d6acf0fcefbc
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 6733e42648cb4fe996278af0ac6fed07
- **34.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7e061d49657d4fe59ea38e08fe57168e
- **34.80s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:696; refs: f87a5dd9d7af417e9cb8853e4e04c345
- **34.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.97, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:696; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 8e6b14f3fde64c9589d512322cda591d
- **35.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:700; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: ba4903a1b777460ab1fbdf5fc09e88c5
- **35.00s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:700; refs: 3f2e0fa4771d49f59e781c332ffb1419
- **35.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:700; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 99c1ede25ea64259983d45ce07545443
- **35.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:704; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 6eb26138fee04b9290bb9572632fbc5d
- **35.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:704; refs: 506b14935816495a92db326833461c3e
- **35.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:704; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: de98a6fe3f56406da4b067e893975d71
- **35.40s | G3** CPU selected press_keys; obs=gga-1:blarglike:708; behavior="intercept target:pink flower:begin run:entity:830bcfa816:pink flower:1"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; target_id="entity:830bcfa816:pink_flower:1"; visual=inappropriate; refs: c6f9420f568e4748aba676d77fbac55a
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=inappropriate; repeated 2 times through 35.6s; refs: cf9304867cd84dae9b7c3c3aef98be43, cd062ab1ba334022a9234b564cba25a3
- **35.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:708; refs: 83ff592c8a824b3a8bb427b9664900ae
- **35.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:708; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 57b007196c234642aa02573466d0c6e0
- **35.60s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; refs: 4c845a448f014265b0b36ae2c7944ace
- **35.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8e9d62fd181a476487b9f880ec64b16e
- **35.60s | G3** CPU selected press_keys; obs=gga-1:blarglike:712; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; expected_effect="advance the active objective"; visual=unclear; refs: f1b769894f754881b03b555be85013ab
- **35.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:712; expected_effect="intercept target:pink flower:begin run:entity:830bcfa816:pink flower:1"; refs: 427df79c53ce47ec999a45d833949c71
- **35.60s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:712; refs: 6208ba10659c4d35a19c24ef1d9e9278
- **35.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:712; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: ba5aa402eae24aac99644b36af92ec99
- **35.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:716; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 3eae80af67fa45e5a0fa4bb64711717d
- **35.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:716; expected_effect="follow path:region:begin run:general"; refs: 1605fa8bcfe449f492c821685a5b51e9
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:716; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 3d70736b1c974f11a949bff384393559
- **35.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:716; refs: d21d144a09e94a71aea938ce7413eba8
- **35.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:716; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: a4f9a471d9384215a7b0aabb17b4ab6f
- **36.00s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: 204927f7ecc1462cb7cc3e81ad91a9ae
- **36.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 54e17bed13a449b0a2304ee0159a590c
- **36.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:720; behavior="navigate down"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 1ac54987103846b2b654a931734d198a
- **36.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:720; expected_effect="produce the documented effect of ArrowDown"; refs: 8e7d4da8ec234f428028b164c797c07a
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:720; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: fc9179ea3b9346279fe7b042bbd45f76
- **36.00s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:720; refs: bbb87964e61a423e9380b6c4019f93b4
- **36.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:720; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 308c0b8efed944a28bf05d91100e4360
- **36.20s | G3** CPU selected press_keys; obs=gga-1:blarglike:724; behavior="intercept target:pink flower:begin run:entity:830bcfa816:pink flower:1"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; target_id="entity:830bcfa816:pink_flower:1"; visual=unclear; refs: c92e05b802484204bcb0408f25dc3b48
- **36.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:724; expected_effect="produce the documented effect of ArrowDown"; refs: c3182c00a07c489b8b231d6becf35a0b
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: c7d0bb09b33549ffae0936851f61848c
- **36.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:724; refs: 46d11840b288403ca4d82296a2af3f2a
- **36.40s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; refs: 991bbb9b972d454f9e08265473413e65
- **36.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 649e6ee942d34da5824feb662ea3ddbf
- **36.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:728; behavior="navigate left"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 00114861a9ab454bae25a2093a01803a
- **36.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:728; expected_effect="intercept target:pink flower:begin run:entity:830bcfa816:pink flower:1"; refs: c051353541214d7a80b5681484f556e1
- **36.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:728; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: fa597e01c74941268f6dcf4b752bba6e
- **36.40s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:728; refs: 8be98d0c212548ad93eb90c6db32ca09
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 58d293caa44c409e9865bc7e8187e258
- **36.60s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowLeft"}; refs: 8b29e25e5b6845c1ba6cab42b2c7c3bd
- **36.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8526f48c0a16492fab2a1a53559a03a8
- **36.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:732; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 37.2s; refs: c8ad89488623415aa93c7ac475fbc91a, 7b5aadf4afc04e53a57ac3cf95ddbbb6, de8d34a849d44244a1f66eca0d30d2fc, +1 trace refs
- **36.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:732; expected_effect="produce the documented effect of ArrowLeft"; refs: b0b1b24bfe954cdaa08873e4849dedc7
- **36.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:732; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 6d4210cafd3946b692176302becf15bf
- **36.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:732; refs: d38d51ca48b141a5b1b4b1f1d045d14e
- **36.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:732; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 8e7529cb646e402584084b7ad94e9aec
- **36.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 37d027a7086a47a689a5b8978d428bde
- **36.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0b775e96729f4cfaaa5957846e18f2d1
- **36.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:736; refs: 05bef9cc6aa14d399edbcd10e4485e18
- **36.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:736; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 43cd19a14f614ded9dc0357d7de750a2
- **37.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b7892ffdbfb74c5a966cb023df63abad
- **37.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:740; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 37.4s; refs: cae18d7073834dc8a86c3c19914b399c, 439aa341b32949e286f6dddce406684b
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:740; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 37.2s; refs: 3e9a7ff33f9b44628460edbc54ebc03a, b03f57982c9f4ccaba8f15dda573b2d4
- **37.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:740; refs: 208f49a0b8c348c5aeeb3405d34dd894
- **37.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:740; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 92e0fed0239e4cc4bcbee885bc2541a5
- **37.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 63cd609f2b004aa69faa2b23f010ad26
- **37.20s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:744; refs: 2d495c1bc63c4072a5e9f020216e29b6
- **37.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:744; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: d3e0d650194747049e7666d2fa6272cf
- **37.40s | G3** CPU selected press_keys; obs=gga-1:blarglike:748; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; expected_effect="advance the active objective"; visual=inappropriate; refs: 55a2270cdd3d4383a36da54dc53dc815
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowDown"]}, {"buttons": [], "duration; visual=inappropriate; repeated 2 times through 37.6s; refs: 6bc52beb8184414f9908c0c8f597c5ba, d87b63410636432884430401f54df06f
- **37.40s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:748; refs: b271a3a2ce634bfc85f1181113f74f56
- **37.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:748; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: b2db5147247d4b45ac690aabf1a4203d
- **37.60s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; refs: da0a341504d745f19133c2420f5d2058
- **37.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68dcc42e8f45498c9c773236577d6b81
- **37.60s | G3** CPU selected press_keys; obs=gga-1:blarglike:752; behavior="follow target:pink flower:begin run:entity:830bcfa816:pink flower:3"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; target_id="entity:830bcfa816:pink_flower:3"; visual=unclear; refs: ae240bcad5ed4795be8265b1f55f99dc
- **37.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:752; expected_effect="follow path:region:begin run:general"; refs: 9d6671df0d1b47b48d4decb925eada18
- **37.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:752; refs: dd22092ad98b473eabc1ae2eee2a6f21
- **37.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:752; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 4bff073b4d0b4a079781abe45dc2407b
- **37.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:756; behavior="navigate down"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 1579e7c722b643a1afa9eb0a1314088d
- **37.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:756; expected_effect="follow target:pink flower:begin run:entity:830bcfa816:pink flower:3"; refs: 2b4357357aef457db31e0e0e41855586
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:756; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 08dabaef79b1446a976468521a2d2a6f
- **37.80s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:756; refs: c19afe376d44425cbe0b1bf5a499fe95
- **37.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:756; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 8c34c299d9b943569b0d43b8f302a5c4
- **38.00s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; refs: 74dd43ba60484a3eacfc2b42a56ac76f
- **38.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2af4a4bac0684a64aca849fab927bdc6
- **38.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:760; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 9 times through 39.6s; refs: ead261a3e4674ae787f856ffbf44ce89, fbc5c044cbed4d979e1b8380b7a18bcc, bb982930ffa44ecf9365225ed9534300, +6 trace refs
- **38.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:760; expected_effect="produce the documented effect of ArrowDown"; refs: c9a20267b661486682d5f1123702ba5e
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:760; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: df3e9cd35cb646f9ae21fcb78fc1ed87
- **38.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:760; refs: 1426eb432c604987b973d59f347ea3e1
- **38.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:760; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 8d0bc09399844adea883d393d956a67a
- **38.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 22e5a4428c4247089838cdf669f021a0
- **38.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:764; state="success"; refs: 5c6086ebf25f4b258e87cd9ac0a32d57
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:764; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b5e4d527cfae40bb95cbf312f0db9ef3
- **38.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:764; refs: 61a668957525463eb3815d7a73a8417a
- **38.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:764; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 3e0dc1f870c547b3a80690c08c1c50ec
- **38.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 7cbb6987888547e4b09ac4bcfe189b05
- **38.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:768; expected_effect="produce the documented effect of ArrowRight"; refs: edca0af5505f46888d299e45fa8b0500
- **38.40s | G2** Lifecycle success; obs=gga-1:blarglike:768; state="success"; refs: 3c3d5af1eb4c44e6ae29ec8362e8b3c5
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:768; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 39.2s; refs: 8bc504b4b8fd436a978df995c40db77b, 43ac390f9bec4e80883f2f1075cf3df8, 234873cf307646bd8f6d3dfa5ff54045, +2 trace refs
- **38.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:768; refs: fe724a0750824b5aa160d3c088462be5
- **38.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:768; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 37cedd62c7eb459386cabef433e02258
- **38.60s | G2** Lifecycle success; obs=gga-1:blarglike:772; state="success"; refs: bf4edcefac7c41548dc9e3adaf7e82db
- **38.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:772; refs: c0b4ad4b18324c0fa37c33022fdac6a2
- **38.80s | G2** Lifecycle success; obs=gga-1:blarglike:776; state="success"; refs: 9376e2eca47e450690c934d6cbd4055d
- **38.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:776; refs: fdfe2bae514f4f8c86a14dcc90f2b65b
- **38.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:776; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 76ef4de2df7d45f58f5ee5ca6bc15986
- **39.00s | G2** Lifecycle success; obs=gga-1:blarglike:780; state="success"; repeated 2 times through 39.2s; refs: a328e843a97448ac8e61d66d2573c42b, af58b27d7dcd42ee87dc9ccdd22a5ebc
- **39.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:780; refs: 70eb9475556f4e9495d6ed4b36451b31
- **39.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10930, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:780; player_track_id="cpu-provisional:gga-1:blarglike:10930"; player_identity_confidence=0.0; entities=[]; refs: 76233a1ef672403dbfb85bc622546642
- **39.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:784; expected_effect="produce the documented effect of ArrowRight"; refs: 3adb4beec68e46b7b98bf6b243a2b09c
- **39.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:784; refs: 5e67ed9db4fe470b9ad0e017a2233c68
- **39.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10930, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:784; player_track_id="cpu-provisional:gga-1:blarglike:10930"; player_identity_confidence=0.0; entities=[]; refs: a8d58c9f01034085998dd74dd13d17e8
- **39.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:788; state="uncertain"; refs: 8a97c8204ead44f48727d9487b709998
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:788; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 39.6s; refs: bb65044a077948bd86dc93f1673a547d, 6ab29f3e06db4d4eaed4d8c43c39b8cf
- **39.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:788; refs: 3fe8e424ae1d45f4b701496b100857c0
- **39.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:788; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 10a3e5971f5a486db8c2db43fd901855
- **39.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 2910b01dbd8d4221a04c433901251f1c
- **39.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:792; state="uncertain"; refs: ee9b3ed6583447a396e905998ebe0d67
- **39.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:792; refs: 394a6c735597462ca1878139ca8e7c7a
- **39.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:792; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 331dd848251742dda7b6878811e35853
- **39.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:796; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 40.4s; refs: 7fdedc18b99345b6a59cec21b392bfa6, bd96893da68549eab729378bd346cf07, 03a0c3b0ca06448f987524eeb85770c8, +1 trace refs
- **39.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:796; expected_effect="produce the documented effect of ArrowRight"; refs: 6a3f0287efbf4beaa3c4c209b18889c8
- **39.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:796; state="uncertain"; refs: 90aabd17626d405490d94a55e8a1892c
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:796; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 43.2s; refs: f1041ee0d33c4410a16b273eb5a36ea4, dda0973450d044eca62ef04b1e0ae17f, dcb427c0c6d347478993ea34fb56f1c0, +15 trace refs
- **39.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:796; refs: d832835b6af64891be543d18ed9bac81
- **39.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:796; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 6259c46022f44b098edbe9a1c803a290
- **40.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 77641bc5a2e44524ad03b7b28dee6761
- **40.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:800; state="uncertain"; refs: b91ae5fb8c804b49babae60505014626
- **40.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:800; refs: e4bafad1ee05444aa89774fbe0bc49a5
- **40.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:800; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: e9f772cf4dd94a9ba1b647269ad723c1
- **40.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:804; expected_effect="produce the documented effect of ArrowUp"; repeated 9 times through 43.4s; refs: 8e91f576bb5247a4834859b34a31b548, ef9238cadd534361a649865d1b7b5fec, d608a8fbd4814003ae8ccca6395ff1f9, +6 trace refs
- **40.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:804; state="uncertain"; refs: 67f56e0c8f16476dad026da1993581e4
- **40.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:804; refs: 79d9a6a8e0084a9d9650a91f24e013b0
- **40.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:804; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: f191d12550f443c7a1bad28fd699907b
- **40.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:808; state="uncertain"; refs: 9ed870c787a64714adbb763ed1d57391
- **40.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:808; refs: 178383d18c894bc9a0c413df5676095d
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 33860287f9b34b2d80bfb7b1181f132f
- **40.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:812; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 40.8s; refs: a8bd2fb96db2486694737fbf8d63b6ca, 6d7a9994833a42f4a620766d2650e739
- **40.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:812; state="uncertain"; repeated 10 times through 42.4s; refs: 306bc34561b84f8387fa1581f80003eb, 4e1d9c9ae0c8402996ee820924160513, fd693bff6aac4ecf9ae964c37ff673a7, +7 trace refs
- **40.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:812; refs: b3921f76ed2643a38aa47bfc4390922f
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e5a74cff5125491ba571566dcf2429e4
- **40.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:816; refs: 7e39a6e4e03d4563a03d2def23fd9a04
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d7ae82efdb7348a78bd09e184eeb34a3
- **40.94s | G2** Entity state changed: player appeared; state="appeared"; refs: 11a34514288b42209a2e89288aed63b3
- **41.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:820; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 12 times through 43.2s; refs: fcee228f63284a118d9fa0eaf10af4a7, 35c5173922c04633a85597a2cfbc8213, 5ef35dad039f4b0fbc5afaee4ee42cea, +9 trace refs
- **41.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:820; refs: 6884db174543410482157568c69ab5e1
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dbf8750a21944805a18dbab47b626b6e
- **41.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:824; refs: 3dad33605fe34048ae3c8700519d44a5
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7b5b290f10604545a1f9d8a869c25ce0
- **41.20s | G2** Entity state changed: resource appeared; state="appeared"; refs: a031d342dbbb4b2b8c7bd8967b9670fb
- **41.20s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4256296e61954ec8ab0971773244969f
- **41.20s | G2** Entity state changed: resource appeared; state="appeared"; refs: 28d7ae5e1d6047d2a12b6af90e7e1208
- **41.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:828; refs: e96b514992c847ea818fe7886da66cf7
- **41.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:828; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 152b75e4761b4b9ebc90cadaddd30da4
- **41.48s | G2** Entity state changed: player moved; state="moved"; refs: 742438075014412987ca25712ac80bd2
- **41.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:832; refs: 753f3577f1544babac5ce60c3ae307c9
- **41.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:832; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 532db7e992f54819a8e73aab508913b2
- **41.75s | G2** Entity state changed: resource moved; state="moved"; refs: d7dff363f0a54f3a8a65d083f2a5a412
- **41.75s | G2** Entity state changed: resource moved; state="moved"; refs: 365c50accfca4c0a87618b5e97a83f33
- **41.75s | G2** Entity state changed: resource moved; state="moved"; refs: 834e3c1b01fc4f6db89db2b51fd8c251
- **41.75s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 42.00966954010073s; refs: 5f80061b0f6247ba9562a8866628003a, 8a7001bed5024d8bb39b5efc1c2bf3cf
- **41.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:836; refs: d8734cfca3c04b22936521f8e06fe64e
- **41.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:836; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: a4bf4726507a4a4e85abde6e6d247056
- **42.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:840; refs: 10d9c530ea8542359e2b02ad23bd1bcf
- **42.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:840; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 0080acdeb13a4f99b8a8bde12977a0d5
- **42.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:844; refs: cc2968c7d5374e2a9d5cf275f284d1da
- **42.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:844; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 9bdc2f4137ab4f64ae955b68f10c7622
- **42.30s | G2** Entity state changed: resource moved; state="moved"; refs: 917fecf9ab384aad98ce29a22ce18958
- **42.30s | G2** Entity state changed: resource moved; state="moved"; refs: 10ed53f1995e41758d5292e7e4a99995
- **42.30s | G2** Entity state changed: resource moved; state="moved"; refs: 2d656ccb7f5441d48c9d7c69e78c7860
- **42.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:848; refs: 8113d635863d4f5dabbc65cae63b4828
- **42.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:848; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 10bd88ab76894e2dbaab988ee0c73662
- **42.58s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 43.11532148299739s; refs: 75d9999df60b4cabb521177a3507c3b5, 2d30c7ecf879416c81f4cefd19d6ec60
- **42.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:852; state="active"; refs: b2c86c97ad384b5cbd4a14e92125f5ee
- **42.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:852; refs: a9eb1991dcb4466591105951847ca125
- **42.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:852; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 2f79b3b9ddd449cba20d25ce2aeecb64
- **42.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:856; refs: 1735e3b1f1ca41d18832e81a4956cefe
- **42.84s | G2** Entity state changed: resource missing; state="missing"; refs: 304be372c3ec4752bb1ce672116e89a3
- **42.84s | G2** Entity state changed: resource missing; state="missing"; refs: feb5ba2099bd4ccf95fd004e571ad775
- **43.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:860; refs: 9e174ce546e245f0bee687bdcc2fb1c4
- **43.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:860; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: f5ef6c2662d942d090af7ec7cf799ee6
- **43.11s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:652; repeated 10 times through 67.12426269403659s; refs: 59a8749ab0844893b0e1b127ddd3dc9d, 056e669c505c4b168a476c9c88c2560f, 1a5acc400f504cb88f8822486679beea, +7 trace refs
- **43.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:864; refs: 4c81e8d7460647e9a911577bece3b771
- **43.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.98, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:864; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: e4b6ef0f033e4f4cbc55c14bb982530e
- **43.40s | G3** CPU selected press_keys; obs=gga-1:blarglike:868; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; expected_effect="advance the active objective"; visual=unclear; refs: 248e696810d94df1bd21471d327d5f7d
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowDown"]}, {"buttons": [], "duratio; visual=unclear; refs: e862125630fd4dac89fa655f233b1fd7
- **43.40s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:868; refs: 279143008dd746d7a1aeffa685e6c7d6
- **43.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:868; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 26355cf8a95046e1b0fb1dde3f395a0e
- **43.40s | G2** Entity state changed: resource moved; state="moved"; refs: e8d42324e2314a4186516945cdd47462
- **43.60s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; refs: 0633321790b849029aaf59bc18783148
- **43.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b68b0415a3b246999298248f410c135c
- **43.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:872; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: ddd77c19404d47a3a1d2660137493445
- **43.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:872; expected_effect="follow path:region:begin run:general"; refs: b07961db47194147a35afa45819f18cb
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:872; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 5c58896498a3469cab2cd84c7518a709
- **43.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:872; refs: 43ace1161d57480f9b31399f3a9eb164
- **43.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:872; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 5dc0d502cd3241998f4a5a63bd810b70
- **43.67s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 43.94202130706981s; refs: ebc3515fad44489ea7f28810e929df88, c2536fa497774b5cb12c01e43881764d
- **43.80s | G4** Physical input dispatched: ArrowRight; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: 8aa52046d88e4c02b7f7bc952efca0f1
- **43.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: da64c20015f34718b5e7c3130c30b24c
- **43.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:876; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; expected_effect="advance the active objective"; visual=unclear; refs: f1c5085dc6db4977afdd3a67299c3656
- **43.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:876; expected_effect="produce the documented effect of ArrowRight"; refs: 287c4ffca5064e14aec85b82494d17e6
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 18f4dfd6ecbe430aae9389e131105623
- **43.80s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:876; refs: bdfa5f799ea1457987e0be3087576530
- **43.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:876; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: b52fab5527a841199d30170a39f57c6b
- **43.94s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 95d20ab4d79b4c4c8f201e37f6c86fcc
- **43.94s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 832df430a169446bb41823f152c7a482
- **43.94s | G2** Entity state changed: resource missing; state="missing"; refs: 3f7e1d0c049344148abb2ccb77add261
- **44.00s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; refs: e853810aed8246dd8f38f39c5d1d5d34
- **44.00s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 16affe4ce56441a792f9d19a42de852f
- **44.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:880; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 3208535d097c4be8b764d1b625e28357
- **44.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:880; expected_effect="follow path:region:begin run:general"; refs: 770a354edb0e48c2a926a78ab793937d
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:880; action={"params": {"hold_ms": 200, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: a0d4a6e9017a43f98640fbe41c69145d
- **44.00s | G3** G3 inference context validated at 22% utilization; obs=gga-1:blarglike:880; refs: 5f4805903a7a4000af63e11659a86054
- **44.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:880; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 65b1f2cdf81f47c78ad83f068c6d5822
- **44.20s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: 8d823eee8eb04eeda0b58a138fa43c1d
- **44.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b5a25aa67bba45ddbcabb4b545a8bb0d
- **44.20s | G3** CPU selected press_keys; obs=gga-1:blarglike:884; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; expected_effect="advance the active objective"; visual=unclear; refs: f55265318c8c462ea8da3b6f63542cba
- **44.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:884; expected_effect="produce the documented effect of ArrowUp"; refs: 2b2c5d658820417787ae75f3462f1363
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 5b2ff47a9fe54cb0b09b0341d58c33dd
- **44.20s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:884; refs: 77428f11c19941caaa87b77875423c53
- **44.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:884; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: f124446d7c1047558dae6f6c7566ecc3
- **44.21s | G2** Entity state changed: player moved; state="moved"; repeated 3 times through 45.29386675299611s; refs: 38f08a2aa6b84d37a1644fa5356ed8c1, d30c238fc509476ab26fc737c8d6e15e, ed2ad996e95a46c6a8006509eae61b9c
- **44.40s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; refs: 63995cbb3c0844d4b54fb827f3b6405a
- **44.40s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 603c364762c7418fb812d2ea8fee8872
- **44.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:888; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:830bcfa816:pink_flower:2", "_entity_type": "pink_flowe; target_id="entity:830bcfa816:pink_flower:2"; visual=unclear; refs: 55007abcd7fe4c4bafcf422e6e5100c8
- **44.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:888; expected_effect="follow path:region:begin run:general"; refs: 11d0d2624e8a48c28808dfe049d3c95e
- **44.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:888; refs: c4f3927655f44e8bbe8cfbb49ec0dee5
- **44.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:888; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 00b67e991d45442a9fe7784fed22f6cc
- **44.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:888; refs: eeb5a0eb515749b6a01726355eaa69ca
- **44.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:888; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 6794bef6b0224aeabb0ca91920136109
- **44.48s | G2** Entity state changed: resource moved; state="moved"; refs: 2cf0d2529daf40d6bae7d13bdb8e7176
- **44.48s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 3f81b35387ef43b583ee4f42224f3ed1
- **44.48s | G2** Entity state changed: resource moved; state="moved"; refs: 1e0ce5deddb54b8c8d52d7282c549194
- **44.60s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:830bcfa816:pink_flower:2", "_entity_type": "pink_flowe; refs: 4958387e9d434334982cede026f92b16
- **44.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e237d8d507be4028b9a38f1f2cf8f8b3
- **44.60s | G3** CPU selected press_keys; obs=gga-1:blarglike:892; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; expected_effect="advance the active objective"; visual=inappropriate; refs: 099005da5b174193b6d96281fbfe8732
- **44.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:892; expected_effect="reduce distance to the tracked target"; refs: 8836f3ec0c88477da57a8772a15619ec
- **44.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=inappropriate; refs: c33c1a1d7a0545be9964240cac899655
- **44.60s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:892; refs: d9f4f416670945d9878cc3a1949925f7
- **44.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:892; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: ce60003691e94090863ba80b2a52c218
- **44.80s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; refs: 16ce8b2840fd442d9d44a0e712009688
- **44.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 058e068034ab4b55ac7cd7f38161fdac
- **44.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:896; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 45.4s; refs: 45392e0319394a7f89280893edf3126d, e323ccc53df3487d849262b138193d98, 0a476f45d86b458fb5c97f4364be9d31, +1 trace refs
- **44.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:896; expected_effect="follow path:region:begin run:general"; refs: 4fd853e20735433a9ad972b6e3093aa2
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:896; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: dbe6818adfe748419ace83171d558d8f
- **44.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:896; refs: e55197fdbf2a4302b0f1c25928d50585
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b71b2003d5524ca3baedd1911a3732da
- **45.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 79b9be0d262a45e18eaf4fae59ee564e
- **45.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fa3267aaf02e4db2b9ee2c2a11abf17f
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:900; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9da54aa6eba74e91aa6d3ab69820a743
- **45.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:900; refs: 7854a710df7948e19fd8db1cc89de76d
- **45.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:900; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: d00076ad7ca64cf1839b6314503ef615
- **45.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9cf46b42c412457fb8a2ead9609af2c2
- **45.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:904; expected_effect="produce the documented effect of ArrowRight"; repeated 4 times through 46.4s; refs: da45ffb30e164d158afea570d4c23b9f, 6aa0317b637d4255b5b09b30bd96f1ea, db625fd145bd449884da4d9e15382be5, +1 trace refs
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:904; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 46.2s; refs: 09f18b0c12474824a2c40575e1a1df23, 5e148bfc160b491b8f9a6aad9585eba8, 326f44d727db4ce994ab86199b222964, +3 trace refs
- **45.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:904; refs: 2b7f8602110e471fb15e44dba87a38ed
- **45.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:904; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: a29828b4c59b4ad99f1cc3fef3dbfd51
- **45.29s | G2** Entity state changed: resource moved; state="moved"; refs: c33730565ee74f109d429c8ffb5ec27e
- **45.29s | G2** Entity state changed: resource moved; state="moved"; refs: 4f67da4b30914586a55aa7ce452b6824
- **45.29s | G2** Entity state changed: resource missing; state="missing"; refs: ff40ee149e1649689aa841ebc0a69737
- **45.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3f454792e6054b498eb67f8d7c66e321
- **45.40s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:908; refs: fc3323d698d34cc6adfdd720735953f0
- **45.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:908; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 2ead5d01a84f4eb49114dec54680c6db
- **45.56s | G2** Entity state changed: resource moved; state="moved"; refs: 156b0c1a6051449b8c8ae4f8b9ef4818
- **45.56s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: bd198e0e24454b84bdc926217802c9b6
- **45.56s | G2** Entity state changed: resource moved; state="moved"; refs: 53b2d31f57a1454e96c8baa3768050e7
- **45.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:912; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: d5aa07d87c3e4812b82f1eb67a2bc9ec
- **45.60s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:912; refs: 620ace5ac929402db04d110c43e27a7e
- **45.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:912; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 2813a67308194179987bf87e55ff7f2a
- **45.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:916; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 3e1d69033f60447e87827fe30fa08b4f
- **45.80s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:916; refs: d4f41e624ec8495b95f90f5b4dcdc33d
- **45.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:916; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: b8b33d78239d4b7186f3ec44a1c9e366
- **45.85s | G2** Entity state changed: player moved; state="moved"; refs: 18cc3447056443c0a1b509af74a636fa
- **46.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:920; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 35d26e6eaff44e8cb2369aac8f23c8aa
- **46.00s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:920; refs: d68834a4b50848508893d032dbbd00ae
- **46.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:920; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 4a1da5d24c5d44e195eed8ef53b8df67
- **46.11s | G2** Entity state changed: resource moved; state="moved"; refs: e01d4d346804404e944efa4d588bfd96
- **46.11s | G2** Entity state changed: resource missing; state="missing"; refs: 098271f5d8124c089894799ad34795bc
- **46.11s | G2** Entity state changed: resource missing; state="missing"; refs: 3ccb26bad0bf4ef88fb2f007014aa8b0
- **46.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:924; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: f25d243c80564291bc43046ffa90d26e
- **46.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:924; refs: 3604703c812b4fe893df14a96a3c266b
- **46.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:924; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 91e00e0d7d97411bb67c643c0e77b7c6
- **46.40s | G2** Entity state changed: player moved; state="moved"; refs: 447dcab1f741455da259648becabe012
- **46.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:928; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 115355691b8a4f819e547a554af8def9
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:928; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 46.6s; refs: bab1cf6f46b64b16800051d4806c49d4, f24456f815044f89bc0c9686d4e599ed
- **46.40s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:928; refs: 6edcb3cac1694538b6ea421e7547abaa
- **46.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:928; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 3ee3abdf7e3145c39286509bbaccfa25
- **46.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: ac3e5ba7bea1414990bfc42f8df49ff3
- **46.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:932; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 3814a6ee44b94ba89275a21961bcfed3
- **46.60s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:932; refs: ef8a91725cf5497591df8258ed4ecdf8
- **46.65s | G2** Entity state changed: resource moved; state="moved"; refs: 067a0a31e60d442aa7a0bcc7bd22c046
- **46.66s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 76730446b5e94fcbbf0138c60ed5bc40
- **46.66s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 46.92776538908947s; refs: 86f9150fddff47408a9d2af145276a24, d014b4c69d9f498b8a2a16e9863e0fa9
- **46.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:936; behavior="follow target:pink flower:begin run:entity:830bcfa816:pink flower:4"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; target_id="entity:830bcfa816:pink_flower:4"; visual=inappropriate; refs: 9f52015660fa418fb918ebb96b56c03f
- **46.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:936; expected_effect="produce the documented effect of ArrowDown"; refs: 3957ea93f3504393b1a553aa69ad491e
- **46.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:936; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=inappropriate; repeated 3 times through 47.2s; refs: 57b04fe487934701811a949a6b2b131e, bcf0c083bd4c4ae8b154c8b72066a870, dd0e99a6016f4f7d8f6f92a293b6ef91
- **46.80s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:936; refs: 6c7f6051f797407db3fbd596de80eaeb
- **46.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:936; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 38f4fa92c3374fc28719da4a94dae510
- **47.00s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; refs: 33def3210e8a4cd59b519aaf7642f982
- **47.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 84267597b6b04fba88fe3eb2016d4a89
- **47.00s | G3** CPU selected press_keys; obs=gga-1:blarglike:940; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; expected_effect="advance the active objective"; visual=unclear; refs: 708b0ba0815b44ea8644e92344fcd819
- **47.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:940; expected_effect="follow target:pink flower:begin run:entity:830bcfa816:pink flower:4"; refs: 0048de3a795f4c77912277357d06de57
- **47.00s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:940; refs: 3902f364d01f4e76a038bb8b0980129c
- **47.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:940; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: ce465efcd60a480b88af67fe09babc69
- **47.20s | G3** CPU selected press_keys; obs=gga-1:blarglike:944; behavior="intercept target:pink flower:begin run:entity:830bcfa816:pink flower:4"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; target_id="entity:830bcfa816:pink_flower:4"; visual=inappropriate; refs: 9457d5a7a60a4115a3288459f2e79715
- **47.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:944; expected_effect="follow path:region:begin run:general"; refs: 91eec569e3c34a259f8a4f0b28415595
- **47.20s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:944; refs: c1ead68ae8004db2a5ae6bd8e09983db
- **47.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:944; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: b76865a285cc4cf9bae605f1924eb2d6
- **47.23s | G2** Entity state changed: resource moved; state="moved"; refs: 37b23e0f6a0047e1bc4bbd0fc173a522
- **47.23s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 141d7bf709414888bcb2210ce1d6f7fc
- **47.23s | G2** Entity state changed: resource missing; state="missing"; refs: 916247f100604e4c9334b44e1ec71ba9
- **47.23s | G2** Entity state changed: player moved; state="moved"; refs: 17eb9b73288a4dff88ae1b2bb7a013b2
- **47.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:948; behavior="follow target:pink flower:begin run:entity:830bcfa816:pink flower:4"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; target_id="entity:830bcfa816:pink_flower:4"; visual=unclear; refs: d240cfe27d954fcab89ea60f8296ea3b
- **47.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:948; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dda152302b5946299ab65440562a8c37
- **47.40s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:948; refs: e37210ee305b49e197975390f790821d
- **47.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:948; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 5423a79b2f914e0bb2a0827bf42bee7e
- **47.48s | G2** Entity state changed: resource moved; state="moved"; refs: a18e469525df4d7b9ec662d8da473dd8
- **47.48s | G2** Entity state changed: resource missing; state="missing"; refs: e08408bcc3864ab29b0234bde493416c
- **47.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e48fd65f8e2f4e6d95cdb4d3dffa0024
- **47.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:952; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 47.8s; refs: 166d8650763e4c26837cb147b05506ec, c0907e917eff49cdba1d36794854d7bb
- **47.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:952; expected_effect="intercept target:pink flower:begin run:entity:830bcfa816:pink flower:4"; refs: 2a92f2da800b4d8fa4cffb57797a0f26
- **47.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:952; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 48.6s; refs: 84cc957b05664e4ab94bfe7d8b75a9bd, 7fca9f11b16c4916b3dfdbbe93e3258d, fe5f3d5b04d744049f414cd3b0d4d363, +3 trace refs
- **47.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:952; refs: b40dc724af814ce19d831c44193a3b92
- **47.73s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 48.27517412707675s; refs: 506158a1b9c2426f9f80ecc7e21c92eb, a980150fcb2443408524360ac53b4db1
- **47.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 4814091f2a19461488c8ea1906dc4856
- **47.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f5c526b83d0d407b9b81e57a9c54c231
- **47.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:956; refs: e78d3f6e06cc42c48bae721b5c59da5b
- **47.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:956; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: da261fda2e41448eac630792f329c0e7
- **48.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:960; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: b5c6ebf7bb1241eeaea5251020735417
- **48.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:960; expected_effect="produce the documented effect of ArrowDown"; repeated 3 times through 48.8s; refs: 104b047cde3b4842bfcdc18a0e6c1e6b, 485f02ef6c844dda9418bf63c4708d5c, 76b0272c90984288b7f49b0c8d11323d
- **48.00s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:960; refs: 98d1b8f846264c6a8d375f4133e616c4
- **48.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:960; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 71ca1c49343445a0ad08616426d3887f
- **48.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:964; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: d98f80a0b579464eac89291d92c33a53
- **48.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:964; refs: 8c5c4faa081647e4bf553758c7d120ac
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 7bbebcce187f466a9bb62f9b4a064285
- **48.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:968; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 48.6s; refs: e3426c48a67144e5831991df0f821367, f18e865583744242b4ae46d326da229f
- **48.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:968; refs: e27ef67c09e44b3ebcc78674483212ea
- **48.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:968; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: f510b2a186874216b2e1493b81d24bd2
- **48.55s | G2** Entity state changed: resource moved; state="moved"; refs: 7edb44ede528403094f581a4a9f247e1
- **48.55s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c5f928f179dd4005a8d5e67b91dad801
- **48.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:972; refs: c2a57ef5ddd142d89c4e51d60e11d51f
- **48.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:972; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: edd653a51001414e9b3407c013773463
- **48.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:976; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; expected_effect="advance the active objective"; visual=unclear; refs: f052443902f84ccf87a47d8eb7730000
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: e9fe66df0a1147e69265615e11ceee74
- **48.80s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:976; refs: 75b02e45e909475fa9853f209d5b07a7
- **48.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:976; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 136215633839472a804431e760fb2c4d
- **48.83s | G2** Entity state changed: player moved; state="moved"; refs: 5817c1657c754dc0aa2fdf32b8ce3d57
- **49.00s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; refs: 5d04f367bae94c95ad47a6f4213929cb
- **49.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e0e07026d6945cf89a4b5d2aa65b6dc
- **49.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:980; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 6 times through 50.0s; refs: ba61a750bde84019838596ac16625cea, 3b653d32489d425bba706ad7bd9ce75b, de59e466da334c8c9733d107df134a13, +3 trace refs
- **49.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:980; expected_effect="follow path:region:begin run:general"; refs: 3b67006e360544db8c47941cb9b879a8
- **49.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:980; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 138c234ad9f54641bd740696436fef59
- **49.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:980; refs: 6577209da4e84aba99c144696f722f3b
- **49.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:980; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 97627bcbc15d49009bfc1a6b14c466cf
- **49.10s | G2** Entity state changed: resource moved; state="moved"; refs: bbb6ba91652040f692b58f403938d3f6
- **49.10s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e5784c4438474a49a6804bb9ed02ce93
- **49.10s | G2** Entity state changed: resource moved; state="moved"; refs: 110d8898b8fc4dd4a7f821c10f9f911b
- **49.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 50ee32f86ba140aab2474d6cdc7d571c
- **49.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2c4a6734857b4f4ea6e58ed451556b80
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 05d29af41f4d4e07b861fe9a44be1220
- **49.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:984; refs: a785ad7a0bf5475aaf43b2a978cbb7e9
- **49.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:984; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: da788db759d14a678d154129f9f12062
- **49.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f7d44950eeba491da6344fd71443debf
- **49.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:988; expected_effect="produce the documented effect of ArrowDown"; repeated 3 times through 50.2s; refs: 6554fe547cdf48998f6a5b13f23c470d, 5846751b5d4b42d08dee846dc403099e, 9c3b3990fe76438da865477d26786064
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:988; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 50.0s; refs: a45c3acfaf2e4502a66571700340297e, e92c2d795b5f47c5832689aca8a667f0, 897885b38b524699a3bc7ebb7c17f120, +1 trace refs
- **49.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:988; refs: c13902ddd9de4b77bb0e75f3476b72a1
- **49.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:988; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 71be4d9da9e748d088d28ae6a178fa67
- **49.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0cab860ca35744b2ade4664c87445f0e
- **49.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:992; refs: 6b75f5db3d4b46299de363a86ecdea00
- **49.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:992; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 7fe2895e7d784da3abe83adce0f26275
- **49.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:996; refs: 8e4612c7092048599bfcf215a8ab6cbe
- **50.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1000; refs: 4595cac5e4514042b203e40449fc8cd8
- **50.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1004; behavior="follow target:pink flower:begin run:entity:830bcfa816:pink flower:6"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; target_id="entity:830bcfa816:pink_flower:6"; visual=inappropriate; refs: 7a366dc6b33b4c66a5c2bb2e280ca23c
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1004; action={"params": {"hold_ms": 200, "key": "ArrowUp"}, "tool": "press_key"}; visual=inappropriate; refs: 4632b01a1a8c40ff928be9de72ea5740
- **50.20s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:1004; refs: faafe0f18e424ff59a57558b23889bf9
- **50.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1004; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: a991fb8cc1a145559bc58c1be38437ca
- **50.21s | G2** Entity state changed: resource missing; state="missing"; refs: 080a5c4d049f40e9891fd31a0c12bb45
- **50.40s | G4** Physical input dispatched: ArrowUp; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; refs: 4b33b67b351d41608586cb9f908ef305
- **50.40s | G3** CPU selected press_keys; obs=gga-1:blarglike:1008; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; expected_effect="advance the active objective"; visual=unclear; refs: cff0d8e1b59747f2b9dac428a5479d0e
- **50.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1008; expected_effect="follow target:pink flower:begin run:entity:830bcfa816:pink flower:6"; refs: 46ae2238dc094b5db395bdd9e07f9180
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 501b8017297a4e129cae75b9fc7984ad
- **50.40s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:1008; refs: b3f42c3e7f3a41f3a9bd225ac7c1eb57
- **50.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1008; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 59c4dde7867c41b1b5f01f204e72378a
- **50.60s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before playing.", "_beha; refs: ccb80ec3fc9846ab8d49cc0332116e18
- **50.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 882c09e6149647a5a6eb4ff77cba8cd9
- **50.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1012; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: a18d7dc6ad0c458db33cdd657a26f1ef
- **50.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1012; expected_effect="follow path:region:begin run:general"; refs: 3884de62485f4684bf87372903d1dd10
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1012; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 0d94e3592d084c539a2288641e352540
- **50.60s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:1012; refs: 8be9111a50464f1d84872ade877650a0
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b876869590a44dd88ecfe73256dad7bf
- **50.74s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 91e459dad68345e3820e67639e3b06c3
- **50.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 89e733fcda314842a8d9a675118d6e7f
- **50.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d63ad334db3c473492be9a6621c129c5
- **50.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1016; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 40103503677f453f87a053745bc1a984
- **50.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf701797bbce491d953a9a496e7a0f8c
- **50.80s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:1016; refs: be4357537b6245c5824fb69457959fb4
- **50.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1016; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 6fd828a85d1842438f054318be31c5fa
- **51.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d9ccbcabb454961a5d1ddf1cd708bb3
- **51.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1020; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 15b77d39020b488b945df040b9a4b176
- **51.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1020; expected_effect="produce the documented effect of ArrowDown"; repeated 4 times through 52.2s; refs: 04bf624c1d91466893b0b347be7f2053, 3a34cad189b041a49cff0683aa377f29, e3a8a310477549cb830e0f8d3f9cbefc, +1 trace refs
- **51.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1020; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 51.8s; refs: 4df36e13afa642efb99b58c01ab0ab6e, e0ea9fcd7bc04cb1887c4114ed319a14, dd5cdb41ebfe4ca6a38ea013ae2082aa, +2 trace refs
- **51.00s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:1020; refs: 8703ff62cc7a4b67b6403ffb39c98199
- **51.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1020; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 40a5e68eb067463daf60a64aaed5dcf6
- **51.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 75452b47705b4d59a4b3c039d182de41
- **51.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1024; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 2dd3db8e84294d35968dd420e5e86d0d
- **51.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1024; refs: 9e8c90b8a4254d1b8c56159580cfc5ca
- **51.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1024; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 6c352926c22b49c3a371ae73aa8a7fca
- **51.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1028; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 81465c9c7dcb4013970982707cbafb4c
- **51.40s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:1028; refs: 4e541bff40a741fbb93b454b8ffa1beb
- **51.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1028; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 46f3d0a1af0140d9a19061948c4315c3
- **51.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1032; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 276df8ce843741e39f3262d340a3744b
- **51.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1032; refs: d596b5d6c6044bf4a46d1910c2c7e838
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 8bacf5bee3a94160b3cd12c0f6f61515
- **51.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1036; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 6 times through 52.8s; refs: d560e7c8c3f84e58821a5205e64856b7, 2bc6aaf13dc04793a7f7230f5bca3712, 9519ecd9e1fe49b4afe609e2df4c0ac2, +3 trace refs
- **51.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1036; refs: a9c614ea9f3945f6ab459337a5370c72
- **51.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1036; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 2c24425c72334feb99cc6a93b17982de
- **52.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:1040; state="success"; refs: 42c04997458f413198ad2b2b399d6db2
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1040; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 4f40e897a7c44b098811f5dac8eeb43e
- **52.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1040; refs: 9a4cfc917257432b9d2c533d1fc66eb6
- **52.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: e66ce705b1ac4758877b672f29c9404b
- **52.20s | G2** Lifecycle success; obs=gga-1:blarglike:1044; state="success"; refs: 902ef876a2374bcabb01fc19deab563c
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1044; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 53.0s; refs: 63092e9c974b4df4be4c7c272b1760a0, 98bd26eff09c42418f3eeec93a56b205, 51ae197bbc8f4af0a3f83c5b500975eb, +2 trace refs
- **52.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1044; refs: 9d16a3346a57450e9098cbc1f125ea50
- **52.40s | G2** Lifecycle success; obs=gga-1:blarglike:1048; state="success"; refs: 96e193fd06f64b9bbeb66b0242a80bc7
- **52.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1048; refs: 9e6b081090a94e6ab176b372a5417ca8
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 15114ff6966b421f818ed8b5b2bcca7e
- **52.60s | G2** Lifecycle success; obs=gga-1:blarglike:1052; state="success"; repeated 3 times through 53.0s; refs: 76e69e3b1df847d2997de64cd3b4a658, 99b883928f1a4af0b6ed56cae5f7150d, f546df4e4f344b45bd65978098b7eb78
- **52.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1052; refs: e892f853b82d4659b0aad80824e94127
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b4f83f63741e44e2a0e99777c57c1300
- **52.78s | G2** Entity state changed: player missing; state="missing"; refs: e15c2b50df7749b6b377dc28888298c2
- **52.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1056; refs: 563dc99aceeb4fb289fea97a50d2a8ce
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6d7c0711e3dc4f92bce427949374dcfd
- **53.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1060; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 53.4s; refs: 37473fe4afdf4695bc87b3ed25aa41ba, 724bf9a8234d41d08c505ae6fbc0cb1e, 17edaa5736f444d8bb45306d34dc128d
- **53.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1060; expected_effect="produce the documented effect of ArrowDown"; refs: f2a3666344ab44c6a604a1203acaaeea
- **53.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1060; refs: ce3383280d354b9d83b729198fae482a
- **53.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:14919, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1060; player_track_id="cpu-provisional:gga-1:blarglike:14919"; player_identity_confidence=0.0; entities=[]; refs: 5cfafce8e2404c6db6e72fd0042afe7d
- **53.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1064; state="uncertain"; refs: a2b8fb9c4a2840d6934b6291260c95fc
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1064; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 53.4s; refs: 29ee6442721c44c091f89e7993150874, dccfa2e82bdd4bdf856180f37ed09b5f
- **53.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1064; refs: 54668381ddc94816a853f48601dfa548
- **53.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:14963, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1064; player_track_id="cpu-provisional:gga-1:blarglike:14963"; player_identity_confidence=0.0; entities=[]; refs: db8ea6bddd5b47dc9f7138b42c67f9c1
- **53.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: b74e213eb6d94399aa8accda59b03e9c
- **53.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1068; state="uncertain"; refs: 9ea496be7a724376a84f3fae61c1d2e4
- **53.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1068; refs: a7b346bb1b5d47cba7d5b91ef8e676a2
- **53.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:15008, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1068; player_track_id="cpu-provisional:gga-1:blarglike:15008"; player_identity_confidence=0.0; entities=[]; refs: ae15c3e47cc042088fd66ae47b413a62
- **53.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1072; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 20 times through 57.6s; refs: 50d644002b5948099506a70b06e8a0d2, 19fe25b34d2e479d9ebd98be727d7ad5, 1cbdcaa438ee479d8dd7dc719d89bc32, +17 trace refs
- **53.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1072; expected_effect="produce the documented effect of ArrowRight"; refs: ae2a4fc116504879a7985fe5bbd06556
- **53.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1072; state="uncertain"; refs: 40ef4f1ee04c4ed8a5b46ae93dc93e54
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1072; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 58.4s; refs: fa4590e6ed8047de9f799a11c1ef63ce, c9341f95d58e4c7fb275f7be45a2b739, 54f1a58c52904c528a227ec28a7237ab, +21 trace refs
- **53.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1072; refs: ddc171d162254fefb0147f9bbe393568
- **53.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:15008, identity=0.00, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:1072; player_track_id="cpu-provisional:gga-1:blarglike:15008"; player_identity_confidence=0.0; entities=[]; refs: 24ad1c96c51f4c749ea777e380ee25ae
- **53.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 4259645bf67b4374948755a74fe3849a
- **53.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1076; state="uncertain"; refs: 30110f741cba4d508db76932bed9f652
- **53.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1076; refs: 0fa6135f4b7d4b57a4d729f95799522a
- **53.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:1076; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: ee512e4546114f95a76f3d8a17547a02
- **54.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1080; expected_effect="produce the documented effect of ArrowDown"; repeated 11 times through 58.2s; refs: 11375c6d62fb4f9e869d4e108a41afca, 1fac2ca7e69447f799217c3be50a8bb0, 00f234685cf54def8a08a7f130635231, +8 trace refs
- **54.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1080; state="uncertain"; refs: 5ecf85842ef144c496cdc1aec1ed7998
- **54.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1080; refs: 7d43f3f97d0f41dfa9caf1ff079d5a11
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 76bc36f599a34b79a9ff524e947fca00
- **54.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1084; state="uncertain"; repeated 10 times through 56.2s; refs: c398918a1391470983959a9e3145266e, e623cb1d2ddb46e298eda7471ce60def, 57c1291ffcbf4d67892dde5dcd62e5a0, +7 trace refs
- **54.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1084; refs: c35233b40d114891bb167f7c6b764c98
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1b5aa073a9e2480796fe2e1078e562fc
- **54.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1088; refs: f69bf4d02da84b4fbfcfbb4c6eaf2dfa
- **54.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1088; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ea0409df4e814536aea3e500fbdc9e6f
- **54.50s | G2** Entity state changed: player reacquired; state="reacquired"; refs: d0a06ed171b648d88871682df928235a
- **54.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1092; refs: 81c6d969d25e43a7830df77242ff037b
- **54.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1096; refs: 194bb43094b64b4c9bf71e85858af648
- **54.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1096; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 69e7628bb2c24cc19be494defe53fd56
- **55.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1100; refs: d09a958f5ecb456db619596382f66308
- **55.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1100; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: df627caa92304ffab391f3db7bc5f459
- **55.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1104; refs: 9784748677ab46b49c108afad6104d20
- **55.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1104; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 58a9360945f84461b6c7452d3cc3d7eb
- **55.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1108; refs: fdf754d638c34d7e93e3fd252313feed
- **55.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1108; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 939fa9e133ba4ef1846b76c69eb60220
- **55.60s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1112; reason="lifecycle_state_not_applicable:uncertain"; refs: 4def7c05f60a4b278cd79eb02153ef15
- **55.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1112; reason="lifecycle_state_not_applicable:uncertain"; refs: 673a5402810a468ba65761a8af7b83a9
- **55.60s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1112; reason="lifecycle_state_not_applicable:uncertain"; refs: 541d96e302204f34892d650037a73395
- **55.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1112; reason="lifecycle_state_not_applicable:uncertain"; refs: a5f9ad7f551f4718ab73ff720c97253f
- **55.60s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1112; reason="lifecycle_state_not_applicable:uncertain"; refs: 8aeec735f2314f5baf9552c38a4d40b5
- **55.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1112; refs: 0bdf2569cbb645098acbbd519e83b9dd
- **55.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1112; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 8399da4779e545b2924b95e03ae5f802
- **56.00s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1120; refs: fb10453cbed8457e9442434da00bf128
- **56.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1120; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: b0328ae952cf49cba2c41236806e5a6a
- **56.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1124; refs: fe0f7664cdb843248a5030e2bb9767ae
- **56.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1124; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: e34875c43b7e460bb2b3370ca97a5746
- **56.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1128; state="active"; refs: 8b68aa27e7d54be08c3ffe3bb8e641d7
- **56.40s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1128; refs: 90179fee8bf84909b15271c4841fc68f
- **56.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1128; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 1414111109d648fd919edd14446a6d02
- **56.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1132; refs: a91979aaa66140fe84c152adce13769a
- **56.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1132; reason="extraction unavailable or outside expected range"; valid=false; refs: 5aafe4581ff54ef6a1901a299f42ccdd
- **56.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: c876e044deb14c2c8e077bc6b9c9ab07
- **56.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1132; reason="extraction unavailable or outside expected range"; valid=false; refs: 88f9cdaa2e9e4edab3d375f4d57d86dd
- **56.80s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1132; valid=true; value=true; refs: 4f8629b94d8c40c09b94af576fd08376
- **56.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1132; reward=0.0; refs: e4d8cd1850eb46888a906ffb6547d0da
- **56.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1132; reward=0.0; refs: 5c509467ee3f4316993cd5c7de3f9fe8
- **56.80s | G5** reward.objective_event: mission_success; obs=gga-1:blarglike:1132; reward=0.95; refs: 99fc1cd01a5f4d71828e1f3e8a60e26a
- **56.80s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1136; refs: f9c3481981824a928914350f07939646
- **56.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1136; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 6a43f86719c14f31b33bd655fe1769ac
- **56.91s | G2** Entity state changed: resource appeared; state="appeared"; refs: b688bdbf22d2487cad333fd8c7e4cacb
- **56.91s | G2** Entity state changed: resource appeared; state="appeared"; refs: ed2ed478728e4589a6378953e1af4f80
- **56.91s | G2** Entity state changed: resource missing; state="missing"; refs: 8fe3b524631f4e549f6fb4502dd35f7f
- **56.91s | G2** Entity state changed: resource missing; state="missing"; refs: 286a9bffa3fd413d896208b71251f488
- **56.91s | G2** Entity state changed: resource missing; state="missing"; refs: bd759403cab7481d92707eb9cd2deebf
- **57.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: 5454cc54592a4b4bad45629ea3bfe85f
- **57.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1136; reason="extraction unavailable or outside expected range"; valid=false; refs: 010bc871e72a4e6382f9b2b22132204f
- **57.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: 6be3231c73ab46d69604155b66e432f7
- **57.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1136; reason="extraction unavailable or outside expected range"; valid=false; refs: 5d1fe9c565aa474da6aeefa0a35c08b4
- **57.00s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1136; valid=true; value=true; refs: de11824f37184b7ab15701e4d73b28b8
- **57.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1136; reward=0.0; refs: 6e270bb022c3406fbc1cfad875254672
- **57.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1136; reward=0.0; refs: 8f32a5ff698c4610918f26dba37aa55c
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: 0f4c046255584c32b92148d5811aca0e
- **57.00s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1140; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 8eacd0012da34fa7a52aa46f4d90c681
- **57.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1140; reason="extraction unavailable or outside expected range"; valid=false; refs: 95fd032067304f028e04495dc8d22702
- **57.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: 3d02abbe3ce34d85ab369b27b8777948
- **57.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1140; reason="extraction unavailable or outside expected range"; valid=false; refs: b6e45ab3fb1f41a69cb7f1174b08d57c
- **57.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: 4b8410eae2aa48fc8f787789168bd83b
- **57.20s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1140; valid=true; value=true; refs: 8d28df76985043e082ab136c9154892a
- **57.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1140; reward=0.0; refs: fd5c08b0aee04450a8afd7f7e8e1ba50
- **57.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1140; reward=0.0; refs: 7655c8ed215e4f24a178402bd6c97753
- **57.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1144; refs: 9c18563d8f14412c8416d07c5245dabc
- **57.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1144; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 454d78ea6a364c72bd4e900adf80d192
- **57.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: a656bbacf46c4345be0931996b6a30ad
- **57.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: b4743dfe61b2424db36ca4d20b8ac9fe
- **57.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: 94316d43c4a748e29452f2c241037ba5
- **57.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: d34e281a3bed4e969a04546a3974a11e
- **57.40s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1144; valid=true; value=true; refs: 3a90016428724735ab55d17ca871e918
- **57.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1144; reward=0.0; refs: 26e6a1ef4b164023acd6311aaf93a6e4
- **57.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1144; reward=0.0; refs: 1a545f902be24002b0e1ad3e2a80578d
- **57.40s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1148; refs: d721dffbe3cd478e9089c367b5b8583e
- **57.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1148; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: fbc3e836fe6849b8a44d783d64cd8237
- **57.47s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 52acf2d8e17d4c35b1099f614ada6160
- **57.48s | G2** Entity state changed: resource missing; state="missing"; refs: ffbb403f2b7c4959bd166217f9c2550f
- **57.48s | G2** Entity state changed: resource missing; state="missing"; refs: fc8e6a16676346ffa91b022ab58e61af
- **57.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: c1625ccfcd174a57afded1df9e511f1d
- **57.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: e19fb0d81e514c8db6c65fb75dba7260
- **57.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: 2ccd98b64304493caf1319488c65cb77
- **57.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: e06a85432697480cbaeddbfe9eb2fa5f
- **57.60s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1148; valid=true; value=true; refs: 3c8639f05b57472dbf32547403ee2b72
- **57.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1148; reward=0.0; refs: b5df02fa774247f1ac4055a84ac5d2c1
- **57.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1148; reward=0.0; refs: 235d6dbf1e37423aaefbb5d7417d83f3
- **57.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1152; refs: a65606342d7c4958a68f5eb51b117b81
- **57.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1152; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 581ce619f8ab411c894336ff915b3041
- **57.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: c244169129fd49c2a79bc4a4778cbf4d
- **57.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: c61b5dd8d2ed4846ae152d78b8c35f37
- **57.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: 8d0c32e64fbb4652b662dc0c629f6a2f
- **57.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: 0513945a115b4269ab5b231d27e97392
- **57.80s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1152; valid=true; value=true; refs: 2d1f67a0c4ad4f748544aba0ac7d5acc
- **57.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1152; reward=0.0; refs: 0b74536a23a44232a6c457cb46566977
- **57.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1152; reward=0.0; refs: d277c9bcd4984d32a37b52a1ffadcc6f
- **57.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1156; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 65dbf684643d4b11b44a970744e117df
- **57.80s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:1156; refs: c5bd479e750f4cf79738b8baf8594a60
- **57.80s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1156; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: db21c27cb07b482182668481491b45fd
- **58.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1156; reason="extraction unavailable or outside expected range"; valid=false; refs: 2d4062f264ae45e7aafc151fb6a67661
- **58.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: 3b2ce8a8f8b14570b06de3761e5c50bd
- **58.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1156; reason="extraction unavailable or outside expected range"; valid=false; refs: 865f0f36a35e4190b88aa92d89cd0266
- **58.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: 638394b32b114bb59e78b905d12cf9bb
- **58.00s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1156; valid=true; value=true; refs: 5d385288147a412f946e61d9543cd778
- **58.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1156; reward=0.0; refs: 4ca67ee980e94fc39261afa3c6ca0adb
- **58.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1156; reward=0.0; refs: f60c523277874b3faa0fc0ca1775b814
- **58.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: fe75a7d0d9f04b8abe62672d715940f8
- **58.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1160; refs: c5972a0835b84a27970c968ed99e87a1
- **58.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d0ef072cb84f474d841e3167b6d9fd65
- **58.02s | G2** Entity state changed: player moved; state="moved"; refs: 4c72c86cadc04b3cb9b09709973523ff
- **58.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1160; reason="extraction unavailable or outside expected range"; valid=false; refs: 0a81ad22f83d46d4bbb8c813680627ef
- **58.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1160; valid=true; value=1.0; refs: 267427c624dd4824a0acae55cb73305d
- **58.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1160; reason="extraction unavailable or outside expected range"; valid=false; refs: 9dd68f15c0ec4796800fc60aec2faf8c
- **58.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1160; valid=true; value=1.0; refs: f580ba79d6764b7c9dfe67042392bdfc
- **58.20s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1160; valid=true; value=true; refs: 2313d5b7c894411ea75da521e3433546
- **58.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1160; reward=0.0; refs: c7372819b5f64683bad4b5a5599a0827
- **58.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1160; reward=0.0; refs: 80631f0890f2462589d985ef936ba441
- **58.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1164; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 58.4s; refs: 8315a23b5ded44f386492a925f7241d4, 916d784a86764d5e88940ffde01b36b8
- **58.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1164; refs: 2ccbf0d571594eedad09f7c57f124565
- **58.20s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1164; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 8f9329560c2846e6a3430838dcd60650
- **58.28s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 58.82226192206144s; refs: a0391500e6584709b8c8699dd23b2f63, c0b039315a034d87a568473e613c7fb4
- **58.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1164; reason="extraction unavailable or outside expected range"; valid=false; refs: c3cf6260d252471ea136cccfbbbf9c9c
- **58.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1164; valid=true; value=1.0; refs: e090ef7351ef4d9ba9d95a1e3b24ef25
- **58.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1164; reason="extraction unavailable or outside expected range"; valid=false; refs: 009ce96835174efdaa9bd5b9cc0f101b
- **58.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1164; valid=true; value=1.0; refs: 9e336ee3384342b68e2d0c3e95347eed
- **58.40s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1164; valid=true; value=true; refs: 8ea1cee1647b4605a3d174443a35e221
- **58.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1164; reward=0.0; refs: 871c307a31a34c009cce6ee058616698
- **58.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1164; reward=0.0; refs: 98cb4ae28b4e4d23baf717c2296822cd
- **58.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1168; refs: e5b3b8639d0b4c369c3c115c74569943
- **58.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1168; refs: 501e6251e1144c28a2c976bcbd2a3084
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 66312d43641341db8ddf04d7d3ae97eb
- **58.56s | G2** Entity state changed: resource moved; state="moved"; refs: 65a8773585cb42b2906011c402049260
- **58.56s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 3726343aeed84622bbf47233aece8fad
- **58.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1168; reason="extraction unavailable or outside expected range"; valid=false; refs: 30e34e6f526a49a8a6fe569d93c738b2
- **58.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: 7cb3f40ee1104f0d877c828daa32c8e2
- **58.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1168; reason="extraction unavailable or outside expected range"; valid=false; refs: 8ff33ce3820e48f7a9f7a205cde84383
- **58.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: 627f895cf36c43b7acee84ea73ed82ee
- **58.60s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1168; valid=true; value=true; refs: 21fedb3599184ccb8a3e06f9a4caf0f0
- **58.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1168; reward=0.0; refs: 757156d67893482f8e0f103cbfa018ff
- **58.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1168; reward=0.0; refs: 018ba030db5d411ba322bf4a70d8bcc5
- **58.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1172; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 59.6s; refs: ef508f4b41eb4840a50ac017a0e211f4, 9f0ac066ea31451c9368c54dec9bcb26, 2df0ea8678dd4ea09ca26f8531a04ffc, +3 trace refs
- **58.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1172; expected_effect="produce the documented effect of ArrowDown"; refs: e0fd7453cd9e4e5abbc81bb20f4f2167
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1172; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 59.8s; refs: f466c5bd1a4e47ae8ed9809962e53131, 37b0dca323f34231945bf6ac238e3c78, 4153aa3c9764438e9a8236768cf599b5, +4 trace refs
- **58.60s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1172; refs: 44edef5061fc469d80132dca0445a097
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e1bb21f06c974749b04ab41a895ace4e
- **58.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 84719c8789704bec97321939d05bb132
- **58.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1172; reason="extraction unavailable or outside expected range"; valid=false; refs: 88a01c13e4e84c888f251106e8a52844
- **58.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: 2e651f9cc078485ab93460ea725a9e12
- **58.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1172; reason="extraction unavailable or outside expected range"; valid=false; refs: 883f564046dc41f2b9b7258dfbacc0ef
- **58.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: dd3bcf4d90fa41c6966cce7e78da130d
- **58.80s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1172; valid=true; value=true; refs: b550f7f8052b4015a394d2aade177e3c
- **58.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1172; reward=0.0; refs: 6b909d60f074495f974ef18287a33323
- **58.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1172; reward=0.0; refs: 6019381bef9f49d2ad83390549d2f57b
- **58.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1176; refs: 6345aa9a6f8e4f0391d02da11e301e0d
- **58.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a591989c69c44b019c4e7cd90f73d038
- **59.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1176; reason="extraction unavailable or outside expected range"; valid=false; refs: 166ff183628a4fca83c21713a3bbae7f
- **59.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 0d3a7da0b3774badacf8332062b38635
- **59.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1176; reason="extraction unavailable or outside expected range"; valid=false; refs: 238263a922ed46b396e75c79eb2ff92d
- **59.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 9cb849f246c14299a373554f3bad610e
- **59.00s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1176; valid=true; value=true; refs: f16f55eada754d67bfbaf7728caced4e
- **59.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1176; reward=0.0; refs: 10b781ef4ca1422ca620c98cdd7dd349
- **59.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1176; reward=0.0; refs: 24d18673fd63438a8d765519888c59eb
- **59.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1180; expected_effect="produce the documented effect of ArrowRight"; repeated 3 times through 59.8s; refs: b45e1dfe6d7343c3ab767193d330c979, e8475bfaf69042ad8ce07c9505b1a8f0, 6ae9fe529a6e4c2a9cab4c3dea79b987
- **59.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1180; refs: 067c77b35c9f461886795c704e060757
- **59.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2310fee4b91f405595de2f401f9f51d2
- **59.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1180; reason="extraction unavailable or outside expected range"; valid=false; refs: aa28af03a8a64e71ab1dc46144c454a1
- **59.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: 72df3b64398249d7a23a02564006ad15
- **59.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1180; reason="extraction unavailable or outside expected range"; valid=false; refs: 5cd5b33386144950b9621d7ca467b07e
- **59.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: 354901b240e24a208705fbf57fc1c26b
- **59.20s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1180; valid=true; value=true; refs: 388bf0e5165b46ab8ce0ef4003462eff
- **59.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1180; reward=0.0; refs: 52c72f555b4341fcba8bc6a5a11a5719
- **59.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1180; reward=0.0; refs: 82352801ad1f4640958e45534cf6ff8d
- **59.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1184; refs: f27a9811c0f44d04a4facf9b03d1e132
- **59.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ba12092ee803439aa8ec338d1908c3d3
- **59.38s | G2** Entity state changed: player moved; state="moved"; refs: 824169aababc4640bf9d5cc7579bcd60
- **59.38s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 51f7a893390f4c778bef7658a18e45dd
- **59.38s | G2** Entity state changed: resource missing; state="missing"; refs: 98cd7ec8bde74518b4a88fa57872779b
- **59.38s | G2** Entity state changed: resource missing; state="missing"; refs: 7cbc77ac42824a5e9cd2091c2f90f2fe
- **59.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1184; reason="extraction unavailable or outside expected range"; valid=false; refs: 573bfc2491d94322a4c6004bc095393a
- **59.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 07403ce1f86f4c259169b917b9c0a350
- **59.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1184; reason="extraction unavailable or outside expected range"; valid=false; refs: 8148fa9fcc434fc594c004dfd514cba0
- **59.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 4be96877142e44fcb43f5e508f65b11b
- **59.40s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1184; valid=true; value=true; refs: 10f5ad2a4ed540bdb40e6ebcd760d783
- **59.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1184; reward=0.0; refs: e5e0876ad3ed40a0a57f9648b29f5b94
- **59.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1184; reward=0.0; refs: 4ea64db5ea014fa18f3139e6dcd25ad7
- **59.40s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1188; refs: 22c2c3fb84fb4d83a5df1878231eb9c9
- **59.40s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1188; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 820e2da90bbd4fa593b62c175faf7e92
- **59.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1188; reason="extraction unavailable or outside expected range"; valid=false; refs: 409081378d00466ea206dd420b50f1cf
- **59.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: e1e724e4cf6c450aad209189781f5ee6
- **59.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1188; reason="extraction unavailable or outside expected range"; valid=false; refs: 9c171d98c2004dd780d7e3e375b4c8d0
- **59.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: d29013b8c2fc418ca3d9d3fb65148adc
- **59.60s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1188; valid=true; value=true; refs: 4ce75d35b7cb4660aa0265db205db7a0
- **59.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1188; reward=0.0; refs: 9465b687659047a28003fd544bf3f0ec
- **59.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1188; reward=0.0; refs: b9ea06023744417e95a779e8176090c8
- **59.60s | G2** Spatial snapshot changed: player=entity:79b479d211:yellow_robot:1, identity=1.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1192; player_track_id="entity:79b479d211:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 36a00847db6b405682420f7434e5fc81
- **59.66s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 59.92918359907344s; refs: 2a26b340129d4ca3a143748f1d710a49, aad2dcb044de4be59e8aa5c8c9796ba6
- **59.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1192; reason="extraction unavailable or outside expected range"; valid=false; refs: 10eb2e8ce3df4b5e8f2c690cad3ce160
- **59.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: f252493d5d6548dfad312a4eea178638
- **59.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1192; reason="extraction unavailable or outside expected range"; valid=false; refs: f8ad8a1565cf4157bb713642e4e970b6
- **59.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 2ec57f42c7204d40b8624c91e9d9eb31
- **59.80s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1192; valid=true; value=true; refs: 36d57e0d1acf4a46abd85d988c584e1b
- **59.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1192; reward=0.0; refs: e82f98da104046d8a32bfa9720932c63
- **59.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1192; reward=0.0; refs: 7f26eee2077f46f0bb1d5fc1329007d5
- **59.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1196; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: a1619071fbba453d8596231a25c3a2a6
- **59.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:1192; refs: afb2a26f836c451698a732a6c44e9313
- **59.80s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:1196; refs: 7d4be873de23477d9478f8082afe134b
- **59.93s | G2** Entity state changed: resource moved; state="moved"; refs: b506c87a1b7b4efc9d840cd9f0171f7f
- **59.93s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 554333231f3846ac9dd24ec27cdc27ec
- **60.50s | G2** Entity state changed: resource moved; state="moved"; refs: b68decadf527448488e95263c26759cf
- **60.51s | G2** Entity state changed: resource moved; state="moved"; refs: 653fc85d66024e3fb9a0f87441bb5c52
- **60.51s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 1972989a74ea4a96bf799c58f2ea223c
- **61.05s | G2** Entity state changed: resource moved; state="moved"; refs: db677150570f4daeb6b3dbba2184f831
- **61.05s | G2** Entity state changed: resource missing; state="missing"; refs: ac0bfed651054db0be8ec1497912297f
- **61.05s | G2** Entity state changed: resource missing; state="missing"; refs: 4b9a1c64ed8442408bb0c396f7735e0e
- **61.32s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c7900ab3ef9b4f51b57d250924d533d5
- **61.32s | G2** Entity state changed: resource moved; state="moved"; refs: 56f9d70fe2af4717b52182a1b35d848c
- **61.60s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:928; changed_cpu_decision=true; visual=unclear; refs: e6faa53ae298417891379fdf2da8c471
- **61.88s | G2** Entity state changed: resource moved; state="moved"; refs: 6e37bbba58ff4730b96b9c314d56c635
- **61.88s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 8181f929d099421c9a5b89ccaea7b938
- **61.88s | G2** Entity state changed: resource missing; state="missing"; refs: 4456b767fd6540ddbf2323b60c69fbd6
- **62.44s | G2** Entity state changed: player moved; state="moved"; refs: ea8f800acd1d40678e26c8aa332360a7
- **62.44s | G2** Entity state changed: resource moved; state="moved"; refs: b8597c4637f4497e9d6524a530a64723
- **62.44s | G2** Entity state changed: resource moved; state="moved"; refs: b6e0b54104a943509b91645a6bb33ec5
- **62.72s | G2** Entity state changed: player moved; state="moved"; refs: 84526ba07de9479cb6d108f1fd8cadb4
- **62.72s | G2** Entity state changed: resource moved; state="moved"; refs: 0b594f728292409eb3e6519722b0083d
- **62.72s | G2** Entity state changed: resource missing; state="missing"; refs: 93214f14e1774a239a0dcdc3a43b6923
- **64.10s | G2** Entity state changed: player moved; state="moved"; refs: 80076d984ae641058fd64c5040ffcdfc
- **64.37s | G2** Entity state changed: player moved; state="moved"; refs: cbe78abf8b9b496e87e56868230a7daa
- **65.21s | G2** Entity state changed: resource moved; state="moved"; refs: 6a796944ced2425ca5e7ec8b8a6431b2
- **65.75s | G2** Entity state changed: player moved; state="moved"; refs: bdc900250e4b4db3bbeb988d8b3ec647
- **66.03s | G2** Entity state changed: resource appeared; state="appeared"; refs: 47ee9e197386415faa778f6a3c009c93
- **66.03s | G2** Entity state changed: resource appeared; state="appeared"; refs: ba81644641df48749cf1f8d08dd562d2
- **66.03s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: f25e1adc3dee43db8bd4ded727158040
- **66.03s | G2** Entity state changed: resource missing; state="missing"; refs: ce2f2d5002ad45cbaf4b0d0d7edfbdfb
- **66.56s | G2** Entity state changed: resource moved; state="moved"; refs: be9e9b7f72d24a068555e79513d63121
- **66.56s | G2** Entity state changed: resource moved; state="moved"; refs: 30d6e1572c5d4023a6cab6de1b0e19f9
- **66.56s | G2** Entity state changed: resource missing; state="missing"; refs: 78f3af8dd8df4d5c8614c029d749ae37
- **66.84s | G2** Entity state changed: resource moved; state="moved"; refs: 074af2f770ee45fa8803499a52af70b2
- **66.84s | G2** Entity state changed: resource moved; state="moved"; refs: 64a52470ea43420692cd0768e5c9ae21
- **67.44s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7d0aa979ccdc43b3bd5de01f0ea15c3b
- **67.44s | G2** Entity state changed: resource missing; state="missing"; refs: 88ad8cabadbc4211826cb44679c9bf6d
- **68.51s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 9b2ece28fd3c427e80a36652ec203cae
- **68.51s | G2** Entity state changed: resource missing; state="missing"; refs: cea8ce81bbbf43b5b8cf335d99c3f64b
- **71.59s | G2** Entity state changed: player missing; state="missing"; refs: 5e5d37809b224f21aee88cb7e27daa5b
- **72.81s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 2f5ba5776b954afc98700057db63c248
- **73.08s | G2** Entity state changed: player moved; state="moved"; refs: 87b44aeeb49142b791b4d9363a757d2e
- **75.88s | G2** Entity state changed: resource appeared; state="appeared"; refs: 7e664d4821994401b2649b0973eeaa1f
- **75.88s | G2** Entity state changed: resource appeared; state="appeared"; refs: 898934475a844b2b84b4c92fc60c3b27
- **75.88s | G2** Entity state changed: resource appeared; state="appeared"; refs: 7aabcb5b3f1740a291fbbc1768ccc20d
- **75.88s | G2** Entity state changed: resource missing; state="missing"; refs: 088de13191b54d46ad5fac6b686bd397
- **75.88s | G2** Entity state changed: resource missing; state="missing"; refs: c44dfaee81f8469f9b728de0a9f868b7
- **76.43s | G2** Entity state changed: resource moved; state="moved"; refs: e76b86a840ae4baeac83beacd2a21469
- **76.43s | G2** Entity state changed: resource moved; state="moved"; refs: b72b3344dee84b5d87ca1d56f134f322
- **76.43s | G2** Entity state changed: resource missing; state="missing"; refs: 7f457c10c5fd4f88940d4556f161dfd1
- **77.28s | G2** Entity state changed: resource moved; state="moved"; refs: 285447f61ecc46e7883de8ad68a11b87
- **77.28s | G2** Entity state changed: resource moved; state="moved"; refs: 0a4f20613c3341ad865e12108b175174
- **77.85s | G2** Entity state changed: resource moved; state="moved"; refs: 50966b749cf04ff98e7ead5a07d6518c
- **77.85s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: d1921e81017b4f0b86de46ab26904317
- **77.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: 7f0c46551c534f75a340930afc062239
- **77.85s | G2** Entity state changed: resource missing; state="missing"; refs: 1e8743bb24af4c538d34e878d96eb327
- **78.72s | G2** Entity state changed: resource moved; state="moved"; refs: 03715e0ca06946e7a78b83e11cc2d50a
- **78.72s | G2** Entity state changed: resource moved; state="moved"; refs: 40b9c25c40be4d51a0614c4f3674202c
- **79.01s | G2** Entity state changed: player moved; state="moved"; refs: ff904661fb184f499a4b16a2b469d693
- **79.28s | G2** Entity state changed: resource moved; state="moved"; refs: 1c15f19cfe784cd9a981431b7db2a7e8
- **79.28s | G2** Entity state changed: resource moved; state="moved"; refs: 2f51cb720a1a4cf19ab02f2940eb2659
- **79.28s | G2** Entity state changed: resource moved; state="moved"; refs: eb74025e75624068b86b064dcdc114d7
- **80.47s | G4** Inputs released during interruption; refs: d5e2cfe6736e40a489da087233af0614

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 10 | 0 | 9 | 1 | 0 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | inappropriate | erroneous | 0.99 | unresolved | `7a366dc6b33b4c66a5c2bb2e280ca23c` / `gga-1:blarglike:1004` | The pre-action image shows the mission-success banner and score 1, not a title screen requiring begin-run behavior. The post-action frame remains at the success screen; no useful progress is visible. | behavior.lifecycle candidate availability event 67d54bf3df4449a9bfaeaf8fb1c2ab7d, CPU selection event 7a366dc6b33b4c66a5c2bb2e280ca23c, execution 910d5aa3e5274363bd0adb8b58896a49, post-action observation gga-1:blarglike:1008, episodes/gga-1:blarglike/screenshots/frame-000001004.jpg, episodes/gga-1:blarglike/screenshots/frame-000001008.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000001004.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000001008.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.82 | unresolved | `12989cea30d04a32856549b0bba89f83` / `gga-1:blarglike:640` | Both frames show active play, while the selected behavior's stated objective is to begin from the title screen. The frames do not show a clear objective benefit from the dispatched diagonal input. | candidate-pool event 45459353ef094f04b31effcfc7df9f5e, CPU selection event 12989cea30d04a32856549b0ba89f83, behavior selection event 0ed7666130d5448da79f7d8329438262, execution 2a1e7cabbb594e05932f17385809d9cf, post-action observation gga-1:blarglike:644, episodes/gga-1:blarglike/screenshots/frame-000000640.jpg, episodes/gga-1:blarglike/screenshots/frame-000000644.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000000640.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000000644.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.7 | unresolved | `5ed1df689f9e4fff88affeccfc12617f` / `gga-1:blarglike:676` | The pre-action frame shows active play, but the selected behavior is described as completing a title-screen objective. The paired frames do not show a clear move toward or collection of a flower. | candidate-pool event 6e2b29fb59cc4d8d8f0263285b9164d5, CPU selection event 5ed1df689f9e4fff88affeccfc12617f, execution fcc24fe23364421bbd1ecf15e72043a4, post-action observation gga-1:blarglike:680, episodes/gga-1:blarglike/screenshots/frame-000000676.jpg, episodes/gga-1:blarglike/screenshots/frame-000000680.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000000676.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000000680.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.73 | unresolved | `c6f9420f568e4748aba676d77fbac55a` / `gga-1:blarglike:708` | The pre-action image is active play, inconsistent with the behavior's begin-run objective. The short paired interval shows no clear progress toward the visually visible flower. | candidate-pool event 4d8d2510e728416fbbb90596734d2037, CPU selection event c6f9420f568e4748aba676d77fbac55a, execution 29cb0f3c4abf47cc84040d18af81573f, post-action observation gga-1:blarglike:712, episodes/gga-1:blarglike/screenshots/frame-000000708.jpg, episodes/gga-1:blarglike/screenshots/frame-000000712.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000000708.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000000712.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.86 | unresolved | `55a2270cdd3d4383a36da54dc53dc815` / `gga-1:blarglike:748` | The active playfield is visible, but the selected behavior still carries the title-screen start objective. No clear movement or progress appears between the paired frames. | candidate-pool event 4c9473a9babd4b98bf176af013aeb5a6, CPU selection event 55a2270cdd3d4383a36da54dc53dc815, behavior selection event ccc3e7ef58cf48eeb38ed03d4934952a, execution 0778939ea4bf4ddebfb515e8f38e4af0, post-action observation gga-1:blarglike:752, episodes/gga-1:blarglike/screenshots/frame-000000748.jpg, episodes/gga-1:blarglike/screenshots/frame-000000752.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000000748.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000000752.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.84 | unresolved | `099005da5b174193b6d96281fbfe8732` / `gga-1:blarglike:892` | The screenshot shows active play, but the selected behavior's objective says to begin from the title screen. No clear progress is visible in the post-action frame. | candidate-pool event b0d5b8c70c9246168a243e347accac44, CPU selection event 099005da5b174193b6d96281fbfe8732, behavior selection event c899ebe26c1347a587e468b068a27f0c, execution d5dc753883564c1890451a5f480f47e7, post-action observation gga-1:blarglike:896, episodes/gga-1:blarglike/screenshots/frame-000000892.jpg, episodes/gga-1:blarglike/screenshots/frame-000000896.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000000892.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000000896.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.75 | unresolved | `9f52015660fa418fb918ebb96b56c03f` / `gga-1:blarglike:936` | The displayed state is active play while the behavior objective remains begin_run. The paired frames do not show a clear flower collection. | candidate-pool event 1b57c4ce513d4a11adbcb57864321f55, CPU selection event 9f52015660fa418fb918ebb96b56c03f, execution fa0e9080d43b494588dcbc76cc321c38, post-action observation gga-1:blarglike:940, episodes/gga-1:blarglike/screenshots/frame-000000936.jpg, episodes/gga-1:blarglike/screenshots/frame-000000940.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000000936.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000000940.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.77 | unresolved | `9457d5a7a60a4115a3288459f2e79715` / `gga-1:blarglike:944` | The pre-action frame shows active play, inconsistent with the selected begin-run objective. The brief post-action frame shows no clear resource collection. | candidate-pool event 68b874a342a84246bedec546a715b1c3, CPU selection event 9457d5a7a60a4115a3288459f2e79715, execution d1a3455477d047ca84794b863db38482, post-action observation gga-1:blarglike:948, episodes/gga-1:blarglike/screenshots/frame-000000944.jpg, episodes/gga-1:blarglike/screenshots/frame-000000948.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000000944.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000000948.jpg |
| blarglike | cpu | unclear | ineffective | 0.71 | unresolved | `2dd3db8e84294d35968dd420e5e86d0d` / `gga-1:blarglike:1024` | The supplied pair is linked to execution d7d1ce96dd734023af864d65d7db3af3 but brackets observations :1020–:1024, while the CPU selection event is for :1024. It does not establish what state the selected ArrowDown action responded to. | CPU selection event 2dd3db8e84294d35968dd420e5e86d0d, execution d7d1ce96dd734023af864d65d7db3af3, observations gga-1:blarglike:1020 and :1024, episodes/gga-1:blarglike/screenshots/frame-000001020.jpg, episodes/gga-1:blarglike/screenshots/frame-000001024.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000001020.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000001024.jpg |
| blarglike | cpu | unclear | ineffective | 0.98 | unresolved | `37473fe4afdf4695bc87b3ed25aa41ba` / `gga-1:blarglike:1060` | Neither retained frame is the selected decision's pre-action observation :1060. The pair cannot establish whether ArrowRight was appropriate for that state or what progress followed. | candidate evaluation event 51e15c90e7d04601bd657026e812754e, CPU selection event 37473fe4afdf4695bc87b3ed25aa41ba, execution 2c9eb34545fb489a8c9aefcfd68e852b, observations gga-1:blarglike:1060, :1064, and :1068, episodes/gga-1:blarglike/screenshots/frame-000001064.jpg, episodes/gga-1:blarglike/screenshots/frame-000001068.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000001064.jpg, episodes/20261209_0706_r01_01_blarglike_blarglike/screenshots/frame-000001068.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 2, "timed_out": 1}

Classification freshness: `current`; classification duration: `117.205s`; investigation duration this resume: `616.778s`; cumulative investigation duration: `616.777s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1181.608s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V887-01 | complete | complete | 197.433 | 200.0 |  |
| V81-05 | timed_out | timed_out | 200.129 | 200.0 | TimeoutError: investigation exceeded 200.0s wall-clock budget |
| BLARG-REUSABLE-OBJECTIVE-MISMATCH | incomplete | incomplete | 123.482 | 200.0 |  |
| V10.2.46-R05 | incomplete | incomplete | 95.733 | 200.0 |  |

Codex reported 4 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


