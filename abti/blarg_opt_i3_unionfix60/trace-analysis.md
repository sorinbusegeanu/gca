# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.17", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 21.22731995768845, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `16a214d970974799b9d725760ad91a9b` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `61e7e589811649be8d2f1bef7211c1d4` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `63e3057559bc4d278ac2ed09dda67402` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4563cd97531f409aae9b3e8be78b6acb` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e7a3df8716224b30a234f01bf68e2919` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `53f2535bb2eb455b8ccd1614bccf62e5` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8d74117a1aea4cedaef1db4026ad303b` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a290346fe19d4da38836c6dc50bb717d` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e75b5add0ccb4f139b854d17288d42e5` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3531c90585564b778ad5382cd74577b6` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `93a679fb192b4929bb8907f060533137` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5f99c937b8a143efa318595fe8aa3d18` at `2.6s`.

### S-02 — Input-grounded player identity evidence: WARNING
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 0, "physical_input_events": 274, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `18fada28194c4d26945fb73cbd2d9224` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2c42438198f94c64869edd03748970aa` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3c41ab3930b54f43b709ebafbc3840fa` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `55334fb658be4d3d8a9bd6fba4ff5197` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9a0f4696236d4b799c716c89522fb251` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `82ae538036c142b9a1f62b6efbbef1d6` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `939453e7ae55499aa2a0cc92d1088958` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c23e96fd0b544d9c895c2348984f98c0` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ab2d3a1a786541adab327f2ea18f0922` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b344a09738e249d7911699cac2c60a3b` at `3.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `57a49bc5252e4726ad509aa27cee563a` at `3.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fd722715a6614ca79b5de2355b99b48c` at `3.8s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "blarg_opt_i3_unionfix60_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.16"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5928, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 5, "samples": [7.874918014043942, 25.210524082067423, 16.853276239940897, 5.678394580958411, 5.024456102051772]}, "macro_acceptance_attempts": 3, "macro_compilation_attempts": 3, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 3, "macro_typed_compilation_successes": 3, "macro_validation_attempts": 3, "macro_validation_successes": 3, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 3, "macros_interrupted": 0, "macros_rejected": 3, "model_calls": 6, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 3, "macro_scene_or_episode_invalid": 3}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2529, "prompt_tokens": 112005, "total_tokens": 114534}}, "bytes_written": 17654269, "dropped": 0, "dropped_essential": 0, "events": 5866, "finalized": true, "flush_complete": true, "flush_duration_s": 4.630698822438717e-05, "instrumentation_overhead_s": 0.7835715240798891, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.17425072425976396, "total_instrumentation_overhead_s": 0.7835715240798891, "trace_bytes": 17654269, "trace_writer": {"bytes_written": 17654269, "dropped": 0, "dropped_essential": 0, "events": 5866, "flush_complete": true, "flush_duration_s": 4.630698822438717e-05, "instrumentation_overhead_s": 0.7835715240798891, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.17425072425976396, "total_instrumentation_overhead_s": 0.7835715240798891, "trace_bytes": 17654269, "write_errors": 0, "writer_busy_s": 0.6039976836182177, "writer_terminated": true, "written": 5866}, "write_errors": 0, "writer_busy_s": 0.6039976836182177, "writer_terminated": true, "written": 5866}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.078139, "p95_s": 0.0857, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.013541697885844256, "p95_s": 0.01675094896927476, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.11256, "p95_s": 0.1302, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b6e7c3abafa34b04b773fe5d5888a5db` at `81.51787085097749s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.86785257991869 s; successful requests 191/191; stage samples 760.
Value: `{"recommendation_age_s": {"count": 187, "mean": 0.7142967043430818, "p95": 0.86785257991869}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 187, "mean": 0.7142967043430818, "p95": 0.86785257991869}, "inference_s": {"count": 191, "mean": 0.40774717385983045, "p95": 0.4365525529719889}, "preprocessing_s": {"count": 191, "mean": 0.014142597116729858, "p95": 0.029029013006947935}, "queue_s": {"count": 191, "mean": 0.14632367837627988, "p95": 0.2685361009789631}}, "submitted": 191, "successful": 191}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 10, "cpu_agreement": 0, "dispatched": 197, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 187, "selected": 158, "visual_view_counts": {}}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 274, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 298, "cpu_suppressed_by_lifecycle": 25, "dispatched_actions": 274, "effective_actions": 279, "physical_inputs": 274, "selected_action_decisions": 279, "selected_decisions": 298}}`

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
Value: `{"deadline_comparisons": 5, "games": {"blarglike": {"count": 5, "median_s": 7.874918, "p95_s": 25.210524}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 35.580004440038465}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.39730639730639744, "lifecycle_s": 59.4, "observed_s": 23.60000000000001}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 6, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 35.580004440038465}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 35.3153349669883, "first_observation_id": "gga-1:blarglike:8", "objective_request_delay_s": 10.026251809904352, "provisional_before_first_decision": true, "validated_objective_delay_s": 35.312793446937576}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike/trace.jsonl` event `3724d1b09e6241a4b05ed4f479714b9d` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 65, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike", "guidance_event_id": "b09a1e9d311b40ee81c7ca852fedf7a2", "guidance_request_id": "689e5b61cb3b44c089b9a0bb2532ea31", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike", "guidance_event_id": "6b8759fc49c0497d8411e19f6f1aa0cd", "guidance_request_id": "689e5b61cb3b44c089b9a0bb2532ea31", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike", "guidance_event_id": "e91bcd55b7aa4af1a58e9c91268fbd20", "guidance_request_id": "689e5b61cb3b44c089b9a0bb2532ea31", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike", "guidance_event_id": "3af15aa7122a4c3bb6811130b0f32b98", "guidance_request_id": "689e5b61cb3b44c089b9a0bb2532ea31", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike", "guidance_event_id": "87da13cbbc124270b212ee6632ecc44b", "guidance_request_id": "689e5b61cb3b44c089b9a0bb2532ea31", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b09a1e9d311b40ee81c7ca852fedf7a2` at `26.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6b8759fc49c0497d8411e19f6f1aa0cd` at `27.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e91bcd55b7aa4af1a58e9c91268fbd20` at `27.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3af15aa7122a4c3bb6811130b0f32b98` at `27.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `87da13cbbc124270b212ee6632ecc44b` at `27.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ed89dae55ec246f4b843de644f1c6a59` at `27.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `db06594be4554bcba2d86cc673c12dce` at `28.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `949cfcbafa6648b2a854c5cab6da6fec` at `28.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `48ec435d8b454e7f8d05633ab705a134` at `28.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ae7e2dbbddbb4580b4bf37f5dc8bdc91` at `28.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `daf4233f767642fea85fd5db429288cd` at `28.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c450fe5d9c0440dda4b060cbc05aaa05` at `29.0s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 14}`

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
Value: `{"leaks": 0, "reward_records": 15}`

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
Value: `{"context_reuses": 0, "events": 285, "malformed": 0, "scene_transitions": 0, "trial_events": 285}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 219.337 | 0.008807830960605443 / 0.011196034029126167 | 298 / 0 | 273 / 25 | 0 | 0 | 273 / 0 | 274 | 0.23912665072104547 / 0.26037532300688326 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 191 | 140.582 | 0.4220939185994516 / 0.4493709719972685 | 191 / 0 | 158 / 29 | 29 | 0 | 10 / 10 | 197 | 0.24039182498008674 / 0.26218890002928674 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 187 (100.0%) |
| Strategic LLM | 6 | 4.416 | 12.1283138 / 25.210524 | 4 / 1 | 2 / 0 | 0 | 0 | 2 / 1 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 1 (16.67%) / 5 (83.33%) |

Physical execution owners (from confirmed action feedback): {"cpu": 274}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.008807830960605443 / 0.011196034029126167 | 298 / 0 | 273 / 25 | 273 / 0 | 274 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 191 | 0.4220939185994516 / 0.4493709719972685 | 191 / 0 | 158 / 29 | 10 / 10 | 197 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 187 (100.0%) |
| Strategic LLM | 6 | 12.1283138 / 25.210524 | 4 / 1 | 2 / 0 | 2 / 1 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (16.67%) | 5 (83.33%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/187 | 0.0% | no attributable action-effect or objective-progress evidence (158); recommendation rejected without an execution outcome (29) |
| Strategic LLM | 1/6 | 16.7% | no accepted, applicable guidance influence record (4); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 95 / 1 | 133 | 133 | 2.0 | 0 |
| 30.0–60.0 | 150 | 96 / 3 | 141 | 141 | 0.0 | 0 |
| 60.0–81.51821974595077 | 0 | 0 / 1 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `2208e27caf1048be80bb8134c7192e1c` |
| 1.2 | 0 | 0 | 0.0 | 0 | `e6230f3523224a099750c35e35368452` |
| 2.2 | 1 | 1 | 0.0 | 1 | `ff12032a15e74f08a5c99450beab388a` |
| 3.2 | 1 | 1 | 0.0 | 0 | `65c3746591d7451bb68da55885c2c265` |
| 4.2 | 1 | 1 | 0.0 | 0 | `6a0b165f43a343d2a7aa8272128c1982` |
| 5.2 | 1 | 1 | 0.0 | 0 | `f2b059df4cf642f58b1a4dc7b8bbf6ce` |
| 6.2 | 1 | 1 | 0.0 | 0 | `9330f78b61ba46778f5cc9c6812412f1` |
| 7.2 | 1 | 1 | 0.0 | 0 | `5fb4790ff46345cf906e3fd0f5f02e11` |
| 8.2 | 1 | 1 | 0.0 | 0 | `2ed083137b1148b88b2e4932f1b57535` |
| 9.2 | 1 | 1 | 0.0 | 0 | `fbe274fb93a04a0c85bf50f672f8e2df` |
| 10.2 | 1 | 1 | 0.0 | 0 | `736a156c1c884531b9ba21178a32ab26` |
| 11.2 | 1 | 1 | 0.0 | 0 | `617308a798e94ba0baaa365377b98a55` |
| 12.2 | 1 | 1 | 0.0 | 0 | `1e323f2d7f1944d198a742d6359b0f84` |
| 13.2 | 1 | 1 | 0.0 | 0 | `25c38f1a73224e09b5848993848994df` |
| 14.2 | 1 | 1 | 0.0 | 0 | `e6e000a11756487b8f04fbb267d371e0` |
| 15.2 | 0 | 1 | 0.0 | -1 | `61ef2dd571274e108c0d8d6a4bde3cdc` |
| 16.2 | 1 | 1 | 0.0 | 1 | `9dfcb1948de743f7a38ce3542dc5f96e` |
| 17.2 | 1 | 1 | 0.0 | 0 | `4ab88d583dd64d5a88eb602cabcdef45` |
| 18.2 | 1 | 1 | 0.0 | 0 | `dc4323ef2a6f4b828f3855b697fd1c05` |
| 19.2 | 1 | 1 | 0.0 | 0 | `ac42c12915b64d148b173205993570fe` |
| 20.2 | 1 | 1 | 0.0 | 0 | `1b6b48f6116d479bb047085b5fa671c9` |
| 21.2 | 1 | 1 | 0.0 | 0 | `1d7543895c954e8ca1882e582525a1e6` |
| 22.2 | 2 | 2 | 0.0011098779134295228 | 1 | `c78f3de3133647a9b4e7039caf52d1bd` |
| 23.2 | 2 | 2 | 0.0011098779134295228 | 0 | `0aec900a575c4ab6a8525e6625f722df` |
| 24.2 | 2 | 2 | 0.0011098779134295228 | 0 | `03ce939a395b4c7a82877ab5a4c5d601` |
| 25.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f605f77268e64847bf4e88a515792029` |
| 26.2 | 2 | 2 | 0.0011098779134295228 | 0 | `04a6825edcf542fb8fabc4a2b4b4d4d3` |
| 27.2 | 2 | 2 | 0.0011098779134295228 | 0 | `bbeacdadb9f84f72a67430a0dd0660fa` |
| 28.2 | 2 | 2 | 0.0011098779134295228 | 0 | `4888a9d99a194d4fbb9047d8f992cfe3` |
| 29.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d259d5f1ecc947238e5c93912ad0f26a` |
| 30.2 | 2 | 2 | 0.0011098779134295228 | 0 | `1794803fdf4049a69631ca4c33ca3121` |
| 31.2 | 2 | 2 | 0.0011098779134295228 | 0 | `fd4ffe5547f64804ba8ac64b144b604e` |
| 32.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a1fdb3bced9944ba846fa78d2f36dbe4` |
| 33.2 | 2 | 2 | 0.0011098779134295228 | 0 | `21bb28eb5ab04a2e93066f88cf562cc6` |
| 34.2 | 2 | 2 | 0.0011098779134295228 | 0 | `69c185df1ee943c0811a9a44c01c2410` |
| 35.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ee190bad8b01443885217296139abb6c` |
| 36.2 | 2 | 2 | 0.0011098779134295228 | 0 | `303cd76fa96a4532becc89b83d906c97` |
| 37.2 | 2 | 2 | 0.0011098779134295228 | 0 | `1bc0aa7f71064a0aa2cff828991cd08e` |
| 38.2 | 2 | 2 | 0.0011098779134295228 | 0 | `b98714592be34e218212d2f875f9259a` |
| 39.2 | 2 | 2 | 0.0011098779134295228 | 0 | `6d9c1c9c29794a34a919a3a5a691a57d` |
| 40.2 | 2 | 2 | 0.0011098779134295228 | 0 | `638666a459664beaa98f5c8e8be57666` |
| 41.2 | 2 | 2 | 0.0011098779134295228 | 0 | `cb9efa5e91f64c54aff43dc4c44fbf89` |
| 42.2 | 2 | 2 | 0.0011098779134295228 | 0 | `b17af852194341489aaeb388c6fc6e01` |
| 43.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8c99693837e9460d9820199e55fde4be` |
| 44.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c67325c65cc7482f9f64be12dcec8444` |
| 45.2 | 2 | 2 | 0.0011098779134295228 | 0 | `996a2f2c24de4222857f7d5a0fb7a16b` |
| 46.2 | 2 | 2 | 0.0011098779134295228 | 0 | `38258186409c40e99c1c2a1d23e65f72` |
| 47.2 | 2 | 2 | 0.0011098779134295228 | 0 | `cccfad894edb4283a678a30e2f89997a` |
| 48.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f94115398606411989722e104eb311c9` |
| 49.2 | 2 | 2 | 0.0011098779134295228 | 0 | `fb5ef97bdaf249d78b3aa28bd219a48f` |
| 50.2 | 2 | 2 | 0.0011098779134295228 | 0 | `51a7ba96311c49ab98318c4990f2a980` |
| 51.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3c5f93ae1059428283920147a7063c30` |
| 52.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ab0a649d217545078d0be8429a034fab` |
| 53.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d6cd8a3ee5ab40d9ba6fc73f969c5337` |
| 54.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8587715105a34b56bcd3cccf5055dd1f` |
| 55.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3f28fe861f2549edb941c3bcaa2e162d` |
| 56.2 | 2 | 2 | 0.0011098779134295228 | 0 | `93bb5b20edc94988bb4fa15b5556ef12` |
| 57.2 | 2 | 2 | 0.0011098779134295228 | 0 | `51db4d37b4bf45fea3bf59b2e55cdda4` |
| 58.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7fa33545342d4982b277cb9d82e14c97` |
| 59.2 | 2 | 2 | 0.0011098779134295228 | 0 | `daa95094cb054abc83b912b84b9061f1` |
| 60.0 | 2 | 2 | 0.0011098779134295228 | 0 | `f90abb11b5504be7a2eda8173f2e7092` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | a27067ba66844ccdbbd2b9fb20ac0762, 53bd7acf89e14330a1537e0ec84f7b8a, a4c4bfd380e04ba081676cb18705121e, 2cdd2898a43f476f991964ecd9841101 / action:0d44223ff9a2d01f, action:88dec47c43791522 | b4959452cced45e49c6a77d653c7f5da, 234a403072554185a508cf0522c5ac46, 832793bb51564808b0649235ec69ad49, 04483eef7b724324bf43d01dd53049ec, 80f9765500834423ae13fc1a6cd77e3e, f3cc8131322841a3a1e6bafd6a98b007, 0b38e66d728347d2884f981a60bb274b, d34723622a7a45b2a427358b13bb2c5e, 011c96da6dd449779ea084a8b4c44cbc |
| repeated_stagnation | ineffective | 0.9 | a27067ba66844ccdbbd2b9fb20ac0762, 53bd7acf89e14330a1537e0ec84f7b8a, a4c4bfd380e04ba081676cb18705121e, 2cdd2898a43f476f991964ecd9841101 / action:0d44223ff9a2d01f, action:88dec47c43791522 | 65363269f3304b0c994616e85caf5594, 234a403072554185a508cf0522c5ac46, 832793bb51564808b0649235ec69ad49, 04483eef7b724324bf43d01dd53049ec, 80f9765500834423ae13fc1a6cd77e3e, f3cc8131322841a3a1e6bafd6a98b007, 0b38e66d728347d2884f981a60bb274b, d34723622a7a45b2a427358b13bb2c5e, 011c96da6dd449779ea084a8b4c44cbc |
| repeated_stagnation | ineffective | 0.9 | a27067ba66844ccdbbd2b9fb20ac0762, 53bd7acf89e14330a1537e0ec84f7b8a, a4c4bfd380e04ba081676cb18705121e, 2cdd2898a43f476f991964ecd9841101 / action:0d44223ff9a2d01f, action:88dec47c43791522 | 89f8c4878bae4f30ad43fc096b537c1b, 234a403072554185a508cf0522c5ac46, 832793bb51564808b0649235ec69ad49, 04483eef7b724324bf43d01dd53049ec, 80f9765500834423ae13fc1a6cd77e3e, f3cc8131322841a3a1e6bafd6a98b007, 0b38e66d728347d2884f981a60bb274b, d34723622a7a45b2a427358b13bb2c5e, 011c96da6dd449779ea084a8b4c44cbc |
| repeated_stagnation | ineffective | 0.9 | a27067ba66844ccdbbd2b9fb20ac0762, 53bd7acf89e14330a1537e0ec84f7b8a, a4c4bfd380e04ba081676cb18705121e, 2cdd2898a43f476f991964ecd9841101 / action:0d44223ff9a2d01f, action:88dec47c43791522 | 838c51c58dce4e6bb377b0b6dae53caa, 234a403072554185a508cf0522c5ac46, 832793bb51564808b0649235ec69ad49, 04483eef7b724324bf43d01dd53049ec, 80f9765500834423ae13fc1a6cd77e3e, f3cc8131322841a3a1e6bafd6a98b007, 0b38e66d728347d2884f981a60bb274b, d34723622a7a45b2a427358b13bb2c5e, 011c96da6dd449779ea084a8b4c44cbc |
| repeated_stagnation | ineffective | 0.9 | a27067ba66844ccdbbd2b9fb20ac0762, 53bd7acf89e14330a1537e0ec84f7b8a, a4c4bfd380e04ba081676cb18705121e, 2cdd2898a43f476f991964ecd9841101 / action:0d44223ff9a2d01f, action:88dec47c43791522 | c5c0f39b94254068a1b787124f55481d, 234a403072554185a508cf0522c5ac46, 832793bb51564808b0649235ec69ad49, 04483eef7b724324bf43d01dd53049ec, 80f9765500834423ae13fc1a6cd77e3e, f3cc8131322841a3a1e6bafd6a98b007, 0b38e66d728347d2884f981a60bb274b, d34723622a7a45b2a427358b13bb2c5e, 011c96da6dd449779ea084a8b4c44cbc |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `a371e00c818d4f21a4311a6ac2771ab0` / `gga-1:blarglike:16` | 276c069c7ca942d9a516b45ba90111cd, 92952ad5a0894b64a025cff0ef3ddd1e |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `78e58f76b40d48639525fee2827a2726` / `gga-1:blarglike:20` | 8fc63ccc60ba4906b86183a1b9b52876, 6be47c804f734fa685c972b1bfbb5841 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `832819b5d6f64e9595f4fbffc3ab49c6` / `gga-1:blarglike:28` | 6a8bc78092954967b36f47296535d9e3, d423440390224dd994a9b6640eb81014 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `833ccaca7448472e952885bfad8aacc7` / `gga-1:blarglike:44` | 7edb0ee9215f40d4890c53fc7dc2a544, 919592c377754a579300b161526c7a29 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `43893a0938cf433d979505fa9e09c099` / `gga-1:blarglike:52` | ef5f34010c1343bcb5b22b40046059f4, 6c141df976bf4136a3025f4f29804cb7 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `11a9702e1f3243cd9fbb035baa71e7bc` / `gga-1:blarglike:60` | eac265d4062b4d0b88b77c801f070dbe, 281b9a74a00f413986b894b12432ffca |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5385b61516ff41bf8b4fa45949bfcd5b` / `gga-1:blarglike:76` | 42e95b2f0a744a8da1dbcf0440eeb8e6, 912dbc8c14c44159a34556eaf668cdba |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `18b3610d2caf46748a8e93c5653f40d2` / `gga-1:blarglike:84` | 0ceebd489d18454e96835019e7a3f66c, 046c61b63071467ba76039089060419b |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2b5c33b7f7104cdcbcead4c868f8b486` / `gga-1:blarglike:196` | 5258d03d968f444bb7580c1fc0a81a66, fe192f9ad1354f23aa07d16cbf30d326 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `980f56c87f5946589070a45bc87a0fc0` / `gga-1:blarglike:200` | a50c41e9886e47d2b0964445a5d8181a, 2f4cd3b9be77479b8a4d9a348439bea8 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c2254a091cae481fb98d34ab9af9e2fc` / `gga-1:blarglike:288` | 4df6b7605fd94b799f69ad2e3ec43c6a, 237b6c0283e74b1da646a17ca1af7ee8 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `aafbec82c8694432a7e8ad210dfe602b` / `gga-1:blarglike:296` | b913c83672aa445a98d7cb5c1394cbea, 403c7f0e6754434685a35af546b5552a |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 2 | trace_explicit_signal | d8c8f2cd9c444e27badcc0adcfc847f8, 9a02887f722e4766a8e2abe61b46b812 |
| objective_misalignment | 2 | trace_explicit_signal | d8c8f2cd9c444e27badcc0adcfc847f8, 9a02887f722e4766a8e2abe61b46b812 |
| stale_guidance | 1 | trace_explicit_signal | b6e7c3abafa34b04b773fe5d5888a5db |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=187
- **Strategic LLM:** insufficient_outcome_evidence=5, invalid_or_erroneous_recommendation=1

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---|---|---|
| blarglike | 6 / 0 | 4 | 2 | 2 | objective_model_unavailable=2, another_strategic_request_selected=1, registered_indicators_healthy=3 | 14 / 14 | 82 | 0 / 0 | 0 | objective_change_confirmation | lifecycle_epoch_or_applicability_changed=4, lifecycle_state_not_applicable:success=178, lifecycle_state_not_applicable:uncertain=218, no_reward_event_created=1 | de6cb9d97e654126aa2b856d29330c38, 665ac23e2cc640f1a0ed9dee82898091, dfb07f5dd13c428d9038ff96509ffd42, 8a5722866d714aad9f605559a0296421, 729136721a5244f29c967b52a71af8a0, ebed8462808a4d55bf299434b05b31cb, 348c8c1b0a7644978e289d702f7f4e47, 89bd3d0d19ac4845a91135041bd0ed3f |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 98 | 6 | 119 | available (202) | no_positive_active_gameplay_evidence=200, two_frame_activity_or_title_transition_confirmation_not_reached=200, no_confirmed_post_dispatch_gameplay_input_interval=197, feature_frame_not_fresh_valid_or_same_episode_scene=191, current_terminal_loading_or_overlay_evidence_blocks_active=72 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 6effda22f2854d178b7675989d90c376
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 8 times through 1.8s; refs: aa19900672f2493e94a64fdc513e8c25, bd22e21eb2ca4bdbb9bab10a51c2b822
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 82006c5bd8534a49bc69886f70b3edf2
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 6 times through 54.2s; refs: de6cb9d97e654126aa2b856d29330c38, 9d119af3072c45808e4164784aa4d717
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: b18385ad1b3d4d05a88dc231cc064731
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 16a214d970974799b9d725760ad91a9b
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 18fada28194c4d26945fb73cbd2d9224
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7d941c971c964a9dbebeb849f6b67b4e
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 3a2faaff30e642a58ee6c8d984c0608f, 3650ee68c126469aaa3d59fd1c3d1c3a
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 907ac95ba8804255ac99ef2719abd8df, c8e35010779c437eb978df3408fea6bf
- **0.60s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:8; refs: cfb37329b2c54b89bae2992a72b2c535
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 61e7e589811649be8d2f1bef7211c1d4
- **0.80s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:12; refs: 9b23f85a2e844ba38e53c2b3d4e2abf1
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.22; entities=[]; refs: 4563cd97531f409aae9b3e8be78b6acb
- **1.20s | G6** Action trial ended: 13a7bc0eb6af43eea6da00e2375a4371; obs=gga-1:blarglike:24; refs: 83bba1404b9b4ea8835e6e656f149fc0
- **1.20s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:16; refs: 2f3da2296a984a94ad4ada77c971498e
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 85f9f17ef6a14855a30e83501854ce68
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: ea97b8d4325e4a3c981901a44a07ff11
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: e43f2d622d264414b9a0fb3c7e8423c1, 24907353087449fb96afd02a05f160b6
- **1.60s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:24; refs: f75c7ecdb16f4d6b886bd7e81ef5a9c6
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 2c42438198f94c64869edd03748970aa
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 88ac58d774b343bdbea9358ab4204473
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:230, identity=0.13, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:230"; player_identity_confidence=0.13; entities=[]; refs: a290346fe19d4da38836c6dc50bb717d
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 2.2s; refs: 6cc7ac81d94b4010a508aeb9f1f3e108, 32271a1bfa38478680f39c89afbe3851
- **2.00s | G6** Action trial completed: 2d8b1d7ab13f4823aa54590294a613b6; obs=gga-1:blarglike:40; refs: 832793bb51564808b0649235ec69ad49
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 12 times through 4.2s; refs: adc53340428742b7be429a999ac41b20, 365de228e82a4f01a463db3f7d0ac2d2
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: ec4fdc0dba9b4c888f504b443d4f2eb6, a3bd8857f1b243b9b2250a9433b34739
- **2.00s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:32; refs: dae0b0b5fff640c19ac82cbbb3c096f1
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:390, identity=0.13, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:390"; player_identity_confidence=0.13; entities=[]; refs: e75b5add0ccb4f139b854d17288d42e5
- **2.00s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:36; changed_cpu_decision=true; visual=unclear; repeated 2 times through 3.807591574965045s; refs: 095b3656f969487e9ce3d07ace01dd2d, 138aa8391aef4b1a8480525198882da2
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 55334fb658be4d3d8a9bd6fba4ff5197
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:390, identity=0.13, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:390"; player_identity_confidence=0.13; entities=[]; refs: 3531c90585564b778ad5382cd74577b6
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 2.6s; refs: 1a82cb35d1f041a59346402bd68bcc63, 3de051c00b314b948163033cbc21c31e
- **2.40s | G6** Action trial completed: f5dea622db514a1db6ef477fed5d31ac; obs=gga-1:blarglike:48; refs: 835f0d57728a46a7890873cd245cc54c
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 60fbf6f13d4e4021ac57e147d1fbb50c, 3c7e0692f6e0469b9e71f85e8e8f5a7b
- **2.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:40; refs: 2246835cb52f4de2bf1104e69896d921
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:390, identity=0.13, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:390"; player_identity_confidence=0.13; entities=[]; refs: 93a679fb192b4929bb8907f060533137
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 82ae538036c142b9a1f62b6efbbef1d6
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.36; entities=[]; refs: 5f99c937b8a143efa318595fe8aa3d18
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 3.0s; refs: a7102e94105f4167afd33fb1238f01e2, 90318a6b14474377883857a9ee2d2139
- **2.80s | G6** Action trial completed: 4795737284e344cdab3ba7ca99349f77; obs=gga-1:blarglike:56; refs: 9de863998bbc4d92bbe021be73f1a51e
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 3.0s; refs: cdbd5357758d4b98ab26b968ad298adb, e1960fe028184ff38a1186d866b2e81c
- **2.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:48; refs: b1f33d776354463d8926ca271bb4b28b
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: c23e96fd0b544d9c895c2348984f98c0
- **3.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:56; refs: c56b9102ce9c4b089091937f45e2ff7b
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.54; entities=[]; refs: cf840bd6eb904a9db2c44a6f9431970f
- **3.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:64; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.15, switching_cost=0.035"; visual=unclear; repeated 2 times through 3.4s; refs: 5830fc6944ac470fbfe365e190b7394f, 770712d82ea94aa0899d0c17e504e0ca
- **3.20s | G6** Action trial completed: 0ce8b9f496dd427da4c32754f7915f39; obs=gga-1:blarglike:64; refs: 0451f11ba27a4a2cb3b0e88acab0fdf3
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:64; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 3.4s; refs: c6343b2127ed4a07b486d2d76961bf61, 5a9bcb18ec514bd88922bd5240aad856
- **3.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: b344a09738e249d7911699cac2c60a3b
- **3.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:60; refs: 8ae3ce9f5f3d4b08bbae108246e7f3be
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.41, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.41; entities=[]; refs: d55f20ab5456412eba650f098db7b9e9
- **3.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:72; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 3.8s; refs: a2f8b3a6d4084bd2a0455dbcf24643a1, 66b78f2fd5b04aa2abe1148d87c407df
- **3.60s | G6** Action trial completed: 3bdbaa209e31426bbd5d757a1ec88e17; obs=gga-1:blarglike:72; refs: 26a5ae8bc88a41598dfb6c5c39b4b4ff
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:72; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 30 times through 9.4s; refs: 8d28d8f6f79448d385ba8eed42ad6df6, 6b523f8188124114b5d003db6363d0cf
- **3.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:68; refs: 1df453e883dc4dccb3e135fd7b585f59
- **3.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: fd722715a6614ca79b5de2355b99b48c
- **4.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:80; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 4.2s; refs: 770bb24d19d44708ba2371e83b645b9a, 1b1d4d05ce0d4f82a3ea13c52085405a
- **4.00s | G6** Action trial completed: 1cdbf5f131f7436690bb2bc5bab59cdb; obs=gga-1:blarglike:80; refs: f67a94c649a64701b717489fdc3a1450
- **4.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:72; refs: bea26dcafaf04c3ca24824f6f2e81162
- **4.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:80; refs: da21547654fc40c6869cb0512817d568
- **4.36s | G3** Tactical recommendation selected; obs=gga-1:blarglike:72; changed_cpu_decision=false; visual=unclear; repeated 17 times through 12.23199320200365s; refs: 8a566b7aa696433d92df2a1328bcbc85, 7165a25cbe8f40278a96886dc6b7503d
- **4.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:88; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 5.0s; refs: 5b3faa0d169a428aa3cc32d7112cfb0e, 10e27f5aa84640109e3bcea971a42b85
- **4.40s | G6** Action trial completed: 3d54ac8b0a81471fb5ca25844cccd488; obs=gga-1:blarglike:88; refs: 0e4359f50d22482fb6dd3855cf612cd9
- **4.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:88; state="active"; refs: 010b2338224d4e3c8e819662730a777e
- **4.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:84; refs: d1d4e275f5a5401f93576ba6c0849608
- **4.80s | G6** Action trial completed: 589084d750544aeeb26521c2a19b6018; obs=gga-1:blarglike:96; refs: 31ea4681634d4466a163c05901cda639
- **4.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:92; refs: 7e47a051f6814ae89b9a67c214e1cca0
- **5.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:104; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 5.8s; refs: 1e7e378f8afe42379cb96b8eaa7f679a, 3ab21deb6d2b48879e9e7712871d7247
- **5.20s | G6** Action trial completed: 947ea6b483da41d0bae8ff81ecd3d69f; obs=gga-1:blarglike:104; refs: 5e67979f786d4ea69af339ba4630b24f
- **5.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4505a38b8781423db6a55b05425cbb82
- **5.60s | G6** Action trial completed: a74263745cd2433bbbf96a0ed32b703c; obs=gga-1:blarglike:112; refs: d1132f6dfbb94397800e0a317aa03880
- **5.80s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:96; refs: 4c8d0d89a88547eeaf0351c83b52b310
- **6.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:120; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 6.2s; refs: 36af47f57b6b4defa7044c3c448b0837, 972dd671a2a74724bab54569e3d88a3b
- **6.00s | G6** Action trial completed: 5ecf311422af4971a6e1054e520041aa; obs=gga-1:blarglike:120; refs: 1593798ad470430db196773cc6ce3b0f
- **6.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:116; refs: 2a05d7c773ba48b9a2faf50efa4943f2
- **6.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:128; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 6.6s; refs: 4e968882dd7d4caebd017d80869953c4, 6d995f5ac25d4b8d96e7bfb3525b986c
- **6.40s | G6** Action trial completed: 44373fb70c124170ad4eb6640043f3d6; obs=gga-1:blarglike:128; refs: a8897d03eb5b48c583d150f572aca1b2
- **6.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:120; refs: c1aa4d0e66ca49b3a8dbdd3c2ceebf22
- **6.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:128; refs: 48ab9330d18244d99c13b39b5700d550
- **6.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:136; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 7.4s; refs: 16446b5a70e5459a973ae31b90babd00, 285448b8200e4b9793c6affeecbd2979
- **6.80s | G6** Action trial completed: c16495f52ad24f53bd978add2c20cb26; obs=gga-1:blarglike:136; refs: 2cd53c451f1b43e9ac6d8520bbf806fb
- **7.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:132; refs: fe046ff8bc944d0e933ecd28b393b0d7
- **7.20s | G6** Action trial completed: 5fba8d69404144d387c843c11f8ad7b1; obs=gga-1:blarglike:144; refs: 72dbdd641bb747fe91b0450852fc0bbb
- **7.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:140; refs: 929876917ba5489497df7177c08e87ce
- **7.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:152; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 7.8s; refs: bec0b13c563b439da646707896da9610, 8286e3429d8f4f5697d844b2c5f6d5eb
- **7.60s | G6** Action trial completed: ed55a4835cdd43c69bcfab7a3d2fc08f; obs=gga-1:blarglike:152; refs: 62d29401f7784d89a7e698d4f73fb05f
- **7.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:144; refs: 0185338e4b764402a971e182c65c3060
- **7.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:152; refs: 5e3791586bf84b3c8d96942b7a3f9159
- **8.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:160; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 9.4s; refs: 31ffe37ae30f40d5af69a35116a1830c, ab2738a59758436abb9a08ed58d2f795
- **8.00s | G6** Action trial completed: 6f58c7652d8d405e922840af8e582935; obs=gga-1:blarglike:160; refs: e2d7dd1732e64066a5d429f7a763e5aa
- **8.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:156; refs: 375f6400257c49a8949ed7e3c89675bc
- **8.40s | G6** Action trial completed: 9ce6e804db3449fa9b271257709278bb; obs=gga-1:blarglike:168; refs: cb9f09b1d627453b9793dd07e64bd622
- **8.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:164; refs: 7193bfbc0b1f47da8551cc2dad5c367d
- **8.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:168; refs: b33e3b2f26ac40a28aa459c5f8a58002
- **8.80s | G6** Action trial completed: 32fbe284b13149a69769d0c3cf2184b6; obs=gga-1:blarglike:176; refs: d1cdf717fe58436bb7b904d884cba4f0
- **9.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:172; refs: 45de319087504281ad6d725ad664e8c2
- **9.20s | G6** Action trial completed: 83f4a446a55447f29aa6b12986d3c0da; obs=gga-1:blarglike:184; refs: a79619d430404a80899741a4bd868b81
- **9.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:180; refs: df8c8c2878d14f179b43c8984e585695
- **9.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:188; repeated 2 times through 11.2s; refs: ff53b0305e52407c8b038d30f8ec4d4b, 87c303817ae246f2a80fbbe621543fce
- **9.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:192; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 9.8s; refs: 11ce082a156641139786d3c38a25b234, f6ef7b7405fb44a48aebb6dd6ba523b6
- **9.60s | G6** Action trial ended: 5738fcee83784757b2a0406e8fa9e841; obs=gga-1:blarglike:192; refs: 820a29b991c9456ca0e6d59b47753d24
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:192; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 14.2s; refs: 9a418b8142e34c4780dcfb8d1a3a7060, 6812cbe3ec8d4d6e804257c21e90ce5e
- **9.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:184; refs: c60e8aa74036415dbc16ec95230cf4d0
- **9.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: b673f8a8533243f09994a8e3623dceca
- **9.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:192; refs: e665e63783c24d8aabcd1f1768daf024
- **10.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:200; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 10.2s; refs: 076a800b9e3f4290b7139eab0dabc986, 2232f806b5de4678b94750a468e77b3e
- **10.00s | G6** Action trial completed: d8f6ca066d65414aae25e9ff77640cb9; obs=gga-1:blarglike:200; refs: 14be56f038d54fa5a55a67812c0b3102
- **10.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:196; refs: 8334eb104e204836828b4d680405c978
- **10.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:208; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 10.6s; refs: c747694a765b40cb8ca5523b342fb9c4, 6fb04082624e4fc382f9c85ea448305e
- **10.40s | G6** Action trial completed: 9193a2c313654ec7b9709ea998c65e3a; obs=gga-1:blarglike:208; refs: a2a98d8538244815aa5a002c5390996e
- **10.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:204; refs: e7f8ec741af24e85b9c7ab7daa935e84
- **10.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:216; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 11.0s; refs: 4317067e5a644522ba6ea1dc6fb9ce67, 89d44683c91d4d8681dcd6abcb10df24
- **10.80s | G6** Action trial completed: c72878b11cf841ff9f8b329e34a9d408; obs=gga-1:blarglike:216; refs: a8a750da4a744dd78952fc9aefc2fe72
- **10.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:208; refs: c97960a2b4144e928c7a5bddfa22587a
- **11.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:216; refs: 64a65dd7185846f2b8507a52a20d7d93
- **11.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:224; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 11.8s; refs: 2448e5e65b684a59b5fc09bf9d87648d, 9ac67f43fdc4447aa189edfe5b626613
- **11.20s | G6** Action trial completed: 090099a06ae54fa6b15de840293bfcce; obs=gga-1:blarglike:224; refs: 922cf2d495c44ed09136aa8ada0848f8
- **11.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:220; refs: e539be07cf0b4db99fcde2bee84dd5ea
- **11.60s | G6** Action trial completed: 094da0f2ff834d5bbbc5afc2ce8e6770; obs=gga-1:blarglike:232; refs: 3b05a61b095d4023929ef39a04057056
- **11.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:228; refs: dfd44e15731c4ba284de9d57f77253b1
- **12.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:240; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 12.2s; refs: 1af4f1ede9d24364be34fff6ff2e50b3, 1cb2dcb22a924a0987dc1eece4cc4bad
- **12.00s | G6** Action trial completed: 2bfc902f95aa4f9287dff1716e32d8a3; obs=gga-1:blarglike:240; refs: a1d58ff009ce46409272585b5103a39e
- **12.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:232; refs: fe856b58cd5244eeb5d5f5e655f4789f
- **12.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:240; refs: 51c3d2828dd34965bfcf4aafaf09e89f
- **12.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:248; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 13.0s; refs: a9684751d9a54f099c00b3cc18c8bd8f, 6149d60bc25843529ebac2fc46d38184
- **12.40s | G6** Action trial completed: 214db0bae1c4494e8267432573055957; obs=gga-1:blarglike:248; refs: db2bb8d62e064dca8fc48b30dbe086a4
- **12.49s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:192; repeated 196 times through 65.16010032093618s; refs: 0b1c4a2463b445aca22e00429abef064, 308f52476e724d40980721d6e4c5ebf0
- **12.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:244; refs: ca6767e52f7a4ecb87e6945b9b8ae00d
- **12.80s | G6** Action trial completed: ce29e77e8cdc43f2970affd169d39a23; obs=gga-1:blarglike:256; refs: 184f27d2eef345778637bc9c19a40aff
- **12.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:252; refs: 8f3a52f889034af3abcd9e3d27ddae62
- **13.06s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:200; repeated 26 times through 40.209119729930535s; refs: a2a8f094043440249b176f63f885e458, 97c61319aa38431d8c8ed484340169be
- **13.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:264; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 13.4s; refs: 5a32bbe7549842d9b7caf667637fe789, 1c1fe950ba2b4671a12f4218ae0d2212
- **13.20s | G6** Action trial completed: 2c4dead5e6c9435d85200d9adda1a11c; obs=gga-1:blarglike:264; refs: 33692c7c429a4cacaef9b4f8c06f7f60
- **13.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:256; refs: 740068945a714028b41e3704f646fdc9
- **13.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:264; refs: b94cf09436da428e8272705ff37651fa
- **13.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:272; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 15.0s; refs: 9c12e5b8d2614a2195a368a316c57665, 7defae01715441e3ba834df6e44dbbc0
- **13.60s | G6** Action trial completed: 59c79fa1b6674f5b99101b0d9060685a; obs=gga-1:blarglike:272; refs: 8beec6522304414ab6b84dab7a3bf7c7
- **13.60s | G3** Tactical recommendation selected; obs=gga-1:blarglike:208; changed_cpu_decision=false; visual=unclear; repeated 28 times through 26.596787504968233s; refs: c4ad09b01a6443acbcaaa6e980f54222, 70b7d67e361e4749a89ff32a89544254
- **13.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:268; refs: 397035b758494fb6a670d05d2c7be72e
- **14.00s | G6** Action trial completed: 1d7d2e2355fb4bca9869e0ab4db2cc40; obs=gga-1:blarglike:280; refs: 38e1895eec9e4218a787388e896ebc4f
- **14.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:276; refs: 4b93aa7f02a3428fad558dde9e81a831
- **14.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:280; refs: e02cfde576a04549b47c519df8cc73bc
- **14.40s | G6** Action trial completed: 49d4c5a434764929a094f6188176318f; obs=gga-1:blarglike:288; refs: 87486310fede496689981a31da6b75c5
- **14.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:288; state="success"; refs: ade7b866aa2d4841b98110c503830de0
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:288; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: caf8b06d0bbe4728b2c0fb0a116b9471
- **14.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: ca1c193cda274067a7d97e137e4ac3a0
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: dd3fee869efa4bd9baff2a87bc015058
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:292; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.4s; refs: 374f687847594b3ba9a25ba4f22226bb, f21343a4c92e4268be40220f4c68b757
- **14.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:284; refs: e91dd8df3c1a4932b21d2ab587d7f8cd
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; refs: ef242d273f5d458291e0a095b28e8c2d
- **14.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:292; refs: f887d7fdc634442e97ccac9cdfe769e7
- **15.00s | G2** Lifecycle success; obs=gga-1:blarglike:300; state="success"; repeated 3 times through 15.4s; refs: c0ca25e2e47b4bfead4317d969fc81f7, 1326ced07611418cb0a1a902bfbde38e
- **15.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:304; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 5843193755ee4a5292e1095e2c67c551
- **15.20s | G6** Action trial ended: c3994bc01d2b4464bd118ec890a19b3e; obs=gga-1:blarglike:304; refs: 23fa977888a346b0bdbc8eb1a163031f
- **15.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:296; refs: 4d798c7d9ad046418e972d0df8b04563
- **15.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:308; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.2"; visual=unclear; repeated 3 times through 15.8s; refs: d165eaedfbb843bf8121df2a2e71f422, c3fe069eb2ee423692b47ffbdd8dbae1
- **15.40s | G6** Action trial ended: fae5fecde0104707baeb8283e8d2476a; obs=gga-1:blarglike:308; refs: 226a22ec928a43ec85b1e50dcdbfff12
- **15.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:304; refs: f670d2d203354db9a30904c5e94f651a
- **15.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 57fcca0a7b1a4aafab02db8ec5d8a2f3
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:312; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 20.2s; refs: ae79544ff950498cbf953ea56c6011c6, d95069805a5e4bafaef4113a5dcccdb5
- **15.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d46a0fbaa1c34517adb54ac92c939941
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: bd9ca515e3db4c4ba969210e25fbbf2d
- **15.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:308; refs: dc645608a6ea477a8351c79433efe860
- **16.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:320; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 17.4s; refs: b7a7aa22b4fd4b88a9e9ef0abd20a7fa, b0a3694ef43246ad9ef2085aa16dafed
- **16.00s | G6** Action trial completed: de4ff0de5a944167a6d824bdbb3d5288; obs=gga-1:blarglike:320; refs: 80f9765500834423ae13fc1a6cd77e3e
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: db312255d3e34023be5384238a0d6280
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8550974890944440a1c86964e4ae68bc
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: befd2e4ec6a140349da400ebbb18d7aa
- **16.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:316; refs: c6f11f20bc40453c806f8052843e510a
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 6ead1a9f5ce74000b3d20b5e3e47079d
- **16.40s | G6** Action trial completed: de03d01ba93b408e988fccaa175eb051; obs=gga-1:blarglike:328; refs: 0b38e66d728347d2884f981a60bb274b
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; refs: f1b70de0bfd3432985cac29606161f5a
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4198, identity=0.27, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:4198"; player_identity_confidence=0.27; entities=[]; refs: 36f4d13b4eba4c44802f3117027ea60f
- **16.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:332; state="uncertain"; refs: f57cbae9e80f4106a2b2ab625b2c2433
- **16.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:324; refs: 4e7a5d2ae50a454e99eef995c0c6c27b
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.41, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.41; entities=[]; refs: 94f5a2a1014a446d94628a7d26652703
- **16.80s | G6** Action trial completed: 668b469ea4cb42e4b379174e9456b71b; obs=gga-1:blarglike:336; refs: 011c96da6dd449779ea084a8b4c44cbc
- **16.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:336; state="uncertain"; repeated 9 times through 18.4s; refs: cbfe9d782c764801853c2e8bcbe42139, 1362bea1084a493ebe1dfb3545b0af63
- **17.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:332; refs: c5d200f2a7ae4122ab39174df61df84a
- **17.20s | G6** Action trial completed: c3fa6b609aa74917b1dd26f8820bffb9; obs=gga-1:blarglike:344; refs: 745b539c4437471488012b02d65c9e22
- **17.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:340; refs: 578ca35ffc744fc4896901911c7a16ec
- **17.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:352; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 17.8s; refs: 8f556ffb982b43938cb4bc17a071e0b1, 4f8fd667052044c58c6eb2903064bd23
- **17.60s | G6** Action trial completed: 76f8c6279030434c9504885b5eaff3c2; obs=gga-1:blarglike:352; refs: f9ae9cdb86d449a69d5632c66723be57
- **17.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:344; refs: 647fe64eff7e456eb323555687370c2c
- **17.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:352; refs: d8021d2ae96c4f5fa29d607d8d090a26
- **18.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:360; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 18.6s; refs: ab3be19ac5a14e789ef63bdab793f459, b51a15c4a15e4d15bd7b901f9ef927c2
- **18.00s | G6** Action trial completed: eca8c5b69c6d46eca01211dc4799a463; obs=gga-1:blarglike:360; refs: c9812859e8ab4848b00b46938423a51b
- **18.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:356; refs: 0b572997749f47cc85e858af339d4203
- **18.40s | G6** Action trial completed: 852d5c405ac94bb59b28988bcfbbd6a1; obs=gga-1:blarglike:368; refs: 14a3a5b9bb1b4a729eaae0f3f0d39241
- **18.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:364; refs: 8cc968f851bb469fb097bfe360f52d3e
- **18.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:372; state="active"; refs: 76853c9d375041aabd84144c60f23dcf
- **18.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:376; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 19.0s; refs: 606c3e2d01f84830846303f2540e8046, 4e3d9e5b815840568c6d2956d43b296f
- **18.80s | G6** Action trial completed: 21a58fad29a8448fa1d4278f06036a50; obs=gga-1:blarglike:376; refs: 11abb91570a74f7095b7e483f35a3d55
- **18.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:368; refs: 966ed2593a73429ea46d591fe8c20cfe
- **18.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 545ff57f0d624b05b55056d48407d584
- **19.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:376; refs: 3f8549d7d2ab4b7293d646d1fec771a7
- **19.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:384; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 19.8s; refs: 41be1e072ada4f8b8f8988a60a5e6159, a917430eef134881a5628d74d4b25dc9
- **19.20s | G6** Action trial completed: 915cfd5f01ad4fb6b7b5878c6bd495db; obs=gga-1:blarglike:384; refs: 4c6e662860894891896b525e42e4575a
- **19.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:380; refs: 540f7eb5ca664848a39d1e9d0ae0d67e
- **19.60s | G6** Action trial completed: 9c44ca63d9ba4f28b01a0dab64806235; obs=gga-1:blarglike:392; refs: caef42a832f24aa692f1502e535ff1f4
- **19.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:388; refs: a4cab0bcf1e34c9494bda2800d18b0e2
- **20.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:400; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 20.2s; refs: 9154625072fd4f0b98a85150fd77698c, 4cc11f2cc5f048da88c4ad8239696a26
- **20.00s | G6** Action trial completed: 7ee9d4b0635c4fdb81968b8c72dc18c6; obs=gga-1:blarglike:400; refs: 0b5e62ca61d54da0ace89ed2f714737a
- **20.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:392; refs: c36cc8e627ec41968dcd676028fa7184
- **20.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:404; repeated 2 times through 21.8s; refs: 7d76c125477749f381a1b8d06c135df5, b0d707b4e6b241e2bceadfb8435b1260
- **20.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:400; refs: ab9150baa45546ec91f89407607493ee
- **20.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:408; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 20.6s; refs: 4ac479901d8d436a8242927aea1a2f4c, 2d38e3bf820c4b42a8b0de60bceb01ab
- **20.40s | G6** Action trial ended: c74afd1c33dd4587a5a0f75b135f1893; obs=gga-1:blarglike:408; refs: 2be7832e3373472b87688b1e21d3d8ac
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:408; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 25.0s; refs: 1a8feecb07c44347897fb300d2a782ab, 80132448156647d1a959a8aaed4eae86
- **20.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 07d875960aac4080b88a3dfea7fb833a
- **20.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:404; refs: 6210976da5a944498a6bf167b479c342
- **20.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:416; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 21.0s; refs: 91e45738bcbe4992a773bcc85415e089, e6d857363ef1401f865339d9c7ec6642
- **20.80s | G6** Action trial completed: ac1cfc52ab5e4c4f81048ba660cdb404; obs=gga-1:blarglike:416; refs: 2b67d7b018884fbe8e24e037c58b27d0
- **20.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:412; refs: 7f7622905496434eb2bce965db1ec390
- **21.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:424; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 21.4s; refs: ac0c01b829d142178815a10f853031f2, 4cbfd2f33245461ca300409a3a795bf0
- **21.20s | G6** Action trial completed: 4f7206b32a974e0295b36787fbc035ef; obs=gga-1:blarglike:424; refs: ccf04c700c3b4be8a0016043ffeb8a25
- **21.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:416; refs: 47fb9a717fc840658c032dd2646a7570
- **21.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:424; refs: 381c31533ea04940a2046c6cb62632b6
- **21.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:432; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 23.0s; refs: 2f770b6cf28f4636a955f3078eec5538, e42ad0246803415d980ed9c80279fb10
- **21.60s | G6** Action trial completed: 7a6b63eae23442db9fcdab5e09fa6cf1; obs=gga-1:blarglike:432; refs: f37b5c86d3d8410abdca88a11cbd1235
- **21.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:428; refs: 22f7e3f3bd504f59a453513b21074b5c
- **22.00s | G6** Action trial completed: 40c88d978b1c45828190b837691c07c6; obs=gga-1:blarglike:440; refs: 7eff88dbb2ca4879bc8a5db185275f6e
- **22.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:436; refs: bace052d7226419b94a3f5926d4e3653
- **22.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:440; refs: e34fe4cff4c54e998cd7ece20224f6cd
- **22.40s | G6** Action trial completed: 32ce94e7838f45e18800027bc85583e4; obs=gga-1:blarglike:448; refs: 7c6c6980e0c44c908723429af73d87e5
- **22.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:444; refs: 44de2a756ad3413dab0f628d44b01b69
- **22.80s | G6** Action trial completed: 8d39d3f40e8342c49156ce9e3a380ffb; obs=gga-1:blarglike:456; refs: f76b376dbc3f483ea6d19a3b22445d1c
- **22.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:452; refs: cd320d2c4ab245248a0191a3bff0933f
- **23.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:464; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 23.8s; refs: 0316c0605eff44d4a261f3fdc08d0c94, af5f40882cfc4f7e97addab6f4334df0
- **23.20s | G6** Action trial completed: e6297eea99954f80aa5785bc3d072d19; obs=gga-1:blarglike:464; refs: e3f21defb38549eb8c4bb1457aa8f2f5
- **23.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:456; refs: 820ca283d90a472ea206893570ee4387
- **23.60s | G6** Action trial completed: 36ead462c378470887e058c9bf38cdb3; obs=gga-1:blarglike:472; refs: 44f7ccc02e2b4c45981649e290ff5f72
- **23.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:464; refs: 0b1cf8ba9da44efd8b9ed3889842f238
- **23.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6027, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_track_id="cpu-provisional:gga-1:blarglike:6027"; player_identity_confidence=0.51; entities=[]; refs: 9644a361166540258186f60d22719d89
- **23.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:472; refs: 93a037d1b72247a492dbdead9e2c6c52
- **23.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.41, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.41; entities=[]; refs: 617f37363ccb492da2a6b2fc5d580b8e
- **24.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:480; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 24.6s; refs: 8534bf6497774b29a76a9429c92d2942, 805d8bb09ff549658370fd0372b9ad44
- **24.00s | G6** Action trial completed: 5a04359aa80e4966b25a68d54b3b2fff; obs=gga-1:blarglike:480; refs: 43d98c08da3548f38df0f1474ab810a8
- **24.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6027, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_track_id="cpu-provisional:gga-1:blarglike:6027"; player_identity_confidence=0.51; entities=[]; refs: 0a5127c9011c42d7991e2719e68ad193
- **24.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:476; refs: 50e74d139eab4c86b99cde75fbbc7969
- **24.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.41, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:484; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.41; entities=[]; refs: 50253ca1312640b9878e0e5dbcd020b1
- **24.40s | G6** Action trial completed: 2fc1eb9cca32423885a53d3d94fe6ec4; obs=gga-1:blarglike:488; refs: 6494756babef487b96160cffef55287d
- **24.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:484; refs: 5b49fdfe271641c09b4fa550b8d7c1b1
- **24.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:496; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 25.0s; refs: ea98215dddee40e8ad86dc9ed7a33d89, 8ad496c2a6a94a028193e6194eacf757
- **24.80s | G6** Action trial completed: cc5dd0c7ed42463980aabbee0fff9c38; obs=gga-1:blarglike:496; refs: 021059de4cea44e7865287a360b35fd0
- **24.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:488; refs: 3aa6a03296a9413c9b4cc900c33144e8
- **25.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:500; repeated 2 times through 26.6s; refs: 311e92e7b9db4eb29b1d50b23e35d1d2, c69b502dce734fb5adb8aa5d2b80ae4a
- **25.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:496; refs: 00adc761bbb246c6aefd4826430389a8
- **25.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:504; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 25.4s; refs: 6a1daed716544859a1afd2ba58eb33db, f502b3c37ea5476b86a536e0701f6572
- **25.20s | G6** Action trial ended: dca9d01f49284027857b0cd5f5e65e22; obs=gga-1:blarglike:504; refs: 3be29f45bf1e483fb9041b2b6cf532f2
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:504; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 15 times through 28.0s; refs: df60cfa368214e248b051775922e2032, 585ddcbbcbe24a809bd825de44117c80
- **25.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:500; refs: 27f57212161149739c3a794081ffa686
- **25.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; repeated 4 times through 32.4s; refs: 0276632371d9428797cb6d732febf1af, 7bff6a0a020048cca236c53c4146b588
- **25.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:512; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 26.2s; refs: afd02c4af5dd4bd7b0bfb019115c83d9, cbbd2caa90ba477abf9d7e4deb71c556
- **25.60s | G6** Action trial completed: 53377f8ed623479b91cf145e73a086dd; obs=gga-1:blarglike:512; refs: b0ea32f2643044f79c734625150e9845
- **25.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:504; refs: eae268ba80054c3baa50a4106af15860
- **26.00s | G6** Action trial completed: d399082852824a3fb6fe811f5d5cd2c4; obs=gga-1:blarglike:520; refs: 82f2bd23f99a4c04924ef3cf243b726b
- **26.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:512; refs: 853c4c065e3b428ea71f5c9a4b638cde
- **26.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:520; refs: fc612f24f3714f94aad3ba748a6f0377
- **26.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:528; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 26.6s; refs: eac7f4fc061847eca2e0e72d0b639d40, be46fb3ce9af490da1b7b02eb30bb56d
- **26.40s | G6** Action trial completed: ecef3dbf14c94b0f961b7df14d34175c; obs=gga-1:blarglike:528; refs: f18af8450cd54a8687374631c08cfd2e
- **26.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9fdcc74f7c5b43c597397b707da2bd25
- **26.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:524; refs: e4fa2cd985e04519b5afbd13646cd178
- **26.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:536; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, strategic_preference=-0.2"; visual=unclear; repeated 4 times through 27.4s; refs: 40df7b991ea14c0aa13824a43d6a98d6, 88e57eb962cf4f6b9a57e692588e4d2d
- **26.80s | G6** Action trial ended: 470abdedd8404f5098d47e72f3b86f50; obs=gga-1:blarglike:536; refs: df8da6005f1f4c8b9498076fce877e69
- **26.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:532; refs: 52ecf9a6d1f847f69843fc46b6bdc10b
- **27.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:536; valid=true; value=1.0; refs: 348c8c1b0a7644978e289d702f7f4e47
- **27.00s | G5** reward.indicator_measurement: floor_score; obs=gga-1:blarglike:536; valid=true; value=2.0; refs: 89bd3d0d19ac4845a91135041bd0ed3f
- **27.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:540; valid=true; value=1.0; refs: 2249ac6a82944aaa9670538f565a831b
- **27.20s | G5** reward.indicator_measurement: floor_score; obs=gga-1:blarglike:540; valid=true; value=2.0; refs: a2da41c45da940aba6df2892b9f3b90e
- **27.20s | G6** Action trial completed: fae75f1028b344beba403e3e435e776a; obs=gga-1:blarglike:544; refs: e0eb869eb86a46f0baad5d57f5f02333
- **27.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:536; refs: 0a6c37f8cdf54a9a8d74716640fc95fc
- **27.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:544; valid=true; value=1.0; refs: 6f360ce693584ca7b2b765fdcfe63f0e
- **27.40s | G5** reward.indicator_measurement: floor_score; obs=gga-1:blarglike:544; valid=true; value=2.0; refs: 37324972cad14d1d83355f93f54c3049
- **27.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:544; refs: 03cdf693009446f195204322b59e4fd2
- **27.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:548; valid=true; value=1.0; refs: 2f0cd22f338f4e02ae68b75b2c814e07
- **27.60s | G5** reward.indicator_measurement: floor_score; obs=gga-1:blarglike:548; valid=true; value=2.0; refs: b14642e6f29545e8b899bc18c24510af
- **27.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:552; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, strategic_preference=-0.2, tactical_preference=0.12"; visual=unclear; repeated 11 times through 29.6s; refs: 7c885e8fb60c48a483916aa9d479af94, 6bb1fd2116bb4d3ea7d2795407f4a8c7
- **27.60s | G6** Action trial completed: facbc92c55fc485d848d089454b16dae; obs=gga-1:blarglike:552; refs: 16f7dc9f0bb14902a6b60cace9411b0d
- **27.68s | G3** Tactical recommendation selected; obs=gga-1:blarglike:420; changed_cpu_decision=false; visual=unclear; repeated 14 times through 33.14283175196033s; refs: 003e7a828f9e4ffcbee36d27574aebbc, e70e9dab2c4a453b9dc80447f9534649
- **27.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:552; valid=true; value=1.0; refs: 61ee60f8961342809e3f9cd7d0bbf348
- **27.80s | G5** reward.indicator_measurement: floor_score; obs=gga-1:blarglike:552; valid=true; value=2.0; refs: b136e76af4df44d0bf158c6b8d2b91ca
- **27.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:548; refs: 349d5662be924967a8f16ca41d2fe8d2
- **28.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:556; valid=true; value=1.0; refs: 55f71019bea04d5797ba0fc0c42d403c
- **28.00s | G5** reward.indicator_measurement: floor_score; obs=gga-1:blarglike:556; valid=true; value=2.0; refs: 3b4c651845cd40d89d9e743ce8edea33
- **28.00s | G6** Action trial completed: 2e5552ecfae34fb1a8359484a807bb1b; obs=gga-1:blarglike:560; refs: 7d9d0e811bb54c1eb5378d3821b5eb63
- **28.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:560; valid=true; value=1.0; refs: dc216044c48a48cf9701421ffa0e18ba
- **28.20s | G5** reward.indicator_measurement: floor_score; obs=gga-1:blarglike:560; valid=true; value=2.0; refs: 3633d66d8d63488bb93b859be423c7fd
- **28.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:564; state="success"; refs: 10e2b17347c647e99925a9fd7cbac713
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:564; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: bc96cec466a640b5a4dc691d250d0362
- **28.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:556; refs: 539fc10bd6854395b8d346ca0dff6ae6
- **28.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:568; reason="lifecycle_epoch_or_applicability_changed"; refs: cc1f3c748f374fe6b6328cfc91dbfe78
- **28.40s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:568; reason="lifecycle_epoch_or_applicability_changed"; refs: 559e50dd5bc840e4a97502f047756e51
- **28.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:568; reason="lifecycle_state_not_applicable:success"; refs: fe1c589e389847b792aa8f6edbcdb379
- **28.40s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:568; reason="lifecycle_state_not_applicable:success"; refs: 94503a56fe3c4d6492af035ae0dc8939
- **28.40s | G6** Action trial completed: b2fea913fa524451a66e1975cf93babb; obs=gga-1:blarglike:568; refs: 7dbcb836c0ed435799d92cacba97bf11
- **28.40s | G2** Lifecycle success; obs=gga-1:blarglike:568; state="success"; refs: 558fed71b1734fa9893f2ab201f1f1c2
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:568; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 28.8s; refs: e172acd42a254e4e9342e92a9b67c2d5, 6a7c2dfbba43456cb367953f135296da
- **28.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:564; refs: c8272ef3695340a29985a568290a43da
- **28.60s | G2** Lifecycle success; obs=gga-1:blarglike:572; state="success"; refs: 5e4e2513373641fe8bc503c40df08363
- **28.80s | G2** Lifecycle success; obs=gga-1:blarglike:576; state="success"; refs: 4f917f3e413f405aa2195805b38d863d
- **28.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:568; refs: d479c6491e364faab1f0b14693d1d0ab
- **29.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:580; state="uncertain"; refs: 563235e5fa5b4ebd84a1d1dbc916e39c
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:580; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 29.6s; refs: 88cc6773109d49b0b5b3dd49c999319a, 9a36e214d644498ea5235c0f03387f10
- **29.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:584; reason="lifecycle_state_not_applicable:uncertain"; refs: ecf41ef6931a407c9e4fdd794d673007
- **29.20s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:584; reason="lifecycle_state_not_applicable:uncertain"; refs: 158b1411837b46aaacce443477c80334
- **29.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:584; state="uncertain"; repeated 3 times through 29.6s; refs: e1bd9df1845c463db60b72cb06a42849, ec0be96250214f258e9e439a68fc5b6a
- **29.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:576; refs: 111e30ee66414a8185cda5fca77b9dbc
- **29.40s | G6** Action trial completed: ea67cec2eeb04a629e071bb516843a81; obs=gga-1:blarglike:588; refs: 1f1971a4eaf94867a237ccacc9f64395
- **29.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:584; refs: 62f308621ecf4010a54ed17e342d6b7a
- **29.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:596; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, strategic_preference=-0.2"; visual=unclear; repeated 3 times through 30.2s; refs: 227239347ce14178860aa18bd696d846, c94a288bec4b43db97ba17a64cb89b0a
- **29.80s | G6** Action trial completed: f999df3f6798481eb37ac80e993dd506; obs=gga-1:blarglike:596; refs: 1b96a774c0a54d9fa37de9242fa5fa5a
- **29.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:596; state="success"; refs: 42ac9e3036134590b775d4c1697cdd07
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:596; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 14095014b5d948a6a2deee8441ab8446
- **29.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:588; refs: 47299cd747404b85bb62e424eadb183d
- **30.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:600; reason="lifecycle_state_not_applicable:success"; refs: b68f13b58cfa48cd97ba8cbe05dcc0bc
- **30.00s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:600; reason="lifecycle_state_not_applicable:success"; refs: 85be93c4b1e544b783d7fbb0bad580a7
- **30.00s | G2** Lifecycle success; obs=gga-1:blarglike:600; state="success"; refs: a8cae341291a4f239cdb4b9dc84e9d03
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:600; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 30.4s; refs: 990c3cc902a642aebef55ef3e64527b5, ab6c1bc151a74a1c9feac270c63bbac9
- **30.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:596; refs: 0c1a77d07fe246f1bef26beb15786513
- **30.20s | G2** Lifecycle success; obs=gga-1:blarglike:604; state="success"; refs: 7974de2053b945c0997380460bec25c5
- **30.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:608; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 3 times through 30.8s; refs: 01e32860b086446288c8c9dab1c8cebf, 8885b7f5874a434eb9c7add1ce3866c4
- **30.40s | G6** Action trial ended: 629774f955aa465ab5568aa459cdfbc7; obs=gga-1:blarglike:608; refs: 47cc77b4d4d549649c5e5f09314cc4b8
- **30.40s | G2** Lifecycle success; obs=gga-1:blarglike:608; state="success"; refs: 7e41082e967a44ee94b59ab2818185df
- **30.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:600; refs: d48ca37cf9d54227b5fb7cbeefff777b
- **30.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:612; state="uncertain"; refs: c67f2d4eab1d419b8d33ecfb10162b8a
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:612; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 31.2s; refs: 5746fb2d6aa34c2fb790d24f92c4c1c0, 431ed9bc8696440c94ebf4b9b4a08023
- **30.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:616; reason="lifecycle_state_not_applicable:uncertain"; refs: 4ff5f2f0f11c492490a7d7d9e98822e3
- **30.80s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:616; reason="lifecycle_state_not_applicable:uncertain"; refs: b5e6e228407c4aa1a133e056c8635c4f
- **30.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:616; state="uncertain"; repeated 3 times through 31.2s; refs: c73a726e2ac44277a2fd34305dd14aa8, c158d8bceba049448ec27dce840ad620
- **30.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:608; refs: 4da666071f59412d9e11cc6a5dcb039f
- **31.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:620; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 31.2s; refs: 71df399daa6d44cdbf0d08de0e0d9cbd, 1e06101561ff45d3aa204f09fab25425
- **31.00s | G6** Action trial completed: 27f0ff89717b468d85155cf5a38b9287; obs=gga-1:blarglike:620; refs: 21ecafd0be7d49678dd4e5b723523fae
- **31.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:616; refs: 7e456a2eb2274cf198fe87adcf9dcd85
- **31.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:628; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 32.0s; refs: 7757226f363c4435bdc16ef1cdbc0dc7, 7a7b2e86741247e79b54b149e5970de7
- **31.40s | G6** Action trial completed: 2528c3624ed94ef0acfd81ff00c33d2e; obs=gga-1:blarglike:628; refs: 5193e864b34244edb09e3067d0453964
- **31.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:628; state="success"; refs: 94e8a035c52a4eacabd302c26920f52f
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:628; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 17731523e314428bb0c6d9fdf233f2ac
- **31.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:620; refs: 62d226ce62e94badb19efa20bf3cce27
- **31.54s | G6** Learning update: action_sequence; obs=gga-1:blarglike:476; outcome="repeated_stagnation"; repeated 5 times through 71.74428080103826s; refs: b4959452cced45e49c6a77d653c7f5da, c5c0f39b94254068a1b787124f55481d
- **31.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:632; reason="lifecycle_state_not_applicable:success"; refs: c26258c28cbc4e00bb0f1aa39ac6ac99
- **31.60s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:632; reason="lifecycle_state_not_applicable:success"; refs: 553d2d0d07a141959d272a80787145d4
- **31.60s | G2** Lifecycle success; obs=gga-1:blarglike:632; state="success"; refs: f8d52a908dc642f59544b38f3dea1282
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:632; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 32.0s; refs: 0e2061b253b543ab801e2e38f00f0127, 8ebe78c20ee641a9aa389d1b153f6f96
- **31.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:628; refs: 192b311d65b048b6b003d7717fd142f8
- **31.80s | G2** Lifecycle success; obs=gga-1:blarglike:636; state="success"; refs: d7caddc30d814876944bead06c359c8c
- **32.00s | G2** Lifecycle success; obs=gga-1:blarglike:640; state="success"; refs: ed2fac7babf64a28b2e48e25e78eb112
- **32.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:632; refs: f966a7e9c0224045a90c3eb645b72386
- **32.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:644; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 32.4s; refs: 884f2e03f43a4cbab8a4688f87a94d67, 4bd7f204e24842679ce9bd4d68968086
- **32.20s | G6** Action trial ended: f792371c11dc41a5bab16790e7191e29; obs=gga-1:blarglike:644; refs: 62210509cb91407f894706adf05e879c
- **32.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:644; state="uncertain"; refs: 238d5a18d4f74459abda310ff6123e62
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:644; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 32.8s; refs: 7d5f7e393dc143e485ff0b2255664f12, 2084f04fa78a4d11ba12e48724854126
- **32.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:640; refs: 10d0db7ecacb45fe949ac6a931c7df29
- **32.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:648; reason="lifecycle_state_not_applicable:uncertain"; refs: feb3a6b767d84ff3a13b4001aae8ebb0
- **32.40s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:648; reason="lifecycle_state_not_applicable:uncertain"; refs: cfb1ef68e7a242208037370e006667a0
- **32.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:648; state="uncertain"; repeated 3 times through 32.8s; refs: 16a49ee64d30486e8584b9831155e89e, 760bba4b6e664462b9f9c946fb11e76a
- **32.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:652; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 7 times through 33.8s; refs: d2bd0912016b46889ab3debec61f7316, 02071f87e07d4b59bb3d8bd4a8f7a567
- **32.60s | G6** Action trial completed: 3591fca2db48451aaa3c3bf1d2ff58d0; obs=gga-1:blarglike:652; refs: b872e7db8d024a48a279b197da477f5e
- **32.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:644; refs: 44e42dccafcd43f6bdb4aeeba447de6c
- **33.00s | G6** Action trial completed: 6942ef2b420c4bb2a1944444fecccc1c; obs=gga-1:blarglike:660; refs: 7250dcb4585648589d55324159618d68
- **33.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:660; state="success"; refs: b72f1b6d1eda44ac84de9e8ddd6d9be2
- **33.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:652; refs: 7e998f2ca13140519483955e9d32a4f4
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:660; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: e24385d324db4b8486e694c09fc61292
- **33.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:664; reason="lifecycle_state_not_applicable:success"; refs: 79e4716dae3241649d53313330e45c26
- **33.20s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:664; reason="lifecycle_state_not_applicable:success"; refs: ee47991e898848a181c6532de7d6091a
- **33.20s | G2** Lifecycle success; obs=gga-1:blarglike:664; state="success"; refs: e43b16c14849437ab80da6d8e614b41c
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:664; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 87 times through 50.4s; refs: f637f05ccc9348f2825c9b1c285b5209, 9c3a80dc49014b33adc99deefd725339
- **33.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:660; refs: 0968e0a5c283491d91fe22403dd053d9
- **33.40s | G2** Lifecycle success; obs=gga-1:blarglike:668; state="success"; refs: 1daca1e0f25d4ee5830cd7dc51287778
- **33.60s | G6** Action trial completed: 02d10da810da4a5ab13899691ea87e6e; obs=gga-1:blarglike:672; refs: 31d1a1b23bcb4e8c9794cdbde46d22d7
- **33.60s | G2** Lifecycle success; obs=gga-1:blarglike:672; state="success"; refs: 9e0e7437710a47aba9bc61dad0a85170
- **33.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:664; refs: 18b7ec5dc7ce46eeae573bff6f81e82b
- **33.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:676; state="uncertain"; refs: 8af8809535384d8fb00ccc8851361aff
- **33.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:672; refs: 7fffd470a1e54a17b19546c56b4ad8dc
- **34.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:680; reason="lifecycle_state_not_applicable:uncertain"; refs: 4ff9e5b855384c51a42658270eeea3cf
- **34.00s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:680; reason="lifecycle_state_not_applicable:uncertain"; refs: cd169cc1ab4443b7b044fb9af39fa030
- **34.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:680; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 34.6s; refs: a61e1fa34a14462a84b25c11bb66dd23, 9f737df383ca47c9ab908e6c33dd61fd
- **34.00s | G6** Action trial completed: 37cdafd1b281474c9dd6222dc39c0443; obs=gga-1:blarglike:680; refs: 649812e576a74ba89dc5c68bdb5befa1
- **34.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:680; state="uncertain"; repeated 3 times through 34.4s; refs: 207308a15f9349a1a60bbc4fb7cc77f2, aaf50d803061413fa0fc7fca6520f1b2
- **34.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:676; refs: 26eb561dd5594b1aab29fe012b2da79e
- **34.26s | G3** Tactical recommendation selected; obs=gga-1:blarglike:516; changed_cpu_decision=false; visual=unclear; repeated 3 times through 35.06082447001245s; refs: c19722d8f141475cafdab32604d97e74, 49a6ae26fd8647e2ac02266520a5ca9f
- **34.40s | G6** Action trial completed: e016568f54b745519ef5506957967fc6; obs=gga-1:blarglike:688; refs: 7588f77000a2420e9eb2690b762f97ee
- **34.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:684; refs: 0ffea1eac1d44da7b9affd2e72b6d9b9
- **34.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:692; state="success"; refs: a7b3fe8ec8174ad68583c8c44799d6a6
- **34.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:696; reason="lifecycle_state_not_applicable:success"; refs: 834cdf9734ba4e488099d2ff23d319fe
- **34.80s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:696; reason="lifecycle_state_not_applicable:success"; refs: 50e54cd2c62549b18ecd22c17ab51721
- **34.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:696; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 35.4s; refs: acf682bde7674c5aa48c49d255d870f3, 4016e39f7695422e93167ca6fa09639b
- **34.80s | G6** Action trial completed: 4fe80f0827ac48bfbe560cd660810615; obs=gga-1:blarglike:696; refs: a3f680bc3450431d9dae3caaf1ed3cab
- **34.80s | G2** Lifecycle success; obs=gga-1:blarglike:696; state="success"; refs: ced3c7bf49f0486aaad399110c78c707
- **34.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:688; refs: 0acd556a115049ac87eb56cb41f33ef6
- **35.00s | G2** Lifecycle success; obs=gga-1:blarglike:700; state="success"; refs: f152ffcadc7e4fd0b6e23a6cf5ed2a63
- **35.20s | G6** Action trial completed: d6c725917eae44a1acc5d8754287eb95; obs=gga-1:blarglike:704; refs: a27f76370926486daf54e69e644c1880
- **35.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:704; state="uncertain"; refs: 13f46844a86a4eb2a6d3a2d053eb0316
- **35.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:696; refs: 4efe3938d0144ca99a42f331cf990de0
- **35.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:708; reason="lifecycle_state_not_applicable:uncertain"; refs: eab5dfaff6d243c4a9680e1cb987ebad
- **35.40s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:708; reason="lifecycle_state_not_applicable:uncertain"; refs: 8efc446562cb4e719d98e7b759f11a01
- **35.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:708; state="uncertain"; repeated 4 times through 36.0s; refs: 5a0ad80cc82d402ba0edc937e5c7d572, 7536c3b0a2824b059de1fdb27baa28c7
- **35.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:704; refs: 7c45240f599d4305846976183bb8ef01
- **35.58s | G1/G3** Objective refined: {'primary': {'text': 'Collect flower nutrients and batteries, then reach the stairs down before battery power runs out.', 'source': 'documented', 'evidence': {'kind': 'public_instr; obs=gga-1:blarglike:160; reason="Initial state: prioritize efficient traversal to the visible descent while balancing optional pickups against low remai; refs: 06358ebc816f48b5a4d302c7b6e86f9a
- **35.58s | G1** Objective validated: Collect flower nutrients and batteries, then reach the stairs down before battery power runs out.; obs=gga-1:blarglike:160; refs: 3724d1b09e6241a4b05ed4f479714b9d
- **35.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:712; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 36.2s; refs: 853b7e75c2b645428b235f0a2695778e, 3f5b2644504d4b25bb0f1b92ece87840
- **35.60s | G6** Action trial completed: 3379732f88ff4a33908cd8d4e974570f; obs=gga-1:blarglike:712; refs: 988c668290b7476ea2008edf46b21893
- **35.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:708; refs: 3d4fb3d4326642c997a3211dcfb26639
- **36.00s | G6** Action trial completed: b71397b923b84772a4f3617a8e35699c; obs=gga-1:blarglike:720; refs: 24e3e7dd48054900824311779dadb850
- **36.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:716; refs: 8ff36352962f499a820a99c8d68de5ec
- **36.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:724; state="success"; refs: 9b19978d0dec43dd813486f3df54a723
- **36.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:728; reason="lifecycle_state_not_applicable:success"; refs: 08193ffde92646568c5117c451eab966
- **36.40s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:728; reason="lifecycle_state_not_applicable:success"; refs: 8a0dbc23a3d049bf889bfd61b0b33f2a
- **36.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:728; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 36.6s; refs: 4b4910c5c01e409f9ca549a148d8267c, 145db36a74cb47e8b429b938f5544dc8
- **36.40s | G6** Action trial completed: 02bfbe170349468cb2b6f0a20c545520; obs=gga-1:blarglike:728; refs: 4868601ea2ec4a108e481b569e0e59ac
- **36.40s | G2** Lifecycle success; obs=gga-1:blarglike:728; state="success"; refs: 1cefe5025a7c4f4d93823b34b99db175
- **36.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:720; refs: 31841d34eeb64d8f880b29c7fda6c2fa
- **36.45s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:548; changed_cpu_decision=true; visual=unclear; repeated 6 times through 39.39712912798859s; refs: 913a67f2e97b465484a849f739bc05ba, 0ce5a93ef831406fb497079e6abd7319
- **36.60s | G2** Lifecycle success; obs=gga-1:blarglike:732; state="success"; refs: 9935f3bfdac541e7a5517f6e47b33b17
- **36.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:728; refs: a5f95c28208846e8a55e73d1fa212fed
- **36.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:736; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 37.4s; refs: 7de9c0cdfd0e4d66b27665101395b5d9, d15a77c690644c5cba157a69141eb0d9
- **36.80s | G6** Action trial completed: 74f0063ea9ea4af0b5a92db470e75448; obs=gga-1:blarglike:736; refs: f1462b2a3c8b41848f682cd3190372d8
- **36.80s | G2** Lifecycle success; obs=gga-1:blarglike:736; state="success"; refs: 3688d78e486144d0b65a070a9726e9bc
- **37.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:740; state="uncertain"; refs: 90da7b77d10b42c4a188e23a3837a4bf
- **37.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:732; refs: f11fd42bd7194f1aa8e26a2b257e852f
- **37.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:744; reason="lifecycle_state_not_applicable:uncertain"; refs: ae495c1e888f44b498a5fd6499b0b619
- **37.20s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:744; reason="lifecycle_state_not_applicable:uncertain"; refs: 432dd78c753e4c05abdc17be26ccefa9
- **37.20s | G6** Action trial completed: 9a45e336f33b4d84ad6fd87ad506c599; obs=gga-1:blarglike:744; refs: 0b37c43ba8a041f1ba2de968cb7c6c4b
- **37.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:744; state="uncertain"; repeated 3 times through 37.6s; refs: da62c6ee264c4d499a94a2ec8e570a82, 69db6acac1684e91b7676be080192b33
- **37.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:740; refs: f8ee70c733f3485fbb8332a4fe5819de
- **37.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:752; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 38.2s; refs: 35d3283d0ca04245b6113b5afefd6081, f66576bf55a4405cb0b2dc1c75a52bff
- **37.60s | G6** Action trial completed: 55e83a9f377d466fbfe225b19eab24c0; obs=gga-1:blarglike:752; refs: 9af52d0ad78142f58da6586f7b4bfee5
- **37.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:744; refs: 69ab293ad08545628fd0d07ec01ad38d
- **37.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:756; state="success"; refs: eccc96765bb340aa88ebda679903f762
- **38.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:760; reason="lifecycle_state_not_applicable:success"; refs: b82f39ef2e0c4cfba2b7356f0657ddd6
- **38.00s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:760; reason="lifecycle_state_not_applicable:success"; refs: 85032034d49e410e83de74a5d28f8859
- **38.00s | G6** Action trial completed: 72655fdd670b4c6390b3b401c4f3d489; obs=gga-1:blarglike:760; refs: ab96a14f698f4e23aba4c1d9a384f8ab
- **38.00s | G2** Lifecycle success; obs=gga-1:blarglike:760; state="success"; refs: 771360e747a64ad0899a73a837d7954a
- **38.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:752; refs: cb8682025d8a49c1ba492c94aa5fab3f
- **38.20s | G2** Lifecycle success; obs=gga-1:blarglike:764; state="success"; refs: 9e039c60324c4d8c9f4da489031cf129
- **38.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:760; refs: bf0744f3dc5a4069b2a3b35f283b90de
- **38.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:768; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 39.0s; refs: 5b3de373b0cc4e6b89d703ef59c8a4b0, f48ea875afdf4a3ab511ed3af5761f97
- **38.40s | G6** Action trial completed: a75ba15120424e14bab7e7191d6e2f04; obs=gga-1:blarglike:768; refs: 0d68b69d451a47ddb15a9a4b7ce64da1
- **38.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:768; state="uncertain"; refs: 68c5a27186374931b9ce0be5518de1c8
- **38.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:772; reason="lifecycle_state_not_applicable:uncertain"; refs: 108702fc2df44cf292036a5a5d3340d5
- **38.60s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:772; reason="lifecycle_state_not_applicable:uncertain"; refs: 226eae6e0cba40d98b27783d3604e117
- **38.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:772; state="uncertain"; repeated 4 times through 39.2s; refs: 5acac9511caa4637918f3ec5e01a2c11, 0ed5d3d399c14590ad106b1660850713
- **38.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:764; refs: 563b98cbdabc4e249dc19c8a0cf64110
- **38.80s | G6** Action trial completed: 7dd0301b83134ee59aaf09032f6cbfd3; obs=gga-1:blarglike:776; refs: bba236c023ec4b9495cfc9dea0d0bafe
- **38.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:772; refs: 5716f985b9a343be95017d1b0d62e60a
- **39.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:784; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 39.8s; refs: 90c33454d7804476807b8021998dc8c3, 4e8b44c359e643fc9cd7c2bdf655dca3
- **39.20s | G6** Action trial completed: 19ae3bd73cb44ecdbfa8b476edba6371; obs=gga-1:blarglike:784; refs: 7205ea61211949878bdabc7a544e02fa
- **39.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:776; refs: 7a82de67e2304c2b93354789754e4e60
- **39.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:788; state="success"; refs: a306f1e3878441afb7ea17b3ea2a2c01
- **39.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:792; reason="lifecycle_state_not_applicable:success"; refs: c2287b474eec49c38e37b94b9a8c1343
- **39.60s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:792; reason="lifecycle_state_not_applicable:success"; refs: d4df649e839f45c69c21fa87ddc80e0c
- **39.60s | G6** Action trial completed: f367dfeaedd84bc7ac6f581270b7aaf3; obs=gga-1:blarglike:792; refs: acd234dc57e44de39c9469dfde381536
- **39.60s | G2** Lifecycle success; obs=gga-1:blarglike:792; state="success"; refs: 98a8e90e632d41818a132a43f701ec38
- **39.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:784; refs: 2c532dee444d4c1d9e056bab1c84fe57
- **39.80s | G2** Lifecycle success; obs=gga-1:blarglike:796; state="success"; refs: cbcca1c6518242e082a95f179f45ed64
- **39.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:792; refs: ddbb516a89484779aa6de16415646132
- **40.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:800; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 40.6s; refs: 8ffbb186b90d4f21bd58319170c006cf, 9b9fd0bc26a545c1bc1425f4f9d218ff
- **40.00s | G6** Action trial completed: 53b4de450c384a98ac526b6cb61519ef; obs=gga-1:blarglike:800; refs: 2622672522424260ad31bdf764ee2c6b
- **40.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:800; state="uncertain"; refs: 5120e50e8794467e9a7e0e10a5e8e994
- **40.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:804; reason="lifecycle_state_not_applicable:uncertain"; refs: 27870ea9f870470c892ad84d983c5df7
- **40.20s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:804; reason="lifecycle_state_not_applicable:uncertain"; refs: 45dfbb128bf14af6926a62347d751ade
- **40.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:804; state="uncertain"; repeated 4 times through 40.8s; refs: f6d688af38e140e8bb2f4318f2be4168, 1ec118e972f04ab89910f37028a16942
- **40.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:796; refs: 414d75ac467241b2b33db4e98862419e
- **40.40s | G6** Action trial completed: 7325fc569e38484fb2e7d974f74f63c2; obs=gga-1:blarglike:808; refs: 7c096d74abf443a3aa6705aa3edf25a2
- **40.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:804; refs: cc49046d4b2743cb94ba83ff6067d19d
- **40.77s | G3** Tactical recommendation selected; obs=gga-1:blarglike:612; changed_cpu_decision=false; visual=unclear; repeated 61 times through 67.42321107396856s; refs: 533da327cea049cca231d1f61536309f, 08da61906ce74597855a7d41a128c81a
- **40.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:816; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 41.4s; refs: 7532269b4a2242028892af8250074d57, 864fdb52f2cc478e8310f15a69051c23
- **40.80s | G6** Action trial completed: 25af5fdd41114ea4b4cd6c88e889e00c; obs=gga-1:blarglike:816; refs: 0ca282b50ae14ece9ffaca9afaee7fa5
- **40.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:808; refs: 3ab27364dd9646e18ce087e1fc130f11
- **41.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:820; state="success"; refs: 2920bdd9aa2a48c58df6dca3e8d4a62a
- **41.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:824; reason="lifecycle_state_not_applicable:success"; refs: bd477ddc9ae946dca97a4e9652b1cffa
- **41.20s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:824; reason="lifecycle_state_not_applicable:success"; refs: f075b0d2a9dc4470877a7e6b640e3ee1
- **41.20s | G6** Action trial completed: 67bb007a0348493693287436ec386bc9; obs=gga-1:blarglike:824; refs: 5bf9e632a71c4dd2b63bf71c51ccaca8
- **41.20s | G2** Lifecycle success; obs=gga-1:blarglike:824; state="success"; refs: 5ba9d776f73146c2a037b711593ac4e1
- **41.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:816; refs: 4af8f8fafda34f618db20d7c9bbdb21e
- **41.40s | G2** Lifecycle success; obs=gga-1:blarglike:828; state="success"; refs: e068fd2a1912456fa0e6ee0f269ae203
- **41.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:824; refs: 6399558504e34e90aceb57b35df660b4
- **41.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:832; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 6 times through 42.6s; refs: 1ad5913986dc49fa80d9968ffc5bab1f, 0749518a65444cf1bc1ddb3c455b8b90
- **41.60s | G6** Action trial completed: 205990f81eb147a1a9f147f27664fadc; obs=gga-1:blarglike:832; refs: 76103de1b29c44a290d3e895590e269f
- **41.60s | G2** Lifecycle success; obs=gga-1:blarglike:832; state="success"; refs: b6a8b05bc11146b5afbf64c49cc70e79
- **41.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:836; state="uncertain"; refs: 4434c3961892448ba2f66bd7711a3202
- **41.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:828; refs: 41d1b95e113244eca73d5a7e1366ccd3
- **42.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:840; reason="lifecycle_state_not_applicable:uncertain"; refs: 3a713742ca3241958e7ba435394b5e93
- **42.00s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:840; reason="lifecycle_state_not_applicable:uncertain"; refs: 0d4ce9429dd34b7889fb1e37413ba9e5
- **42.00s | G6** Action trial completed: dd61c78812fe42e09f2089b75096e505; obs=gga-1:blarglike:840; refs: e1f5afd9b43e4a078121a8e4d2316153
- **42.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:840; state="uncertain"; repeated 3 times through 42.4s; refs: 6500c704ac8644819b39b01795978b56, dc579fd5ba5849ad9df77bf3a93dd6e0
- **42.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:836; refs: ec4fd9170cff4947a96da1395a44eead
- **42.40s | G6** Action trial completed: d739ef88d90240839ae34a2d36e735a2; obs=gga-1:blarglike:848; refs: 3e7d4e7971f148bfb0f07f3050a83fa7
- **42.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:844; refs: 029dc19168f94fc099594a3295e1aafd
- **42.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:852; state="success"; refs: afc8db607fcf4b87b1200731e167a872
- **42.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:856; reason="lifecycle_state_not_applicable:success"; refs: 365097b29f654312b47e1aa0cc74a73d
- **42.80s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:856; reason="lifecycle_state_not_applicable:success"; refs: ab84fdc9f9a84f979e8cf36d65dcd060
- **42.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:856; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 43.0s; refs: fd06ccbbf5b243ddae02e8405794ef30, 8ad1f506c52e4b64bba0c4f428e506e2
- **42.80s | G6** Action trial completed: b4e708aa97104a7fac41033eaa25ef83; obs=gga-1:blarglike:856; refs: dd8cc5786bac4b82acfce74c740a6b02
- **42.80s | G2** Lifecycle success; obs=gga-1:blarglike:856; state="success"; refs: 2c6f16e31943473b804b4e028e9f10f3
- **42.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:848; refs: e259aa6350b14b2b99f13f5fce921bd7
- **43.00s | G2** Lifecycle success; obs=gga-1:blarglike:860; state="success"; refs: 7c08179432704c0792bd339c87fafbb9
- **43.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:856; refs: b44b486f781741a0bc90ccf719ea7b0e
- **43.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:864; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 43.8s; refs: c08f4a34728547f79165a67dfcc7c2a4, 46c3d782955543e398e626f54675f98c
- **43.20s | G6** Action trial completed: f0b9ff71befd4368b5effdd64dd1b25a; obs=gga-1:blarglike:864; refs: 92929d9cf275468ab7591c1fbb8f7741
- **43.20s | G2** Lifecycle success; obs=gga-1:blarglike:864; state="success"; refs: d7d1e607c9c3449e9b6bb051702409cb
- **43.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:868; state="uncertain"; refs: b07e401f70d444de9f07ad682f9c871b
- **43.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:860; refs: 96905569c2d74757830130fe6d078fe6
- **43.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:872; reason="lifecycle_state_not_applicable:uncertain"; refs: b7dd9dc630284346aef9eb0a34f455aa
- **43.60s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:872; reason="lifecycle_state_not_applicable:uncertain"; refs: 3448b6ba57e64860b80183429335d1d5
- **43.60s | G6** Action trial completed: 9e6bc4fb4381402ab3a87c6a7a552744; obs=gga-1:blarglike:872; refs: cb9295d4d1ed477cbfcbdda1f3a8f4ac
- **43.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:872; state="uncertain"; repeated 3 times through 44.0s; refs: 2a34052ea97742eb8a845501bea040a4, 72af8469119742bd96b6522d06134c65
- **43.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:868; refs: 09fadb7cee1548679cdbb37fbcac0f31
- **44.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:880; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 44.6s; refs: dd4da3421f71488bb2f5084c5067460d, 03040ae444aa45e1b9b0ef3b7c9cb074
- **44.00s | G6** Action trial completed: 6e7064bcaf6d4ff18b184da1829dab85; obs=gga-1:blarglike:880; refs: 0ed9c24c2b2442a8ac7bb1a9b0251305
- **44.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:872; refs: 6840514d78b2490bb8c6de8353f78330
- **44.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:884; state="success"; refs: b3bf90adba0441c99701eee2e0e9843d
- **44.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:888; reason="lifecycle_state_not_applicable:success"; refs: 3157b7cff890444a8263b5640ec718e2
- **44.40s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:888; reason="lifecycle_state_not_applicable:success"; refs: 49cbc0dba07d46058051efe91ef630bb
- **44.40s | G6** Action trial completed: 3d9db6c7cbff4faab3c1a1f771a47cd3; obs=gga-1:blarglike:888; refs: 4d16924c0a8a4387a1e61d68c34fb01a
- **44.40s | G2** Lifecycle success; obs=gga-1:blarglike:888; state="success"; refs: bc24563d35234483a1ae6cef517064d7
- **44.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:880; refs: f8cf6be07c704ab6ba0872a247c6e59e
- **44.60s | G2** Lifecycle success; obs=gga-1:blarglike:892; state="success"; refs: 6becd78cd358404f8434f1db573b7c33
- **44.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:888; refs: aadeb83a46af498db7fc47ce73bb2e1d
- **44.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:896; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 45.4s; refs: 356518dbc8244465b2d0fb40f7a3db78, 4044742c76e14dc8ba14b48e6964b28c
- **44.80s | G6** Action trial completed: 0dfa703676e344b795e333d8108d66a9; obs=gga-1:blarglike:896; refs: 6c35b340f39c412797c072466900cc53
- **44.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:896; state="uncertain"; refs: a7090c83237e4c10971ae96febb92280
- **45.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:900; reason="lifecycle_state_not_applicable:uncertain"; refs: fdbc30e741f8442aa895590298dcc7d3
- **45.00s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:900; reason="lifecycle_state_not_applicable:uncertain"; refs: 81ae1d3933954a398de889d824b8ed14
- **45.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:900; state="uncertain"; repeated 4 times through 45.6s; refs: 59df8c03f98d49eaa7c63dc9396b8caa, 67d444a2ee1c4e38a1203600dbda023b
- **45.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:892; refs: 817ba326531d48f091bc8893a6c87b05
- **45.20s | G6** Action trial completed: 38c45112a5b54f70bda153526f380ba5; obs=gga-1:blarglike:904; refs: 50027adc2bad4be4b8a3bb29e5fbdb02
- **45.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:900; refs: 468a4eebc12f4b3094d9ac683bfeb2ef
- **45.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:912; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 46.2s; refs: 0b3fd5ea1e0a4816b5e01fe247b39047, 5ec24c1378a84cc4b658206b2400ae47
- **45.60s | G6** Action trial completed: 2a1d6f10e75e49409665b9d9b0304e56; obs=gga-1:blarglike:912; refs: 0fbd753bf7c346fe9768efe022d08458
- **45.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:904; refs: 3af84e0123384c09b79a7596b7d56ce8
- **45.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:916; state="success"; refs: 0a6ef493fea5499ebfcb96eca73471c1
- **46.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:920; reason="lifecycle_state_not_applicable:success"; refs: 45ffdfc7b7714f5caccf16fe06267866
- **46.00s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:920; reason="lifecycle_state_not_applicable:success"; refs: 3bdcd577f3ee4e8f8a67c7f8fb18ab05
- **46.00s | G6** Action trial completed: 0d0401f74c8c4f32b495b92c5b552109; obs=gga-1:blarglike:920; refs: c655e3a03d9c4868bd6a4046b77d6bf0
- **46.00s | G2** Lifecycle success; obs=gga-1:blarglike:920; state="success"; refs: 596b4d40c8604bddbe9d0ed3340af33f
- **46.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:912; refs: d64f74dcdd954139becbbb1fc0f43702
- **46.20s | G2** Lifecycle success; obs=gga-1:blarglike:924; state="success"; refs: 89158aa8ac9844b89e5d46b61c31ef59
- **46.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:920; refs: 440c45c65afc4f48912724104b0ade3a
- **46.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:928; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 47.0s; refs: 8aacd8ff13a54c84ab1820e805d45daa, 283f7b2e48fd4c5c9c5ea65c42321161
- **46.40s | G6** Action trial completed: d59784258cf54a59b92c117bab1c52f4; obs=gga-1:blarglike:928; refs: e9ad33ff505146ffb6cd79be5bb155e5
- **46.40s | G2** Lifecycle success; obs=gga-1:blarglike:928; state="success"; refs: 7ea2cee75022475bbfa282c244e55746
- **46.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:932; state="uncertain"; refs: 7204abab26de4378bc5245efcb2c8b2c
- **46.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:924; refs: 7bab63953f7d4d349b5368d2eb71fab6
- **46.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:936; reason="lifecycle_state_not_applicable:uncertain"; refs: adb97bdce8fc4eb6804a30d1947466af
- **46.80s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:936; reason="lifecycle_state_not_applicable:uncertain"; refs: b94665640f8f46edb45060fb8e695381
- **46.80s | G6** Action trial completed: edfa94d903fd40729ccc76fc91f8d592; obs=gga-1:blarglike:936; refs: 267a5b6239fe4ec1aa552e31cdc2b0f9
- **46.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:936; state="uncertain"; repeated 4 times through 47.4s; refs: d1472e19881b47fa9560daa80d57e41e, 6a9bd1aa0c7e4737b98532cef0af21db
- **46.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:932; refs: 9f0c849b83614c84abdebe9f44b8e381
- **47.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:944; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 47.8s; refs: 3a14c6f654424f4496d40302dd95dbcc, 1291f1b614e84b8c997a992bc59be12c
- **47.20s | G6** Action trial completed: 07a8a6123df0453a830b41c4711981e9; obs=gga-1:blarglike:944; refs: 1ff3a53b8a704c36a7ee635798ce68e9
- **47.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:936; refs: 23fca3e51ab14512a24d14a07c2bc9b5
- **47.60s | G6** Action trial completed: cca27bbb1f38435e93f919a5b031734a; obs=gga-1:blarglike:952; refs: 12a4c66d49c64c5ea8469062aa2b1c3f
- **47.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:952; state="success"; refs: fbf09d7a7df44e91bd43de560f903009
- **47.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:944; refs: 3bfa3c2c091347d7a9d5e8f67cdd9a20
- **47.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:956; reason="lifecycle_state_not_applicable:success"; refs: 98bf08d2b55e4c048432bea771203c16
- **47.80s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:956; reason="lifecycle_state_not_applicable:success"; refs: 66e2dae71f484c68b8e6759687278a30
- **47.80s | G2** Lifecycle success; obs=gga-1:blarglike:956; state="success"; refs: df40db5739b147edb7ab34386cb32ae7
- **47.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:952; refs: 6adeb5005de14d0888505241da4bd623
- **48.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:960; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 48.6s; refs: 0d916e71c0494b08a02c5c9e47e40fbf, ba803a4e816e4411b3ed9dd6a6ef5f89
- **48.00s | G6** Action trial completed: 4f3ee01db7ef4128bc1ec8444b7afe65; obs=gga-1:blarglike:960; refs: f151db1c9e3b4a2fb874338036ae769b
- **48.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:960; state="uncertain"; refs: b3f928ae00174d18af2fb6c68f40650b
- **48.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:964; reason="lifecycle_state_not_applicable:uncertain"; refs: d6cf9d18fbba471183c9b533ecd07866
- **48.20s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:964; reason="lifecycle_state_not_applicable:uncertain"; refs: 6a7fe5e4fb0e43acbb57a2a0fd587dd8
- **48.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:964; state="uncertain"; repeated 5 times through 49.0s; refs: f1763e8bf787447f878c181ba3cb0c73, e2250eb9ae0d448db7be32dc607b4d7b
- **48.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:956; refs: 6d4798f5576e4146bcf20a83b3833ec4
- **48.40s | G6** Action trial completed: 720678ab2f024ebb98270a2963a12c73; obs=gga-1:blarglike:968; refs: d0b9e6c1918a45bd81062ae23e486f0f
- **48.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:964; refs: bcbd2331719c45528727adceaf726680
- **48.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:976; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 49.0s; refs: 3f30493236124908b3c7b18da3c4e4e8, abefc2de83e447eca45b3e66a00e6042
- **48.80s | G6** Action trial completed: 1c8e389405364df3bc82eb4bcbdc5bcf; obs=gga-1:blarglike:976; refs: aaf9c3dcecfe4683bed144599a4f4581
- **48.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:968; refs: 59fd338f12834547ad5b8d6d4860f312
- **49.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:976; refs: c5e6b6118eb04269a8fe2b47b37fa796
- **49.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:984; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 49.8s; refs: bb8647f2b8364728ab899dcf0f0892c7, 6b511ebede6c42a88edc20fd191bb451
- **49.20s | G6** Action trial completed: a4754c4ac39b4d969bf11bf7addb0eea; obs=gga-1:blarglike:984; refs: e8c1265877aa45f0b2a0d8fb9a4af154
- **49.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:984; state="success"; refs: e344f59ec26945c18afcd6530356b404
- **49.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:988; reason="lifecycle_state_not_applicable:success"; refs: c9e549a15fec4b72bdb41de3a2c03eb8
- **49.40s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:988; reason="lifecycle_state_not_applicable:success"; refs: dee2d3ed940c4743b03ef0a7d100eb99
- **49.40s | G2** Lifecycle success; obs=gga-1:blarglike:988; state="success"; refs: 49394f6cdbb04b4fa5379833b0e20621
- **49.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:980; refs: 4f46f823fe584e70a12c4de2c9e13299
- **49.60s | G6** Action trial completed: d23e75315de9451697e906a0b8fe5765; obs=gga-1:blarglike:992; refs: d098d5a273f74a2c8bbb154da42d77fc
- **49.60s | G2** Lifecycle success; obs=gga-1:blarglike:992; state="success"; refs: f76920fcf03b4bac87f0cffd2e0bd82c
- **49.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:988; refs: 90abba74abe1450ca28aab67c8d4cfa0
- **49.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:996; state="uncertain"; refs: 541d62c116f3444bb51b3ec958845243
- **50.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1000; reason="lifecycle_state_not_applicable:uncertain"; refs: ea678bc18dcb40b4b440ed3340784e4b
- **50.00s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:1000; reason="lifecycle_state_not_applicable:uncertain"; refs: ce7d865a99494645a850b980be8611e6
- **50.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1000; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 3 times through 50.4s; refs: 39e2fd1f37ab4b2b80d732ed5b124fa2, 490fa60769874171a7c2eb195a3c5190
- **50.00s | G6** Action trial completed: 1e08422f5d7d4ce78e076b48ae29e95a; obs=gga-1:blarglike:1000; refs: de4ef91ef57f47588f8c56ab19a67be9
- **50.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1000; state="uncertain"; repeated 4 times through 50.6s; refs: f4d2cc388de244129f9a43fed0c874e9, 87b96b4c9aed4ea49e7e4f78112ae9bf
- **50.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:992; refs: 142b0bd8e9de4d3b8d0f7fc61348490c
- **50.40s | G6** Action trial completed: 889d87f0310345e1aeac193f1bd45d3c; obs=gga-1:blarglike:1008; refs: 24fdb6f5baf64741aca101fc059ce645
- **50.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1000; refs: d9240ff35f8746bf830d302f08d0f1da
- **50.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1012; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 50.8s; refs: 27e664b60d6b4d6b8c4649a5c6f46004, 88e89fa77e6f457e9c40a64c2b30b452
- **50.60s | G6** Action trial ended: a479c720e5a74137b80188b634dc91fc; obs=gga-1:blarglike:1012; refs: 251b91c1e7644b3191773db016948297
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1012; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 51.0s; refs: 4b61957e58054a9a839f78c6812db686, c122d92cd73a402eae2a7fce585ac1f5
- **50.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1008; refs: 8f1746752c4a480586f5fb07d64cebe0
- **50.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: ac45a352ed254628ac1971f633fa6bee
- **50.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1016; state="success"; refs: 9049646d574246aa86d60d2490f3ca3a
- **51.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1020; reason="lifecycle_state_not_applicable:success"; refs: d2fb87d5b1e840379ac9c6a071b84320
- **51.00s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:1020; reason="lifecycle_state_not_applicable:success"; refs: 37464ecf929e46328a68c1f4df207cbd
- **51.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1020; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: ff5e2b24b6084564a9f52da7a5d3b660
- **51.00s | G6** Action trial completed: 30edc21b1bc948e984ec0048f2aaf0dd; obs=gga-1:blarglike:1020; refs: a36cc8c85fcc4a5eaa155554673d984e
- **51.00s | G2** Lifecycle success; obs=gga-1:blarglike:1020; state="success"; refs: 0db63879f80d409294b726926caed076
- **51.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1012; refs: ada8879e9d79449eac83d16c7d6e9f9f
- **51.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1024; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, strategic_preference=-0.2, switching_cost=0.035"; visual=unclear; repeated 2 times through 51.4s; refs: 048d0dae850447549b758ff7ed56afad, b40c431eafdd47a89cc6bef100341a88
- **51.20s | G6** Action trial ended: 312d315676894d558cc245feaf3b9228; obs=gga-1:blarglike:1024; refs: 00a1c4d8253344028be30744e4d8ef61
- **51.20s | G2** Lifecycle success; obs=gga-1:blarglike:1024; state="success"; refs: 0fdf1ab145f74b24a41917eb8daa9ba0
- **51.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1024; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 51.4s; refs: 716e58f6379244c482322bbca98ecfda, 45527ee8a65142cebece19853f0b68b5
- **51.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1020; refs: 9168f65253e14568a1bbecc0d7e88678
- **51.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 45690a2975fc476696319c9896d64a9f
- **51.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1028; state="uncertain"; refs: 368e5850c3cc43d1945a07615a04c814
- **51.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1032; reason="lifecycle_state_not_applicable:uncertain"; refs: 04089f53175b41a3821576652e056677
- **51.60s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:1032; reason="lifecycle_state_not_applicable:uncertain"; refs: f9d10786f83344518ab625c82f4e9c20
- **51.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1032; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 51.8s; refs: 6bcdd0b9aa0f41829ff8ad2f1fe5294e, 6bb1aef2253e49da8a10e640fe97a3af
- **51.60s | G6** Action trial completed: c90fc116f9f6438e8c5b4dd4ad68ef17; obs=gga-1:blarglike:1032; refs: 5c36a60e0a7845b184f280e3ee45d480
- **51.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1032; state="uncertain"; repeated 4 times through 52.2s; refs: 877daf4010ff4407a3e4a4c55097ea62, fe979173f23249338a280e70ba70dba5
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1032; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 42 times through 59.8s; refs: c81df0e9e8f44441888e270c467e7a7a, d7f50540dcb443f4aa590ff898eb9efd
- **51.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1024; refs: ad40594758e14365a6592d4f45ab8a01
- **51.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 6083c8fedd50419891c730d42fc42b3a
- **52.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1040; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 52.2s; refs: c8a97971c1104af3baa5226ce996d7b8, 8d33e0bda4b34eeba78e2c7b1969b662
- **52.00s | G6** Action trial completed: fbcbb899247540a4a980492159b6940a; obs=gga-1:blarglike:1040; refs: 4d3c52c5e8d149daafc91aeb169e7be5
- **52.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1032; refs: d8a22c9a926240c98860f6fbae33146b
- **52.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1040; refs: 6d2a87a2551d4df3b785eb6bc1982867
- **52.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1048; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 52.6s; refs: d26207b51c0046499431207fd14bbbed, d9b21f08d649464e934b1ac347f278f7
- **52.40s | G6** Action trial completed: 9bdc8f1b73674f58ae26073f0958a06c; obs=gga-1:blarglike:1048; refs: d4892dfe98c6449792147f420fadc797
- **52.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1048; state="success"; refs: 2568f4b2205c4ae59ea7b1073784e6b5
- **52.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1052; reason="lifecycle_state_not_applicable:success"; refs: 91acde73b1c34471ad65a258a3ecf4d5
- **52.60s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:1052; reason="lifecycle_state_not_applicable:success"; refs: 1614470a1ba44c7797cb4c353fda260f
- **52.60s | G2** Lifecycle success; obs=gga-1:blarglike:1052; state="success"; refs: 58681e0f32824ebb811c90250cc0494b
- **52.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1044; refs: e6dc6dfa3c5b4373816fc5a0620bdcb8
- **52.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1056; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 53.0s; refs: 78b0dce4039b468aba92396f25b520b7, 91fca21ea8514f4ca87e6512f4f7e8ca
- **52.80s | G6** Action trial completed: 074c95b924ff493bb9ce2243297cf393; obs=gga-1:blarglike:1056; refs: 84c9d31e0c234ecb978eef5ba78e887c
- **52.80s | G2** Lifecycle success; obs=gga-1:blarglike:1056; state="success"; refs: f7542801393c4b3196851b0463ce4880
- **52.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1052; refs: 6676af469b8e42189f2e96b4e15ef49a
- **53.00s | G2** Lifecycle success; obs=gga-1:blarglike:1060; state="success"; refs: 42877d6ad22f4c1a81262010e5230a90
- **53.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1064; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 53.8s; refs: e1d0e5638d894309b7faa50549b0ba9c, be5e0d05c679490bb357ac7cf1dccbec
- **53.20s | G6** Action trial completed: 358e6cdeb787460989bc998ff0006e9f; obs=gga-1:blarglike:1064; refs: 270acdb2ddaa484fb39397e56fcf8f9f
- **53.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1064; state="uncertain"; refs: 2fdf526efd3141a8bb31449824c41153
- **53.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1056; refs: d88b68d8368b45ad821de4b5ecb575a0
- **53.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1068; reason="lifecycle_state_not_applicable:uncertain"; refs: 2335c8eef0fd4ae9bcd6943926af3e19
- **53.40s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:1068; reason="lifecycle_state_not_applicable:uncertain"; refs: 7386a407416140249d8a96e35ead7537
- **53.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1068; state="uncertain"; repeated 3 times through 53.8s; refs: ced5929297f74096b47b3798d605c904, bae21f86fab342279c74aeea8900a633
- **53.60s | G6** Action trial completed: f9306ddb5b444467885545f408928574; obs=gga-1:blarglike:1072; refs: 3f1ce597d0fe4daa812b17000ccf7a0c
- **53.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1064; refs: 008e1f9299694203a0af04f8fe0d005d
- **53.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1072; refs: 51fdeea6faa7402faef3b04bdb60aed0
- **54.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1080; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 54.6s; refs: ac53a571db754e4581be1986fe93c360, b6a81436cac745878e1f117463fb4e3e
- **54.00s | G6** Action trial completed: 61010051c02a4f9ebafb0bc79ee67e38; obs=gga-1:blarglike:1080; refs: 461134c076c74c38b7d90f3097fd43c8
- **54.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1080; state="success"; refs: e98c94311d6c460b9fc2bcea028fd3cc
- **54.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1084; reason="lifecycle_state_not_applicable:success"; refs: 2a5517f4219148de8b4919bf8ff445fe
- **54.20s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:1084; reason="lifecycle_state_not_applicable:success"; refs: 847c7cc625524b4facb316601ea4f6fa
- **54.20s | G2** Lifecycle success; obs=gga-1:blarglike:1084; state="success"; refs: 178012a2948643b4a640b384b84b5e7d
- **54.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1076; refs: 4615aa0d3a2a44258f21d086ebbd071c
- **54.40s | G6** Action trial completed: e887d3bb33994e3ea64a28069bb65f07; obs=gga-1:blarglike:1088; refs: 783dc94db83946d9b7391710dad26c7b
- **54.40s | G2** Lifecycle success; obs=gga-1:blarglike:1088; state="success"; refs: de45c8bdb1034755b773db5dc080f7cd
- **54.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1084; refs: 7d1643a907da44c39bb5eb79d56f9b97
- **54.60s | G2** Lifecycle success; obs=gga-1:blarglike:1092; state="success"; refs: 7c91be96153b428db1f85b2dccbb9e3e
- **54.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1096; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 55.0s; refs: a91f751ba2674f9bb75a4ba4689a00ff, 4319f89244d04db1b82e5baeb4b9cb88
- **54.80s | G6** Action trial completed: c391b1d383b749b0854bf63b452170c1; obs=gga-1:blarglike:1096; refs: 8be0fc19aee9478595d6867ccea84006
- **54.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1096; state="uncertain"; refs: 4116f61d338f490cb870eeab4c10fbd0
- **54.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1088; refs: 1b1d2940f0564c71bd3ef97727f41ada
- **55.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1100; reason="lifecycle_state_not_applicable:uncertain"; refs: 8f03a21b4b5946f98d0eaa525999384d
- **55.00s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:1100; reason="lifecycle_state_not_applicable:uncertain"; refs: 372ab49c59094596b64dfac2c37e124b
- **55.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1100; state="uncertain"; repeated 3 times through 55.4s; refs: 787127dbcf2c46c6aea4051d45310634, 3425f0873d114e688efe126949911d51
- **55.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1096; refs: 41bdc5e696604c5cb7d1f100be6f5b57
- **55.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1104; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 55.8s; refs: 8ca3364017604f618234dc100e1cd53f, c860d24a6e55408297f43c43cd5dcb1e
- **55.20s | G6** Action trial completed: 74b615acf0f34b84a2f0bdae254b6f63; obs=gga-1:blarglike:1104; refs: 4d8f74a51b48424a9a8c421f421d8da4
- **55.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1100; refs: 48b24098cac942b8b435acabd7b997ee
- **55.60s | G6** Action trial completed: 56d83fff8aa44d9d8ede8f7fed7cb679; obs=gga-1:blarglike:1112; refs: 35b634bbe3464946bf0fe05eef6cfb90
- **55.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1112; state="success"; refs: a1ac1c6c8dd74fb29d2b73ccdf26a7ef
- **55.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1108; refs: 0aecef3da6c249c2823a17ee882bc52f
- **55.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1116; reason="lifecycle_state_not_applicable:success"; refs: 9ba5cd0856d94ccbadf57f5050aff4a9
- **55.80s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:1116; reason="lifecycle_state_not_applicable:success"; refs: 9450ee29ce794db1a04dfc7148be26c3
- **55.80s | G2** Lifecycle success; obs=gga-1:blarglike:1116; state="success"; refs: 7bd0d3692f8748abbbf6f6fed2e20092
- **56.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1120; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 56.2s; refs: 0b88dc0a7f874dba8f02ddc13e03e887, 81a9fde1d16848ddb75a311ff6a31e04
- **56.00s | G6** Action trial completed: 2853c51ab9464b6595fe89aff0ddb283; obs=gga-1:blarglike:1120; refs: 75839a6c8e524525950849b93b20c8fc
- **56.00s | G2** Lifecycle success; obs=gga-1:blarglike:1120; state="success"; refs: 33316d16cd3e44b98dd80e4518d6f138
- **56.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1112; refs: 5fe26c8aab0145f487396a19f5e028f1
- **56.20s | G2** Lifecycle success; obs=gga-1:blarglike:1124; state="success"; refs: eff26d0b075d4124a0ac4e40a6b8c987
- **56.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1120; refs: 147b676958e243a6b72a0f0ac5e25bad
- **56.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1128; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 57.8s; refs: 23beb97257dd4fce968e78e1afb6a347, 3ce89c87ca3c42098cca099c2c19fee6
- **56.40s | G6** Action trial completed: 0963bf2ae0b84e4cb54177ebed857a5f; obs=gga-1:blarglike:1128; refs: 0514aba8d3974547afd31563417a4791
- **56.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1128; state="uncertain"; refs: 7c25331bb8684ca4b4b9a9ded9fdab9f
- **56.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1132; reason="lifecycle_state_not_applicable:uncertain"; refs: 99dfc8141466460ea4312db7102a6c4e
- **56.60s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:1132; reason="lifecycle_state_not_applicable:uncertain"; refs: c259d22bf80443f6860c4de97f19142d
- **56.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1132; state="uncertain"; repeated 4 times through 57.2s; refs: 29716c3008ad4f58bdc742fe75ca73a8, 05829297eb36478b88f9a63c5e59e331
- **56.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1124; refs: 1c84ffe6ea274ce085bbd6d645ecdec8
- **56.80s | G6** Action trial completed: c943fd451e804d898c09197d301c8e2d; obs=gga-1:blarglike:1136; refs: c06242dea16041278aec92dad180dc49
- **56.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1132; refs: 259f1ec26ff24c6a8dc41ee1fe10ff5d
- **57.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1136; refs: d70f22068c6246f6b8b14bcbd9883f54
- **57.20s | G6** Action trial completed: cf1db8d24c2d4b2d819b8e0dd3c811ce; obs=gga-1:blarglike:1144; refs: c7d8602baac84c30adbc2af0385b5acb
- **57.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1148; state="success"; refs: 877d2bb6a24140eba5dcd0ed17cfaf25
- **57.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1140; refs: 0eafc79bed7843f8a36c7c01fc681398
- **57.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1152; reason="lifecycle_state_not_applicable:success"; refs: 94e482bd36894b68a78a8cedb98d0488
- **57.60s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:1152; reason="lifecycle_state_not_applicable:success"; refs: e5924e09fbfe40cdb31d0bcdc4df6fe5
- **57.60s | G6** Action trial completed: 51ba1f953f5c4760a17835129719f7fc; obs=gga-1:blarglike:1152; refs: c7ef65c8a61d47029db53b66a1a64c80
- **57.60s | G2** Lifecycle success; obs=gga-1:blarglike:1152; state="success"; refs: fb8dac8853fd4937800b5cc29c387cac
- **57.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1148; refs: 8773b1620fbd4977b311977326ccd870
- **57.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1156; state="uncertain"; refs: 53ac39adc87845e4b8a49b92e6227987
- **58.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1160; reason="lifecycle_state_not_applicable:uncertain"; refs: dfb55edcd6a94587b641a981dc2d6f74
- **58.00s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:1160; reason="lifecycle_state_not_applicable:uncertain"; refs: fcaf61bc9bee4c859192d29cbdf3911f
- **58.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1160; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 58.2s; refs: ffa43615d749457eb6211fde619da1e7, 05f04c81f7014015a5e8367cf37e9169
- **58.00s | G6** Action trial completed: e7bd192f3ab045c0adc585e0b768da64; obs=gga-1:blarglike:1160; refs: 5cd96630899847a28857201059c58be7
- **58.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1160; state="uncertain"; repeated 5 times through 58.8s; refs: 117e600f8ae54784a7d68eaed5dd0da8, 56b90c0f20194dff90d82b2e6a03cfc1
- **58.00s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1152; refs: 64ed83a619ae4f848fefc6a04d462a8b
- **58.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1160; refs: ccbc216d1b8340cf927f0cf92fdfcaf9
- **58.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1168; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 59.0s; refs: 58259d299f65453a99e8efa6dd09e100, e68f65fe5032430192b4dca6f9d9ca81
- **58.40s | G6** Action trial completed: dd1b88712cc94ac89fa122cfca1373a3; obs=gga-1:blarglike:1168; refs: 6c6b0d77b43d4f74a8834dfdb85bf3bf
- **58.60s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1164; refs: 7cbf739515e04ab3a7715f14a79749b5
- **58.80s | G6** Action trial completed: a07d580fe80548bfbee973fe3b52f31f; obs=gga-1:blarglike:1176; refs: 5bd8fa8e293049c480f012e521dd586f
- **58.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1172; refs: 576118863dba48149b0e5dcb000d4ebf
- **59.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1180; state="success"; refs: d4b1d7f17b794c4ea624a014db0ce73c
- **59.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1184; reason="lifecycle_state_not_applicable:success"; refs: 5f93fe691f964ae6aec56deb932cfe67
- **59.20s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:1184; reason="lifecycle_state_not_applicable:success"; refs: 6b2e6478e6364bf08a85206c19417622
- **59.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1184; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 59.4s; refs: 07d30a129e30494c95fd81f9fcc04414, b781b8ae3f1444d48ef8181820609c29
- **59.20s | G6** Action trial completed: 83611225a93740fc9a84fa347107f9a4; obs=gga-1:blarglike:1184; refs: 8c1bfe502f044f9e82de907428349114
- **59.20s | G2** Lifecycle success; obs=gga-1:blarglike:1184; state="success"; refs: f1fcdb4e976347a294c10dc9516435b7
- **59.20s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1176; refs: 7a1ec9f4bf53431a845b0be643c785f4
- **59.40s | G2** Lifecycle success; obs=gga-1:blarglike:1188; state="success"; refs: 819b883cc44e4b11a7797251bae4fc32
- **59.40s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1184; refs: 661985401b214c288ee133337854352f
- **59.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1192; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 59.8s; refs: cd1373200bf142d7a0e2f9555899a2fa, 9a6e47255f1d4c06aff64785d07dfc2c
- **59.60s | G6** Action trial completed: 73e2541776724541bac00fd9c7e6c99d; obs=gga-1:blarglike:1192; refs: ab3b82765166461da6837250d51d0d1b
- **59.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1192; state="uncertain"; refs: 395d133a2b3e4c148d3b0a5beb9d7677
- **59.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1196; reason="lifecycle_state_not_applicable:uncertain"; refs: ebfade4e1d0344a8a29688fd796db849
- **59.80s | G5** reward.measurement_skipped: floor_score; obs=gga-1:blarglike:1196; reason="lifecycle_state_not_applicable:uncertain"; refs: f9d91f0c08654e00ae51dee4f1be0001
- **59.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1196; state="uncertain"; refs: cf87756dd2d9459cbdacfc8ad4d8d1cc
- **59.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1188; refs: cf2bca80d8994a0ca246287f79b3d9a6
- **59.80s | G3** G3 inference context validated at 40% utilization; obs=gga-1:blarglike:1196; refs: 6702e546e1204f91b23252e2b672e42b
- **68.79s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:1024; changed_cpu_decision=true; visual=unclear; repeated 2 times through 69.0584580169525s; refs: cea960e7187d465ea912317a7059c344, b1211a83d7a641b5ba4ab59f615827f9
- **70.12s | G3** Tactical recommendation selected; obs=gga-1:blarglike:1044; changed_cpu_decision=false; visual=unclear; repeated 25 times through 80.21390401897952s; refs: 27878635b492486489d7fcd9e4307f3d, 4e42208efdc24539ae67feeeb13a1701
- **81.52s | G4** Inputs released during interruption; refs: 6c265908f9734acb847d63cd7e9b31a8

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 3 | 0 | 0 | 0 | 3 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | unclear | inconclusive | 0.52 | associated | `e888c0089cf24bd592dd956c9a99cf4d` / `gga-1:blarglike:532` | The supplied pair shows a traversable corridor and a stationary-looking player, but it is keyed to observation 160 while the confirmed dispatch cites source observation 532; the visual state cannot be confidently attributed to this action. | e888c0089cf24bd592dd956c9a99cf4d, d4a768a739c14b8a80375b87ab31f95d, data/experiments/V10.2.17/blarg_opt_i3_unionfix60/episodes/blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg, data/experiments/V10.2.17/blarg_opt_i3_unionfix60/episodes/blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike/screenshots/frame-000000164.jpg |
| blarglike | cpu | unclear | inconclusive | 0.38 | unresolved | `55334fb658be4d3d8a9bd6fba4ff5197` / `gga-1:blarglike:40` | The pair is visually incomplete and does not match the dispatch source observation, preventing a grounded judgment of whether left was appropriate. | 55334fb658be4d3d8a9bd6fba4ff5197, 4b582db04c1a4d248ae86992704d2d1e, data/experiments/V10.2.17/blarg_opt_i3_unionfix60/episodes/blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike/screenshots/frame-000000044.jpg, data/experiments/V10.2.17/blarg_opt_i3_unionfix60/episodes/blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike/screenshots/frame-000000048.jpg |
| blarglike | cpu | unclear | inconclusive | 0.39 | unresolved | `82ae538036c142b9a1f62b6efbbef1d6` / `gga-1:blarglike:48` | The pair is adjacent in time but does not match source observation 48; map movement alone does not establish that right was a suitable action. | 82ae538036c142b9a1f62b6efbbef1d6, 6df1a58bd5354696ace9e79c44f61e44, data/experiments/V10.2.17/blarg_opt_i3_unionfix60/episodes/blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike/screenshots/frame-000000052.jpg, data/experiments/V10.2.17/blarg_opt_i3_unionfix60/episodes/blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike/screenshots/frame-000000056.jpg |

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

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 2, "timed_out": 1}

Classification freshness: `current`; classification duration: `82.547s`; investigation duration this resume: `384.973s`; cumulative investigation duration: `384.972s`; per-issue limit: `200s`; new calls: `3`; recorded calls: `3`; reused results: `0`; remaining budget: `1216.649s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-01 | incomplete | incomplete | 109.535 | 200.0 |  |
| V886-01 | timed_out | timed_out | 200.09 | 200.0 | TimeoutError: investigation exceeded 200.0s wall-clock budget |
| V887-04 | incomplete | incomplete | 75.347 | 200.0 |  |

Codex reported 3 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


