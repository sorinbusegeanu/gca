# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.25", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 31.589802936650813, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5dce933c723045a1923635a9fce220bf` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c9e934d84e3c40afb2976e34be8d485d` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `23a72119b5b54e5a8a816ae210d6d6e4` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a2017c5ded0f4d9d8dce31abd6f92eed` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `056f3419703146b0bf25b839f2a9d2a2` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `87559ece30144bf8871ccc4506b473ab` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0d3710bbac824d02971075d683e737d4` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b9308aad0ccd4e1fbfa1314144b8c6ee` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5b5504dca1614cce843a3096425bdbfd` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f3669e07ec8c4304b7b945e006b44257` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `42c9e123f1934995aa08630b112facf7` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `19e26311da364739acaaffdc10f7a7cd` at `2.6s`.

### S-02 — Input-grounded player identity evidence: PASS
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 2, "physical_input_events": 281, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `21d20f47b1354e368f5e368f42529258` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `47ccc3f6eb114db0a591f9c3966f9662` at `3.2s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_1601_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.22"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5599, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 3, "samples": [19.18775744002778, 20.956236574915238, 8.076471648993902]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 4, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2158, "prompt_tokens": 67854, "total_tokens": 70012}}, "bytes_written": 18232703, "dropped": 0, "dropped_essential": 0, "events": 5537, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00014099502004683018, "instrumentation_overhead_s": 0.8021964394720271, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 12, "saturation": 0, "serialization_s": 0.18473167612683028, "total_instrumentation_overhead_s": 0.8021964394720271, "trace_bytes": 18232703, "trace_writer": {"bytes_written": 18232703, "dropped": 0, "dropped_essential": 0, "events": 5537, "flush_complete": true, "flush_duration_s": 0.00014099502004683018, "instrumentation_overhead_s": 0.8021964394720271, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 12, "saturation": 0, "serialization_s": 0.18473167612683028, "total_instrumentation_overhead_s": 0.8021964394720271, "trace_bytes": 18232703, "write_errors": 0, "writer_busy_s": 0.6889658219879493, "writer_terminated": true, "written": 5537}, "write_errors": 0, "writer_busy_s": 0.6889658219879493, "writer_terminated": true, "written": 5537}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.078188, "p95_s": 0.0847, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.01378733298316248, "p95_s": 0.017297589918598533, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.112834, "p95_s": 0.1254, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a26bad7670454062aee79c5a66a70c17` at `81.53616814198904s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.31525958701968193 s; successful requests 296/296; stage samples 1181.
Value: `{"recommendation_age_s": {"count": 293, "mean": 0.29218764504761063, "p95": 0.31525958701968193}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 293, "mean": 0.29218764504761063, "p95": 0.31525958701968193}, "inference_s": {"count": 296, "mean": 0.06378934745019227, "p95": 0.1063678729115054}, "preprocessing_s": {"count": 296, "mean": 0.02017198711149143, "p95": 0.03517191403079778}, "queue_s": {"count": 296, "mean": 0.02392133976634894, "p95": 0.03873530891723931}}, "submitted": 296, "successful": 296}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 1, "cpu_agreement": 0, "dispatched": 2, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 293, "selected": 1, "visual_view_counts": {}}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 281, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 298, "cpu_suppressed_by_lifecycle": 17, "dispatched_actions": 281, "effective_actions": 285, "physical_inputs": 281, "selected_action_decisions": 285, "selected_decisions": 298}}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 19.187757, "p95_s": 20.956237}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 19.527607070980594}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.4848484848484848, "lifecycle_s": 59.4, "observed_s": 28.799999999999997}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 2, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 19.527607070980594}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_1601_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 19.269105493091047, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "late", "objective_request_delay_s": 0.01619084004778415, "provisional_before_first_decision": true, "request_id": "74c62b4f56a040f39da97b30ae885754", "stage_timings_s": {"commit_s": 0.062014578958041966, "eligible_wait_s": 0.0014654030092060566, "inference_s": 19.187757, "request_preparation_s": 0.00026268395595252514, "route_to_request_created_s": 0.0008841119706630707, "scheduling_s": 0.0148102369857952, "validation_s": 0.0009576899465173483}, "validated_objective_delay_s": 19.267448200960644}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261208_1601_r01_01_blarglike_blarglike/trace.jsonl` event `d0b30d12bbe54c0684fb8cbac64cf8d9` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 40, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_1601_r01_01_blarglike_blarglike", "guidance_event_id": "0723c8576d274a278e6ae1a161848d61", "guidance_request_id": "74c62b4f56a040f39da97b30ae885754", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1601_r01_01_blarglike_blarglike", "guidance_event_id": "ea7d8620d62940ce991a0291bbafb4c8", "guidance_request_id": "74c62b4f56a040f39da97b30ae885754", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1601_r01_01_blarglike_blarglike", "guidance_event_id": "da18d8db76bd4760947e37ce5d587c65", "guidance_request_id": "74c62b4f56a040f39da97b30ae885754", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1601_r01_01_blarglike_blarglike", "guidance_event_id": "c585e0d824914b8dbf615295cd0fb0d3", "guidance_request_id": "74c62b4f56a040f39da97b30ae885754", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1601_r01_01_blarglike_blarglike", "guidance_event_id": "8da8d5d629e6443bbbf47c09fc9e25ed", "guidance_request_id": "74c62b4f56a040f39da97b30ae885754", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0723c8576d274a278e6ae1a161848d61` at `14.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ea7d8620d62940ce991a0291bbafb4c8` at `15.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `da18d8db76bd4760947e37ce5d587c65` at `15.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c585e0d824914b8dbf615295cd0fb0d3` at `15.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8da8d5d629e6443bbbf47c09fc9e25ed` at `15.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `951ad323001e4a2d9e195fec51f72406` at `15.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `90e13aa111634d559fd4b2d6717ba313` at `16.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1d540eb21c134e1e9ab350f6c2fe8ce3` at `16.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5c56a3135ef24d1eac378fd18c195610` at `16.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `49706ad6805347429d96a102a4fb590d` at `16.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1aab584c508441a6b33322ffac4d57c9` at `16.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0a6fb1070898424ca26ddc0b7d9541c2` at `17.0s`.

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
Value: `{"context_reuses": 0, "events": 293, "malformed": 0, "scene_transitions": 0, "trial_events": 293}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 219.289 | 0.008911874907047507 / 0.011716634966433048 | 298 / 0 | 281 / 17 | 0 | 0 | 281 / 0 | 281 | 0.23946674491835632 / 0.2592884129844606 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 296 | 217.817 | 0.08419541446956164 / 0.14168851601425558 | 296 / 0 | 1 / 292 | 3 | 0 | 1 / 1 | 2 | 0.23319436196470633 / 0.2428796850144863 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 293 (100.0%) |
| Strategic LLM | 4 | 2.943 | 16.073488666666666 / 20.956237 | 3 / 0 | 1 / 0 | 0 | 0 | 1 / 1 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 4 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 281}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.008911874907047507 / 0.011716634966433048 | 298 / 0 | 281 / 17 | 281 / 0 | 281 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 296 | 0.08419541446956164 / 0.14168851601425558 | 296 / 0 | 1 / 292 | 1 / 1 | 2 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 293 (100.0%) |
| Strategic LLM | 4 | 16.073488666666666 / 20.956237 | 3 / 0 | 1 / 0 | 1 / 1 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 4 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/293 | 0.0% | no attributable action-effect or objective-progress evidence (290); recommendation rejected without an execution outcome (3) |
| Strategic LLM | 0/4 | 0.0% | no accepted, applicable guidance influence record (3); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 146 / 1 | 131 | 131 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 2 | 150 | 150 | 0.0 | 0 |
| 60.0–81.53637633298058 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `0deffbc0d47b4223bb0c1364f2f8236d` |
| 1.2 | 0 | 0 | 0.0 | 0 | `955709914cf64754abf89b8f0594722f` |
| 2.2 | 1 | 1 | 0.0 | 1 | `4e26c0a91b5b4cc3a6620e4e743a0fa5` |
| 3.2 | 1 | 1 | 0.0 | 0 | `a1e12f18b8974b51875310e3954638fb` |
| 4.2 | 1 | 1 | 0.0 | 0 | `583a5400efe84fbd8b57900000fb7964` |
| 5.2 | 1 | 1 | 0.0 | 0 | `1f6b9588d43845b6a4114d1fbe7ead52` |
| 6.2 | 1 | 1 | 0.0 | 0 | `68ac64ff183042da897d3a56afdd8bd7` |
| 7.2 | 1 | 1 | 0.0 | 0 | `f413cfa23ee7482583db70025197fa26` |
| 8.2 | 1 | 1 | 0.0 | 0 | `e7a57d7a808f4bdf8f00093a43654018` |
| 9.2 | 1 | 1 | 0.0 | 0 | `32bd5a2b8b6842cd9436bb0f221dbb76` |
| 10.2 | 1 | 1 | 0.0 | 0 | `2f1fa982ed204309a652772db699de3d` |
| 11.2 | 1 | 1 | 0.0 | 0 | `a6292e9f89b34e50b9eff65a822a4680` |
| 12.2 | 1 | 1 | 0.0 | 0 | `0491e13912e541a9812167e0055a394a` |
| 13.2 | 1 | 1 | 0.0 | 0 | `4bbb3a6be1a5424a90275ebbfc92c6fd` |
| 14.2 | 1 | 1 | 0.0 | 0 | `876bf355750440cfb2d3f2c20d98ab9a` |
| 15.2 | 1 | 1 | 0.0 | 0 | `0da9bfde928a46dead5f1bfd56eaaaba` |
| 16.2 | 1 | 1 | 0.0 | 0 | `8852da7b6dfa4155a4c833e0feedf26a` |
| 17.2 | 1 | 1 | 0.0 | 0 | `2122ca4fb22e4f83a7ff2b2d443ed0ef` |
| 18.2 | 1 | 1 | 0.0 | 0 | `91538934daba403db7ec3bcce8f5d9be` |
| 19.2 | 1 | 1 | 0.0 | 0 | `6b1d29f80ac941fab5f70b83d38b9945` |
| 20.2 | 1 | 1 | 0.0 | 0 | `07d4b96c07e947d2b2ebedd63b16e2ff` |
| 21.2 | 1 | 1 | 0.0 | 0 | `2116188c53614bd29a36e923bcf69ae2` |
| 22.2 | 1 | 1 | 0.0 | 0 | `b20b4381f39d4d33861421d77799dfd6` |
| 23.2 | 1 | 1 | 0.0 | 0 | `41895ecd0720452e9265cb463a162c0a` |
| 24.2 | 1 | 1 | 0.0 | 0 | `09e3b1c84d0142579dc7bc907df9b4d3` |
| 25.2 | 1 | 1 | 0.0 | 0 | `2e72b78389744e37ab2a239efd964245` |
| 26.2 | 1 | 1 | 0.0 | 0 | `ba48ceb430b94b59aa5fc53bdc263509` |
| 27.2 | 1 | 1 | 0.0 | 0 | `c72850da88b7490e87578d2a1319c7cf` |
| 28.2 | 1 | 1 | 0.0 | 0 | `386cd4e9181144a8937c72c124bd14ce` |
| 29.2 | 1 | 1 | 0.0 | 0 | `855fa26309a64c4eb3b2b70a95ef9bde` |
| 30.2 | 1 | 1 | 0.0 | 0 | `751dcb170fbe4db2a76a6241e4e70170` |
| 31.2 | 1 | 1 | 0.0 | 0 | `cc93163f0a2347cc9d240e57e4f983a9` |
| 32.2 | 1 | 1 | 0.0 | 0 | `1b59388e09a8418bb2c0c16d2558b7db` |
| 33.2 | 1 | 1 | 0.0 | 0 | `b42fc74fcdf747ba8043131d8502a47b` |
| 34.2 | 1 | 1 | 0.0 | 0 | `b7a01b6a1ce34b1dba4fb6226abd47de` |
| 35.2 | 1 | 1 | 0.0 | 0 | `53e2ae2e432246298f64b23fdff55eea` |
| 36.2 | 1 | 1 | 0.0 | 0 | `9843f9bf2cf14eb285cb5745f19cb664` |
| 37.2 | 1 | 1 | 0.0 | 0 | `eba08f3a3a3c4f4c8084e278678d31ea` |
| 38.2 | 1 | 1 | 0.0 | 0 | `025fb647e462400dac5d46543f13b50a` |
| 39.2 | 1 | 1 | 0.0 | 0 | `ba6f3f093fb446f99a28de4268b11ec5` |
| 40.2 | 1 | 1 | 0.0 | 0 | `0894d7b781854b179bad90eb5c5c9fde` |
| 41.2 | 1 | 1 | 0.0 | 0 | `e1b68b45c6ef491d9431c098ec800547` |
| 42.2 | 1 | 1 | 0.0 | 0 | `0624a54e187a4d24b885e5098ff5177b` |
| 43.2 | 1 | 1 | 0.0 | 0 | `62376bf6cb3a4edb927e66da5fd430d1` |
| 44.2 | 1 | 1 | 0.0 | 0 | `2aa4c499017a435ca74bf5172b6d7df5` |
| 45.2 | 1 | 1 | 0.0 | 0 | `b35f114fbcab49e690355da7eaf1e65e` |
| 46.2 | 1 | 1 | 0.0 | 0 | `e44714417f7d4dd4bd1a2d270798276c` |
| 47.2 | 1 | 1 | 0.0 | 0 | `7752bb666d6b4c83b10a4e92ec431123` |
| 48.2 | 1 | 1 | 0.0 | 0 | `7eca3f6e81cd4c8a8dfe932831b40b96` |
| 49.2 | 1 | 1 | 0.0 | 0 | `28f0cb9cba6b4aa2b39af41ae2fa6be0` |
| 50.2 | 1 | 1 | 0.0 | 0 | `1f31dd5cd7ab4ba0943a62f6a0237b88` |
| 51.2 | 1 | 1 | 0.0 | 0 | `e5cedbde34e5427a9aea96abf067fe51` |
| 52.2 | 1 | 1 | 0.0 | 0 | `4732a9eab0fc47fb89cabfef425bf470` |
| 53.2 | 1 | 1 | 0.0 | 0 | `96c3d1cec66849b3809f10dfe6fba38a` |
| 54.2 | 1 | 1 | 0.0 | 0 | `db2e699618f04b6f81727e13a893e469` |
| 55.2 | 1 | 1 | 0.0 | 0 | `5495a811d48841c9bc25cbfefd2145e7` |
| 56.2 | 1 | 1 | 0.0 | 0 | `c861a07591624213824696ebb896970d` |
| 57.2 | 1 | 1 | 0.0 | 0 | `9697107f3f224692b77505d21498f5d9` |
| 58.2 | 1 | 1 | 0.0 | 0 | `7c4ea5b4695f4ed89f356e6e48484e43` |
| 59.2 | 1 | 1 | 0.0 | 0 | `297fb8b8f0e24636aa669b695eb6faaf` |
| 60.0 | 1 | 1 | 0.0 | 0 | `ed6230c21a3742daae888a24a7714e08` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `60014097f1844372a588f62a83f31ee9` / `gga-1:blarglike:76` | 22d3a3a142dc4cb68a95ad7c4e4fa8b2, 8a32fb3deee94cab8be75e6f8d510394 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `82af629cbdcb44b5a65d66cc8ce3ed2e` / `gga-1:blarglike:648` | a6c377dc9bbb427b87a13f9237362675, 234143cb136c42ee8fd7adc4721428cc |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `82913006d2074e2b82227d8adbd51714` / `gga-1:blarglike:940` | 4fd11f23a6d04e60b72d417a87f79f1c, 916f4442646e496c8f09c79b6c328a14 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | a26bad7670454062aee79c5a66a70c17 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=293
- **Strategic LLM:** insufficient_outcome_evidence=4

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 1 | 0 | 0 | 0 | objective_model_unavailable=1, another_strategic_request_selected=2 | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | indicator_discovery_or_registration | no_indicator_definition_proposed=1 | e9d93ce154e74651995f2c0bddccdbbb, cf61c87b97f94452ad15665bf4c283e7, ada2276c7c36483ca97bbcf77e9b501e, 87d9809a696f4359ac064e11bf8e870c, 92ef4ef555f64bb19691a2012e39449c |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 48 | 6 | 145 | available (251) | no_positive_active_gameplay_evidence=250, two_frame_activity_or_title_transition_confirmation_not_reached=250, no_confirmed_post_dispatch_gameplay_input_interval=248, feature_frame_not_fresh_valid_or_same_episode_scene=247, current_terminal_loading_or_overlay_evidence_blocks_active=99 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_1601_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 8300bcd6f7ed4912bb19c7871701390e
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 4a4bf210782646248cf7700a817a6c5e, e394513012ae419da41c508594088134, 73d4f78e225047f892a463d645c71168, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 272c3d5198534067b554d32971297ef4
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 38.2s; refs: e9d93ce154e74651995f2c0bddccdbbb, ada2276c7c36483ca97bbcf77e9b501e, 87d9809a696f4359ac064e11bf8e870c, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: d18d2881f01d4f968abc243a16f62882
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 5dce933c723045a1923635a9fce220bf
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; repeated 2 times through 1.8s; refs: b3ff67ba9a6c4f17b4a5dd29fc179c86, 0b01d6927fdc4c2695b28799dccf7626
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0c503f83e9944597b550056f9fcf8320
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: ab3dd10bccf1410dbbdc54320fb211f2, 26a8215f9f40469aa2ec9d4e36696ab8, 602a5d2ba32847a59fbe1db93a13afff, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 6a987f10cfa0478683bd633cb34a3d23, 26edd044f1ff4a69b823056c594effe8, 4cd492ea63e14e4c96809d908100dbce, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c9e934d84e3c40afb2976e34be8d485d
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 8c66c9a173164c318462d893fceb6f0b
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 10d546bbf91c4862bb0af86e6b88689c
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.29, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.29; entities=[]; refs: a2017c5ded0f4d9d8dce31abd6f92eed
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 87d36334fa4240218652d8ee8365c46b
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 9ed2ed29246746d0afc84fe32610a1e6
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 526631055cc24888afafe7ecb581d861
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 3fd11fee9b914113a04fc037375d4793
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 5294cb71cf9f47459c4b00b9d108d9dc
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 0923195a424c462b94a7878429f07f7c, 13b53b813ba6435789e3361aaa47a2ba
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 8f3d2b652eed49f5bc9122990ca5d8fe
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: b47186b9d268452b81f8527ae545d6e9
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 05fd82ad9dfa4d7ea81de28f379f3115
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.13, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.13; entities=[]; refs: b9308aad0ccd4e1fbfa1314144b8c6ee
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 5535bf9971ca45c7a7bf4cce6daa6be0, f4a92b361edb4927a87facf69eb94980
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: d4907252e6784325b2fab27d98d3ed11
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 12 times through 4.2s; refs: d7da820edf374cfdbc5e299e546a888c, f56fb42e41c54cdca069126cebd3c12b, 9eb2da86fde64dffae83132723f5fbd4, +9 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: ee388616ba904a11864b2be745a73c9e, 5cce67e930724de0a36a9004b50ec7cf
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 63e90ed741a44f6489ec42ee16c801b5
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.12, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.12; entities=[]; refs: 5b5504dca1614cce843a3096425bdbfd
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 1482e7c573a946d7896fc12b1d8cb3d4
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: b6f01dc9c6014e28b7072192fd874e07
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.12, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.12; entities=[]; refs: f3669e07ec8c4304b7b945e006b44257
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 2f7e5bfb3ae24117b4a32bf6782bdc05, f4fbc5ab66cc41eaa776916eec64f352
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 0718f9cd99e947e7aa3dedb3d5578ff1
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 6b63b0d91f7948a6839faa6d46e963e1, 10115ff45fc34653b220d61e06090236
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 87cf405fc7be4500902c1bd31cd4a5d9
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.12, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.12; entities=[]; refs: 42c9e123f1934995aa08630b112facf7
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d3c340fbd7d44eb0b5438a930feb28ba
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 6b9fd87e8781406195c061c02192ced6
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.35, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.35; entities=[]; refs: 19e26311da364739acaaffdc10f7a7cd
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 0a3133ae4d224d1e9013a96ac600af49, ccd3fa453fa84fff9f2a588b1f24f167
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: 0c59e8aab8a549498d4f63022ca1a71c
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 3.4s; refs: 57ab964cba904472944902e5db878064, ebe7cc32020447e0bd599ae487fbb36e, f62a62e4f0a146b1a8ebeeab0d2a28f1, +1 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 961915dd723c43618cedc10a29292991
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: a8b56b84453f4994938c01cd5770eebd
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: cf8cb4d80f09468aa8630cdedc911e5f
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.64, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.64; entities=[]; refs: 21d20f47b1354e368f5e368f42529258
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.4s; refs: 589e61547d6f4f6688878fff09b4fa21, 03bfdc97010b4e759a16eaa14a9947df
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 3.6s; refs: 65c40546b8454caf8097f824f72bc425, 86e781e1e0de4e1f844d4dc465b32913
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: da54689aae7e4d3183d9429758d9e828
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 635c923269664a12b888cf44b5bad5d7
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.49, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.49; entities=[]; refs: 7fe7cc5d5e474670b3ad11799deb3306
- **3.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:72; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 9c8f293fc7b14026ae2730b4e002c5e6
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:72; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 7.6s; refs: 6491f50abd9c44e2a91abf7fefc4d279, 6a4677802caa46718f3772302bf4dc08, d9ec53a0a6c443bd9c2376d598ec5ea4, +18 trace refs
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 05cb16d330914949abd32525e013afcc
- **3.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: ac4fc7d2fbbb4237bb42fdd4234708a4
- **3.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:76; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=appropriate; refs: 311c2646eacb4962b7ee7cc83a3c1283
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 113eeb0489e64f83b79c2eba753775fc
- **4.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:80; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 19 times through 7.6s; refs: 7485eba4944f46608ae59df2c25b9a22, 224ea3b0e8f14837853def67392e0059, 0f7eb163eaf8488fbe21bffc5e0759c2, +16 trace refs
- **4.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:80; expected_effect="produce the documented effect of ArrowDown"; repeated 10 times through 7.6s; refs: 35b77bf4a52e4c73a8fa05bafa0bcec1, 0f90bf2e296e4df5a0e62b4eb6a3a615, 14445937b00b44f3a6aff32d957cd1e4, +7 trace refs
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 332e0126ef494b90a40ab7955f7779a5
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 4762e560eaf4484991809aa4801d172a
- **4.38s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:72; changed_cpu_decision=true; visual=unclear; refs: 77fe1f50383b447dba99e3e7aa35eebb
- **4.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:88; state="active"; refs: 24751efa606645d98d8d8d47dbce8676
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 4c91706d515544af847b753236dd8b8b
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: badd542bcb504232b379f7abd5538eae
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: d57b0884a43c43c989eb94abf3120191
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: a512093558814f8fbfa8acf5a510009d
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: eb970ba0633e470b88e5695bceab845a
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 6e6f3c86f40748f1a9d14085e792b162
- **5.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:108; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5d750622cabd4832acea2ae8c6808a58
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: bc48d35040bd400ea964b14e6e7ae217
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 95f84bf57fc54b7bab21716b299ad53e
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 5d48589b09324371820a70b55d713443
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 2c6d96c6416b4ed19423876a8c1aea53
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: e72908cc628743b483ff400928b35c68
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 505c036470124a748b607b7b4c334f5b
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 0fadec6466d5490dab40d842b22e5b19
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: e1618e0d4ee04a1db5e645dc04353035
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: b716e718006849fba97e0faa3cfc2282
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: e7472f58fae141afbee65d1e26f01d7c
- **7.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:152; repeated 2 times through 9.2s; refs: 12738d9c24c64a6794a8364ace609723, aa83f5d6b2ec4d15a6e958c469da6752
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: f720846396d24a178805e87cff1cfdc7
- **7.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:156; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 35 times through 14.6s; refs: 373bdb74c053485a9850362a9c451ce8, b9c6ccca24d642df83162c2fd50976be, 83508247d6e1401d9d606788b15d2309, +32 trace refs
- **7.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:156; expected_effect="produce the documented effect of ArrowDown"; refs: bedcad9195dc4eafb6370aa12cb02ae0
- **7.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:156; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 31 times through 13.8s; refs: f348851e9db9498d90a6fdaf0d48494d, 5803119075904521bff4805df5dcd135, 56393c6a79244202938a7f5fec5401aa, +28 trace refs
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: ef53e20270ea4d7ea5e8c463f98e94a4
- **8.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; repeated 3 times through 18.4s; refs: 42ed485aa76a4e30a39f00561c2237d3, d5e878c319814e84ae34a9f8dfc56d98, 43f975ba9e6844c4b74e3e32415eeb5c
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 380824682f6445b58a2c00bce358ce3c
- **8.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:164; expected_effect="produce the documented effect of ArrowUp"; repeated 16 times through 14.2s; refs: cefee633baab4d7988186cc1b91b326d, c1adf79474fc4b08a332f8c5acf8aa14, 85593c8e1b8c48789e5faf8722ddb32d, +13 trace refs
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 000c964181634692a799c00194acd693
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 973e2d7d73654d6392ebd88ac66f5a6d
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 49a39e580e7d4a43a85360bc74cfaeec
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 1bc4168fc7b44902bb70637c64d8a06a
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: ab9d2c50eb154ad8bf53c8b6e5217bcb
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 4eda5f090e524a99b4385fb01fec9808
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: b6bcdd5c8eb3403b8e8edac3d71420ab
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 06e9ed5d267b4ec883ee6e4a5838f409
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 84cc5d1a04b04c989dbc84d149f33814
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: a1b0adddcbcf410ab7a508dbc3f96768
- **10.05s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:156; repeated 119 times through 41.8891852759989s; refs: 82d0b33ee2ce404abf6920ca4d4e5ebe, 7d7c1fe9da2b474b979502345d49b881, 43b60311c5f54ec4864e2f3b730394ab, +116 trace refs
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 8c5f8fd1c78d45e99f3c02b547183296
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 7e5a98bfd4614b98a30f0b3e6086e22c
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: c7da6242a475414db4f697de5e9716ee
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: ccc3280bafd0441c97b6783063114aa2
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 58f4753f8e67456ea33d5936c9cded2f
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 6b6fc1c434ee4d7f920aa60e30d7ecbb
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 6d5dd06a78b34f25bf37a683dc180d2c
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 1425d90d76794434a00ccfcee3fadaae
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: e5b2007c49ac4a259814e61c3d5e9f93
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: c1fa72d3a5854535bb8155732ed1ee51
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: a704efabec174ed38064c6f3c375a499
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 094d597a40f145d4a163bd9caf5c0c8e
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 9ace5134f2404226b9268bf54a9e39e2
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 9f21a789b6ea454b827fc23e9a1b2653
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: bdbd4f799fe947dfb92ad4dcc045b195
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: c2c6281e23ad4a7d8d20504a0d207647
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: efac1cdf49d347188df38eaa239bf87b
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: 3aeed939149245019d66cd0c51dc5ea4
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 554ec953548140179bbe4d248c05662f
- **14.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:280; state="success"; refs: 6703c7f14dcd4bfa82060a27ebc09282
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 4caa31bdd3dc4ee3b522ecb16886f65c
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 007a65f71ac54b1eade8631ad408c25d
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: 234d8e07e1e94b5b8656f6c8bdaa4a39
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 14.6s; refs: c7d2396c44504eb49541b603650ba814, 8fc4caab2bdf4717b6fe42bdc6d0cc4e, 1ea3943411db463f8996f149a6902283
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 766fc4ff81144fdc9d49556348223d50
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: e97fc418a3ea4f28814a79c0c5fe046d
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: 0c655e456a37408498a3e4b6d6c87ce8
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: 68e47f82bde44665abbc14113f68cae7
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 6b02a065fb9142f7b253dc922e0ecd06
- **14.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:296; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 40 times through 22.6s; refs: 1705233e8d0a42b3a8176786d63dde33, b8802ff556f34257b07b241b1a8571fa, b757d7f4be98498a90ead895fd1761d8, +37 trace refs
- **14.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:296; expected_effect="produce the documented effect of ArrowUp"; refs: 75da4b807aa840c59ef1a68c6545e7b6
- **14.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:296; state="uncertain"; refs: 2d3d289e305649f89424114f0532b627
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 15.6s; refs: c6a7a14ba40b47d6b37f40953a49cb4e, d7269fcd361447b1a4cbb714f084231e, 0de997f77f884229a8c279de369be8be, +2 trace refs
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 346ebb2feda548f98399156e18d5b9ff
- **15.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:300; state="uncertain"; repeated 4 times through 15.6s; refs: c3de84ec794a4267a4d12ef1f0bdd6a3, e9ddbbeb61aa40c0b3e81a89974ed7bc, 477db37a30e34c58b400b60b4f6ca7fd, +1 trace refs
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: b2039edb290e4f75a317a5774c94dd78
- **15.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:304; expected_effect="produce the documented effect of ArrowUp"; repeated 17 times through 22.6s; refs: 1606e73785d445499852990cd0c88c37, dbbaa7e9a5d64fa2b406bf5a3565c7e6, abe381e9d545420cbcf833a9cf7b273f, +14 trace refs
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 4cbcebcde0c94e23b4172b4fec367799
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 041ff436311d454785c7550cd33b5dc1
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 66904013cce34fd3808d62330ee3c60e
- **15.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:316; state="success"; refs: 62269fb2656743f7af1f30de4063b079
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:316; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 42abe7a2d613486a828592dddee36a47
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 8b32e44c6534457fa6ec8861a4bfdd1c
- **16.00s | G2** Lifecycle success; obs=gga-1:blarglike:320; state="success"; refs: 336b3dfe3d1e4cedb0d2da6e8636816c
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:320; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 16.2s; refs: 36ced940ec444b9e8047630dda0a999e, e7a8799d24214c749bf0b103cb62b9e3
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: 04f02428fa7c4fc89068e107a2eb9282
- **16.20s | G2** Lifecycle success; obs=gga-1:blarglike:324; state="success"; refs: 6d841740a1e642b58979b8e1cff9a5f6
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 9a3f167d04f14f5a8c89631d598fe469
- **16.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:328; state="uncertain"; refs: 34ef4182dd18477fae1c2b43e825adc9
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:328; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 17.2s; refs: 183026f166344afda61968e8aa32a177, be90b929690248cfbc8cb824b54b2674, 6dcc71f566e543bfbaeafae775ec8ae8, +2 trace refs
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 47b3b89e30b741008a7b2bc342294220
- **16.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:332; state="uncertain"; repeated 4 times through 17.2s; refs: e160b793430c4518b3c678587fea7d19, 01223f32d0c2409e8e4a55f51e80aba6, 2db6634787dd4c20a859af9b42605acf, +1 trace refs
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 8377ff23c65847f68ec36e4878a2b637
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 36d4fd66edb34630918ef80d607f98de
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 79ba9795a29c42c7b0b50951c7243823
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 2b40aaa5512c4ec4bf2540a7f295971e
- **17.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:348; state="success"; refs: a507bd65b4d8489aad988d087cb9e978
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:348; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: f6b3a6fa244f47fba173507b89ea51fc
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: bc3a5f37047e4af8a8fe01bf73270cbc
- **17.60s | G2** Lifecycle success; obs=gga-1:blarglike:352; state="success"; refs: 315b8c3bce3b49afb439a155eb07b752
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:352; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 18.0s; refs: 776b1c08719542418fe2ea2846c6fcaa, 1697c4fcc2d048e4a8e68372f9f1c3f4, 09350d8b70e544358c1f4265c62b12cc
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: 94e5816928bb4bf5a5c0b91ec2ecda71
- **17.80s | G2** Lifecycle success; obs=gga-1:blarglike:356; state="success"; refs: 2305a52b25e94869ac25a27ec5d13cb8
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: f2dc27d1374c4c7ea19e98be7f2afc55
- **18.00s | G2** Lifecycle success; obs=gga-1:blarglike:360; state="success"; refs: 9f469801fae44591a082aba908fef40a
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: cccafd6a4d6d4d269737acd973e2324e
- **18.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:364; state="uncertain"; refs: 0b9c56baa869449a8582bb4b5dee0a36
- **18.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:364; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 72 times through 32.4s; refs: ae6af53b7bfc4c44a97438f842773ec7, 6ef5d67edab14b888ac89b61b86e525f, 7c4eebc14dd144d9bb48bd8960027729, +69 trace refs
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: fd82a3550d784b54972ac462385b2179
- **18.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:368; state="uncertain"; repeated 3 times through 18.8s; refs: 038ec43d59be4805a88fe07dce825695, 66124ad8155245e09510afad23471f1c, 0295d7b0e8df4375ba4e20c10c90f09e
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 845ce7ad8d57451696d1fb286af5b5b1
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 0329d2476bab48a5bc6484a0696cf36f
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: b99e78b567a841f388bd5196383b8078
- **19.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:380; state="success"; refs: 865dd21b68eb47e59d8390562f1a14ea
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: c66bd0137c32480abde46c2979da067d
- **19.20s | G2** Lifecycle success; obs=gga-1:blarglike:384; state="success"; refs: c17ec122b4854456bb57191884189735
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 25ec69f1511c463996017e8d76d82b5a
- **19.40s | G2** Lifecycle success; obs=gga-1:blarglike:388; state="success"; refs: 08523d54d8b84f99934ccfc7ab2ceb43
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 965ef827bb3749d598c4bea0aa4bd8fe
- **19.53s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, gather nutrients from flowers and batteries, and descend the stairs before battery runs out.', 'source': 'documented', 'evide; obs=gga-1:blarglike:8; reason="Initial screen is a start prompt and does not show gameplay HUD or player location."; refs: c91e8c2ec7744e7387573e194cbf786c
- **19.53s | G1** Objective validated: Traverse the turn-based dungeon, gather nutrients from flowers and batteries, and descend the stairs before battery runs out.; obs=gga-1:blarglike:8; refs: d0b30d12bbe54c0684fb8cbac64cf8d9
- **19.60s | G2** Lifecycle success; obs=gga-1:blarglike:392; state="success"; refs: 734fd44caeff475a92e36b85597b0dbd
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 118fe0f5b6f74a2a8b5d7086e8791a83
- **19.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:396; state="uncertain"; refs: 354202a037114203a0fa7de788ec7a55
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 0ed83419d99f4b8e801b5e03f23a292b
- **20.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:400; state="uncertain"; repeated 3 times through 20.4s; refs: 3b237556e658415880c106618c0bcf59, 187141207b1f456191d34f304f8625d7, 14789abf770447e1b398997c155e0067
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: f92da82c64d244cca749de144cf0c16e
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: 10f1e6dbfedc47acb7fda9480be45343
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 740494ecec32416f92547f7b82b1bdf8
- **20.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:412; state="success"; refs: 3c0c35fba0464098b1cc71eb9b72c0fd
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 4c836aaf4cb0470b93f650628c3f009a
- **20.80s | G2** Lifecycle success; obs=gga-1:blarglike:416; state="success"; refs: 1867295d6c2f4d7e81d9b17002bdbfa5
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: f89ac1ae18b2434daf6d2d6f4601ee5b
- **21.00s | G2** Lifecycle success; obs=gga-1:blarglike:420; state="success"; refs: e9e730fafc554ac891c38d20f3382fea
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: d0b3b1ce06224b94bdd496c88333fb9c
- **21.20s | G2** Lifecycle success; obs=gga-1:blarglike:424; state="success"; refs: 37f505ad11674974b0f33b6324281b8e
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: 5ced4e6ff58844dc8124a76b41de3214
- **21.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:428; state="uncertain"; refs: 0cd01b917cc541179076f388e745b080
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: 27a3f382744147c8b269188f066becc8
- **21.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:432; state="uncertain"; repeated 3 times through 22.0s; refs: adde516a9f994ecf8c60e93d44b1c480, 68b6d803c3644f018d1cb61a03954e23, 50ab901745e348fc9d0a65c8966e3198
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 8fd610f645554d7297ac1e05ffd3c248
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: 91387e5a7f924e12bf8e96c94af8f0af
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 7267f33fff5d4fe3b04f5b58d2769534
- **22.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:444; state="success"; refs: e30bfd3470c848d28bc37a67c900a6e9
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: 28f26fdfb7bd49be88c7b861cfcad58c
- **22.40s | G2** Lifecycle success; obs=gga-1:blarglike:448; state="success"; refs: c966c55b1db3435791f395018252abe1
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: 1e293e457b3947f4be6c85a6a361370a
- **22.60s | G2** Lifecycle success; obs=gga-1:blarglike:452; state="success"; refs: 4bd97175ebb540cf909acba37fa6820b
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: 21b7d89a579d475aafb1d19ffb1b8614
- **22.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:456; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 48 times through 32.2s; refs: 88fe30f2d6964bdb8932c3f9021d7b72, d5b6bff495404e769d5046bc84118d73, 5a4550ef5b934ac396740a150d75a314, +45 trace refs
- **22.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:456; expected_effect="produce the documented effect of ArrowUp"; refs: 88368003c025450dbfe10e4bc7e0ea04
- **22.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:456; state="uncertain"; refs: 3cac2537c5b04ac2811a2a0b5ba11072
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: bda940243e134f6aa104de3bed7505ef
- **23.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:460; state="uncertain"; repeated 4 times through 23.6s; refs: fc951b046f704ba99ef3f46da8066a0b, 138c54968e4243e39a06ce7d9c3fad4f, 7516a424dec64789854f683145ca4cf9, +1 trace refs
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: 1dae19f2e0ee4274b7e7bbc334b5abff
- **23.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowUp"; repeated 24 times through 32.4s; refs: 926163639e8c419586a58e9e75c3c26b, 1df6af84fb7f48569de4f4529b8376f9, 361a24ab1bd547e3b1426cdaada2967c, +21 trace refs
- **23.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:464; refs: d7886a65cc3241e5b84dd40d2bd167b0
- **23.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:468; refs: ae5c61deac9946078bdd7c7f4fa82f13
- **23.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:472; refs: d3795e9fe98a4b16a35c22be134611f7
- **23.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:476; state="success"; refs: fabe23bbbec049d6ac9c201b0bae9788
- **23.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:476; refs: 9efd73f556034e819b639f9a3c7e1154
- **24.00s | G2** Lifecycle success; obs=gga-1:blarglike:480; state="success"; refs: e583a02503ce45c9b03df755682442fe
- **24.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:480; refs: 9c8d147099554453b908abcba5996071
- **24.20s | G2** Lifecycle success; obs=gga-1:blarglike:484; state="success"; refs: c8bcf4929019481e89000506a37bf35a
- **24.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:484; refs: 42eff3d114e14003b0785ce8ca1e73c0
- **24.40s | G2** Lifecycle success; obs=gga-1:blarglike:488; state="success"; refs: 459866abace24e1ea49fd94ca74f4e20
- **24.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:488; refs: 1fb214f68f474ac2886c4816c6a72621
- **24.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:492; state="uncertain"; refs: f15f40fd4a7546afb0d09dd1e27ced29
- **24.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:492; refs: 656ea1daf1044f0fa2159152716dd4ed
- **24.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:496; state="uncertain"; repeated 3 times through 25.2s; refs: d555ff8d10f248c1ad96ecd86bf82d51, b87ac1fb52564c32a364217e4a3324e5, 1fdd173564104896bb0d0743f885c896
- **24.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:496; refs: 4cbd9e007bd04dcca0c75127602bb6b3
- **25.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:500; refs: 826217d199d244469866358e5ff36f86
- **25.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:504; refs: 7aa67f13c9854601b46d3dfb1252e656
- **25.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:508; state="success"; refs: 3d54efc252b344b0b1a09d9e927f2a93
- **25.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:508; refs: ba54403993914f6092d66c7701d8877d
- **25.60s | G2** Lifecycle success; obs=gga-1:blarglike:512; state="success"; refs: 74f069d25e9d4fadbea3d1fc060152cf
- **25.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:512; refs: f312f76b5cbf46d3a378821fdbabe629
- **25.80s | G2** Lifecycle success; obs=gga-1:blarglike:516; state="success"; refs: ec47ac01dbe040df932b53b2039d6565
- **25.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:516; refs: 2bb739d8dc2f474fb8ac4f21adc888fd
- **26.00s | G2** Lifecycle success; obs=gga-1:blarglike:520; state="success"; refs: 3b4f6ecb589e4ab59091b850d732bf99
- **26.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:520; refs: ebcfe9302de3438ea57ae069aebcb015
- **26.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:524; state="uncertain"; refs: a9a4b9e6c9fc45439e6234f8d228f4a4
- **26.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:524; refs: 072143e20874480a902d139c91249c36
- **26.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:528; state="uncertain"; repeated 3 times through 26.8s; refs: 83977c5938494782a902cd6d68ae6aaa, e25dbc10cdd94adb9be4891ca232b028, d0492cbc165847aba547b10431c4e3a1
- **26.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:528; refs: 3ffd7023b199453b9ffd8746d633a40d
- **26.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:532; refs: fe37f04a8e4140c7bed3bb166df9dca5
- **26.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:536; refs: 0877366609ea4e36bd3af964867f3c40
- **27.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:540; state="success"; refs: f9572623e2d54260ba6681df86206b68
- **27.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:540; refs: d57db749f2944343b5f490107c00e4f2
- **27.20s | G2** Lifecycle success; obs=gga-1:blarglike:544; state="success"; refs: d4f774a65e734889891f960cf08ef0b0
- **27.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:544; refs: 1ca781cfc5a2448c9f55267ea472d0d4
- **27.40s | G2** Lifecycle success; obs=gga-1:blarglike:548; state="success"; refs: 7e51a56a6eb24f1491214e632204bbdb
- **27.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:548; refs: 9e007700ae6e4b9da5293dcc9ae67c2e
- **27.60s | G2** Lifecycle success; obs=gga-1:blarglike:552; state="success"; refs: 2f34fad461354c6faa6bd05ad4b9686b
- **27.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:552; refs: c3ec6f821fd94bacbc7f9c6bb5e93a1f
- **27.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: d56bb2329db046dca8ee84620fd78646
- **27.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:556; refs: dde407bcb6174c8a9bcc0dde7fff2b0c
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; repeated 3 times through 28.4s; refs: 2c3396c9837647cfad12730e5f5d5274, 79a27331890e488e84b218f58a730d10, e1daec8a30774a838d0a32a9cf635241
- **28.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:560; refs: 1431f9f32e75465284dcdf20c505e372
- **28.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:564; refs: 6997bceb9c4347128a8398f6e3739e39
- **28.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:568; refs: adc1e7a5810242bd8c33133bdfb1f162
- **28.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:572; state="success"; refs: 628499df3beb422db1528fb083654809
- **28.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:572; refs: 594bdf180d544d7798c283775625c49f
- **28.80s | G2** Lifecycle success; obs=gga-1:blarglike:576; state="success"; refs: 9eaa6da05ebb44e7ae69aef47c1b487c
- **28.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:576; refs: 54bb077a193f4bce9cfce0f19600b311
- **29.00s | G2** Lifecycle success; obs=gga-1:blarglike:580; state="success"; refs: 4fde275004ee49448ee311ed62676c5a
- **29.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:580; refs: 26172c56365442408235a8b72f578186
- **29.20s | G2** Lifecycle success; obs=gga-1:blarglike:584; state="success"; refs: c303d9bd120c46d698d2d3390d0028cb
- **29.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:584; refs: d58f9b138794448cb489c9dc1329e441
- **29.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:588; state="uncertain"; refs: 16bd2f7a55d74311a883346c659d4575
- **29.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:588; refs: ac95fde3455a41b98b1add9e55f525f2
- **29.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:592; state="uncertain"; repeated 3 times through 30.0s; refs: 62177c055efa4dcbaab0ee3e5284e797, f6388fb563b746a78829d71a3986e797, 738effbd9cb340749056d2b67bfb0796
- **29.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:592; refs: c7fcc268df1b4f9594c7f2a21438c516
- **29.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:596; refs: 960ea864959b44578f7366ffa493e3f6
- **30.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:600; refs: 8d93430e34d74f43a2ea0c27a6406906
- **30.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:604; state="success"; refs: f79077e31b8e4f5d97a69a3655240279
- **30.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:604; refs: 2745cf0c392b413a8de97ec4a4e220c0
- **30.40s | G2** Lifecycle success; obs=gga-1:blarglike:608; state="success"; refs: add8b91fd925405f9263078503fadeac
- **30.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:608; refs: 7d9d7e9cd50841d186316c4eb932f5f4
- **30.60s | G2** Lifecycle success; obs=gga-1:blarglike:612; state="success"; refs: eba420f4d3ca4be78614610b31c84ac8
- **30.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:612; refs: f8887d221397447fb321fa31117bbe05
- **30.80s | G2** Lifecycle success; obs=gga-1:blarglike:616; state="success"; refs: d46858d500e74aac997de097ef07ea07
- **30.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:616; refs: 8194e34dfda74ca88f0d3f26a3abebbf
- **31.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:620; state="uncertain"; refs: 15a7f341e803458bb8f6dfa1f4911628
- **31.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:620; refs: 720208082ff248299c1c96edae05771a
- **31.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:624; state="uncertain"; repeated 3 times through 31.6s; refs: aae5512465c74c43a3aacd25c942e8d0, 55f3f0c014d64c068b71a714a7d0f44d, 2420c5e211ea4620a71d2f16db599ac4
- **31.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:624; refs: b6ad40ad3fd64352b371eb78b0b92ca7
- **31.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:628; refs: 2b1c45cea4524b66a01952129e03b863
- **31.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:632; refs: 04d010dc60f04e6dba867a596113aa8f
- **31.60s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.93, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:632; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.93; entities=[]; refs: 955937fadf7d412abda2917eb4071dd2
- **31.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:636; state="success"; refs: 75de59e6aa7e45469bb5045be67bf40c
- **31.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:636; refs: 9ff0569dbf2d437da7c6c850633defdb
- **31.80s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.94, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:636; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.94; entities=[]; refs: 6e53f726378f48b4a4387031ba8608ec
- **32.00s | G2** Lifecycle success; obs=gga-1:blarglike:640; state="success"; refs: 5422db30a93f4e2984e75cfc0c850c1a
- **32.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:640; refs: d7a5fe5bcb4c4fafb4d175f49acab05d
- **32.00s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:640; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.95; entities=[]; refs: 2e91ab3dfa8b439087e4a14e9ac2bd14
- **32.20s | G2** Lifecycle success; obs=gga-1:blarglike:644; state="success"; refs: 14d4f65aff894ff4acad5ecb0e91f450
- **32.20s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:644; refs: 8af54d6a82484cd6b96147942390a420
- **32.20s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.95, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:644; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.95; entities=[]; refs: 3f26e1d945dd43559c3f1fe66e7c211b
- **32.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:648; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: cfe503b9b4e64acd988eedb506e8846c
- **32.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:648; state="uncertain"; refs: 39317051b3ab40719ee707c05fb2342b
- **32.40s | G3** G3 inference context validated at 15% utilization; obs=gga-1:blarglike:648; refs: 767f8476080c453ba3791710d6eb7033
- **32.40s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.95, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:648; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.95; entities=[]; refs: 454f0f4bf16a485faa30e196eaad6ce5
- **32.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:652; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 32.8s; refs: 4dfd34c92fd547c686b31d7fe565995c, ee20bd0396f44c129529d6f3e69fc410
- **32.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:652; expected_effect="produce the documented effect of ArrowUp"; refs: 5f6ba890e7af4e7fb6faf44493f5f0ef
- **32.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:652; state="uncertain"; repeated 4 times through 33.2s; refs: c07a3e5438594dc89649f6c3ec1e5608, d768a69be11340e4b883bfe18361570d, 30c2ac38a68445ba9bf5f20e6f80863e, +1 trace refs
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:652; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 46 times through 41.6s; refs: 4ace1980086849bd9790aa63d09e8e8d, 898c17278bd64d31aaa53637df800ac2, d89ec5b1b3444e9486a36df6ec8f0f31, +43 trace refs
- **32.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:652; refs: e9fdf50092ae478394f4312c95727cbb
- **32.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 3febaf865a194fb8980230dc0ea7ce71
- **32.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:656; refs: 80324f79c79e48ceb218b27b300641d9
- **33.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:660; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 30 times through 38.8s; refs: ba071fe6b77d4e419212d51b0ef71cba, d4d16de68607441caa4e3cb4496a7c3f, 9d7a2084701744dbafb980acd0cc18a8, +27 trace refs
- **33.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:660; expected_effect="produce the documented effect of ArrowDown"; repeated 23 times through 41.8s; refs: 55c299d1c9174cd6a22aabf1d2106c42, 1d84a06028dc4dc1a48b8220354c9b4b, d847668195d94a60a0602aa34f2ece7c, +20 trace refs
- **33.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:660; refs: 8bb33f6ffb444faa98400c07cebf739b
- **33.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:664; refs: 287b29c9dbe8458ba640cfa7c554e768
- **33.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:668; state="success"; refs: 7cb6502c5d844b7fa8df4eafdbf9b25b
- **33.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:668; refs: e49cd8e529ba4fff85a5e47534435225
- **33.60s | G2** Lifecycle success; obs=gga-1:blarglike:672; state="success"; refs: ec832c9214334db1ad8033b9d443178f
- **33.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:672; refs: e9479d4ad8b647c89b9452bc557fe011
- **33.80s | G2** Lifecycle success; obs=gga-1:blarglike:676; state="success"; refs: 306f9b4399ec44548f1b828d0f3b52aa
- **33.80s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:676; refs: 0082e21e64ec4bda9924faddefa5a4e4
- **33.80s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.95, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:676; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.95; entities=[]; refs: f2503dce2eb84b41b161bbd544e2f22a
- **34.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:680; state="uncertain"; refs: 12c36cda1c77496394e52257c133cc7f
- **34.00s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:680; refs: 1d2c4493af2b4093a8783d32462e2e5e
- **34.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:684; state="uncertain"; repeated 4 times through 34.8s; refs: cc564e5974ee4046b1ac23f4a99398fb, 2b4aea476cd44479b4f151ba0a5eea7f, 55053318a4774076b11c5145a48d7a96, +1 trace refs
- **34.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:684; refs: 95c4b61e32764d069b6aacb8e0474af1
- **34.20s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.95, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:684; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.95; entities=[]; refs: a8e23c4c91d84fb397109ae240ab62dd
- **34.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:688; refs: 7c19fa7164484fba824ce8d378563ce2
- **34.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:692; refs: b035bc4ab87d4644b15aba50fcce525d
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bc5be6276e304892889e98532ab361d4
- **34.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:696; refs: 8cf48f65a3f64d28a84d1730c20f64ca
- **35.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:700; state="success"; refs: 2d3477fbc30c4c7bbe7e653ec527a146
- **35.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:700; refs: 31d4c1b0344f4603bad34cf89336fdf2
- **35.20s | G2** Lifecycle success; obs=gga-1:blarglike:704; state="success"; refs: 43951a2f23d24277811cc0b5471ad3b2
- **35.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:704; refs: bda65238ea3441698f54248172614280
- **35.40s | G2** Lifecycle success; obs=gga-1:blarglike:708; state="success"; refs: a3e1f125ea6a4aeea9fc467155c35713
- **35.40s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:708; refs: 6b47658632964e6e82dc5478204e8fe5
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: a88325a3f76042e7bd8f59bfbf9ee27b
- **35.60s | G2** Lifecycle success; obs=gga-1:blarglike:712; state="success"; refs: 6d2bebfc7d90450585ced9aeb15493ab
- **35.60s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:712; refs: bb0e89cdb52d4858bbadf433706393e8
- **35.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:716; state="uncertain"; refs: 99ee1459513c49078983a825767f7045
- **35.80s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:716; refs: bfee3a833a984c469489633e0a45b88c
- **36.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:720; state="uncertain"; repeated 3 times through 36.4s; refs: 703e55c448ba447b8a5a4e917eaea1f9, 60117c6f99e24e90a285f308723e5789, 818306f67a284e589e99493c486e4929
- **36.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:720; refs: 01bab24a10e742c4975da6c1c15f46af
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 453f6f4d8a2d4684a787747b1a313adf
- **36.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:724; refs: c1115431a2fa48fdae34a010348f8799
- **36.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:728; refs: 8a839124514b449ea8ea8179ebaea42f
- **36.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:732; state="success"; refs: 32ccbdfdcc1a452f9351a4ba89964c24
- **36.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:732; refs: 8ecd6c0b698a4acfa2daae423b14a3e6
- **36.80s | G2** Lifecycle success; obs=gga-1:blarglike:736; state="success"; refs: 15f21fa06bb04f9984690b072c0adf4f
- **36.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:736; refs: 751749670c5f4ec0887e216823b7d7b3
- **37.00s | G2** Lifecycle success; obs=gga-1:blarglike:740; state="success"; refs: f0a837b14a944d97a87d1c67e3c44931
- **37.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:740; refs: 6818fff1b7b142ca99161d0d74abbab7
- **37.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:744; state="uncertain"; refs: 7075d81f17fb4cae8da1953378036514
- **37.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:744; refs: d6cca6eeedad416380a3d61ffb0848fd
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 052cb4e4ceaa4dc89e8903c0bf02ec55
- **37.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:748; state="uncertain"; repeated 4 times through 38.0s; refs: d3fe6bf4898f4bd787b3014e4d0ac7a4, 92096a2a02db4745be5065918a66a7dd, e783ecdc29f94e6083d95390ea89a423, +1 trace refs
- **37.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:748; refs: 60964dcfb68b4f30bd5cdc7d04a39e7a
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b93b5f7d4ffc425b9c2ae1fdc90f7d8f
- **37.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:752; refs: f27caf9920254da596b08d1f3b0e6c34
- **37.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:756; refs: defab62e89a64e79a4c99a6e5015cd7d
- **38.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:760; refs: 01966fc13c714b1eb7bd7525a0cab7d6
- **38.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:764; state="success"; refs: 39f7b89350cb4c6988645050f839b889
- **38.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:764; refs: dd29d6056795475bbd025ef1ef5db72e
- **38.40s | G2** Lifecycle success; obs=gga-1:blarglike:768; state="success"; refs: dccd55c8012a4328a454cfdff93494bc
- **38.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:768; refs: f49ef122c6e94eff81536f4f73d09e07
- **38.40s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:768; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 70a7a272bc1c428bb966e7505fb4429f
- **38.60s | G2** Lifecycle success; obs=gga-1:blarglike:772; state="success"; refs: 3ad5648519fe45a988e787914a3108cc
- **38.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:772; refs: 44984e4c6b674e0780b7ddd60befe730
- **38.60s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:772; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: c26bf35101324819a39e90253f73f83b
- **38.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:776; state="uncertain"; refs: 70c0cc40fb5d45e8b5a00b2fa8c7b064
- **38.80s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:776; refs: 560469c71d2743cd9336b38226994123
- **38.80s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:776; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: ecea10c8ac394c419e47642af9adcbdb
- **39.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:780; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 7f563ee14ac84ac2bc65cb28f2647d04
- **39.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:780; state="uncertain"; repeated 4 times through 39.6s; refs: c7cb3289d2d94f938f2372ba355f737f, 5aef687fbe64414b97e205322dbcba3a, 7668ff6ee05c4430a3ade5e2f084c734, +1 trace refs
- **39.00s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:780; refs: ffb319fb81bf4dd7b8da53481451bec1
- **39.00s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:780; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: bc9e0a919070451cb2a802796541d791
- **39.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:784; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 577c2f5f97be49efb387263b4b9274a0
- **39.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:784; refs: fc245078043d4de6afe4cfb66b817f18
- **39.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:788; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 6 times through 40.4s; refs: 63c8e2bf7f0b4d0a851e492a895af33d, e936a2bad9674c148bc54b2b11207503, d8af72b8b63c4193bf6071ef1a15dbe9, +3 trace refs
- **39.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:788; refs: cc35be55f0394577aae6dd22cf457eeb
- **39.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:792; refs: e069e4638ca04d759136f8ccbd32fcb7
- **39.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:796; state="success"; refs: 62c7528cd58f4284b24f565366536ca2
- **39.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:796; refs: 9f793fa13e264f978ce2cbf218be8338
- **40.00s | G2** Lifecycle success; obs=gga-1:blarglike:800; state="success"; refs: 19e5eccbed124ef4b730d437ac24c1d8
- **40.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:800; refs: 12c926d2de794f3fac1d2f8e50bb43c1
- **40.20s | G2** Lifecycle success; obs=gga-1:blarglike:804; state="success"; refs: 4073ec0fedd0482a9709d3d3f1700624
- **40.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:804; refs: 40d7d558230a472cbfac73f2bc09554e
- **40.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:808; state="uncertain"; refs: c8571237d4a445a09384b984b8ea8cca
- **40.40s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:808; refs: 1cc0543827524c9994bd204f5b9e31c0
- **40.40s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:808; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: af955b4f67be459e8c6d9d12fe1b02e5
- **40.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:812; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 3e149ffb900443bd9b447bdb64e50125
- **40.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:812; state="uncertain"; repeated 4 times through 41.2s; refs: fde7ee1bb7684b3ba601af82d32bfefa, 08a1efb6dd39469397ae35d25daf01ae, d973274a4e6f4518a43d39aa8cb66523, +1 trace refs
- **40.60s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:812; refs: b54be0c5eeec44ffa9f0e97e32c9b72d
- **40.60s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:812; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: c54178007c56472c983bb68ddde5bcdc
- **40.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:816; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 6b8abd7b61be4610ba662c2616de016b
- **40.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:816; refs: 8df15282666842f3b4db64a84c6c4a53
- **41.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:820; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 41.6s; refs: c7b455072b6c4d99aaddccfed4a01b6a, 5c5739e33d5f443b8fd461c83b235103, 059c6b027d8a49468732c3e67a1fb2b6, +1 trace refs
- **41.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:820; refs: 185c4eabee674b048ce8761bf28d1465
- **41.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:824; refs: c0cc28944d064beea1c69944f0c4eb1d
- **41.37s | G2** Entity state changed: resource appeared; state="appeared"; refs: 27dfe12e8626493296cb4530d6f1921a
- **41.37s | G2** Entity state changed: resource appeared; state="appeared"; refs: d2b498aa1cf3475b9a8577777fec8019
- **41.37s | G2** Entity state changed: resource appeared; state="appeared"; refs: a6135700a7cc4f84a03379651917b153
- **41.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:828; state="success"; refs: 22be2d87850f4bd3934f6973e12dcbcf
- **41.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:828; refs: 6855468ca46c4849958a6b7dcaced111
- **41.60s | G2** Lifecycle success; obs=gga-1:blarglike:832; state="success"; refs: 129a361a841642ad9ca1ffd7d874fa49
- **41.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:832; refs: fc6718a6b5e44326a565850c41e52da4
- **41.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:836; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: e892e60f6cd949fdbea5e3e2fd99514d
- **41.80s | G2** Lifecycle success; obs=gga-1:blarglike:836; state="success"; refs: 759eca3220204a0bbb248c4740a0249b
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:836; action={"params": {"hold_ms": 200, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 7e96b8623fe44a0bab47c0949cceed58
- **41.80s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:836; refs: d4ed7d22421f4354a896cc6e7e46e78c
- **41.80s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:836; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 497b1bce462548bd9366b04420d26eb9
- **41.90s | G2** Entity state changed: player appeared; state="appeared"; refs: 483a6b7ab510489595460e9767a98687
- **42.00s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: 3aced1017c3048ccb274a9c67f3702c5
- **42.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:840; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: fea24b5cbaa34210a39e80c5bc4a1667
- **42.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:840; expected_effect="produce the documented effect of ArrowUp"; refs: 7246970530db496382701205397d9c60
- **42.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:840; state="uncertain"; refs: 9caa8dcb9ac54a269fb35ea36606e5b2
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:840; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 43.4s; refs: ea172149ea8245638e5ef96380343c9e, f6b4f58c4bc04e03a1ee5a424c3d9352, 4a48e65779da4768a31a5fe351e63939, +5 trace refs
- **42.00s | G3** G3 inference context validated at 15% utilization; obs=gga-1:blarglike:840; refs: 0b850c6f0ad44e9cbd0c18381f6efc4f
- **42.00s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:840; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 19a01b0f4ec34901b418a66b85910fa9
- **42.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d257079ebc2646fca609c9511986e67b
- **42.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:844; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: dc63db15f1db44a895e8c34b1cfeab64
- **42.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:844; state="uncertain"; repeated 4 times through 42.8s; refs: e46f5a7ae32a43959b7b205b4d1bf2b0, 34fbcdfb738648fabac0daac33016bbd, dc65d90af8924d5d9181d050ab9ddb13, +1 trace refs
- **42.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:844; refs: a4cae269aade435e989c3dd18970407e
- **42.20s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:844; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: f64f86030c874fb093e2efb75e3d0539
- **42.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:848; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 6 times through 43.4s; refs: 8f6c5de67c224a73a1a2397eac19b9d9, f83349f244e341cd8a9f65761e80705f, 281a6c0ad6db472f9ea752527febb9a3, +3 trace refs
- **42.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:848; expected_effect="produce the documented effect of ArrowLeft"; repeated 4 times through 43.6s; refs: a2aa94f127c84d658295d1f97961fdc8, 96e50adaf05047ebb9fada3457b21921, 09fccf208d75400c8e81b94690a642bb, +1 trace refs
- **42.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:848; refs: 29b106ac2f0545928c87b940b781ef10
- **42.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:852; refs: 60eed482a3ef43bd9644c21cdfc22e2e
- **42.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:856; refs: 21e59a2651a746f3848490643be8be26
- **43.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:860; state="success"; refs: 1b35ece8524e4467932e75e6c09f3548
- **43.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:860; refs: 65a3e8d69c3a401290eddc804467f1f3
- **43.20s | G2** Lifecycle success; obs=gga-1:blarglike:864; state="success"; refs: 380aa03300894be4ae14f468cd9e6ed3
- **43.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:864; refs: c6821a14e023498f81db90cb99bfc4d3
- **43.40s | G2** Lifecycle success; obs=gga-1:blarglike:868; state="success"; refs: 6ea0caa4fc234858b668d0dcf1920a87
- **43.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:868; refs: 84a5df7973194ebeb6bfae197624afbe
- **43.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:872; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:7b2aaddeaa:flower:3", "_entity_type": "flower", "actio; target_id="entity:7b2aaddeaa:flower:3"; visual=unclear; refs: a9207406303145e680a72e55449504bd
- **43.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:872; state="uncertain"; refs: a2ec6c633f3b455e9499621e6237885f
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:872; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 9cbe9aa232d24758a92ec3dfd59921ac
- **43.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:872; refs: 301e6f10521842c6827aeb4834d22f19
- **43.60s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:872; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 24229bd8eddf422ea1c8168f728f2648
- **43.80s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:7b2aaddeaa:flower:3", "_entity_type": "flower", "actio; refs: e462426423ab40ec9ab7cf7e7667292c
- **43.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:876; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 37f5bb2ddd9741da9f7997ec1bde130f
- **43.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:876; expected_effect="reduce distance to the tracked target"; refs: e6cfa3c61a7746bf94c45244516f9af9
- **43.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:876; state="uncertain"; repeated 4 times through 44.4s; refs: b5b96cca98b2425398737ce09336d93e, b80db29f9ae444b992f7a1a873aa8b70, c8734c2d2f504d47b0c9c6ed49e02b86, +1 trace refs
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:876; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 44.8s; refs: 9bf7393186e2461e851547f14cdd6be8, c176804fbfc94c59a2593e131448c6b7, 0291cc65d2924baf962b45046c88b843, +3 trace refs
- **43.80s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:876; refs: 3901a1688a48474ab62f028837d6ef46
- **43.80s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:876; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: dfcad6fafaed4c6cb11811f717852cac
- **44.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: ecb781cef8f0479ba29b44f0e6850af1
- **44.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:880; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 7e7fea026bef415a8787f0995256b781
- **44.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:880; refs: b292bcc6a30740baa104a16f35cd774a
- **44.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:884; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 44.8s; refs: e4bbd13f2b124f0ea744e36a376755d7, 76c796d740dd488cb123515122b1a6e0, 94d60e3daf3c4973812ab16a99bbbc76, +1 trace refs
- **44.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:884; expected_effect="produce the documented effect of ArrowDown"; repeated 3 times through 45.0s; refs: d45a47fb55b64ae19035c36e60f18321, 1c0afe5b730a4d228f4e6f9ed1043f0f, 5177f74f50644916bf1b63744fb1f631
- **44.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:884; refs: bea7369626cd41b8ae77c1253a6db31b
- **44.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:888; refs: b3a0309601834ae592fd31d9a3bdace9
- **44.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:892; state="success"; refs: 34948c56ff454d648630d3c478300cf1
- **44.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:892; refs: f9bb89a2377f45598916631853f81d65
- **44.80s | G2** Lifecycle success; obs=gga-1:blarglike:896; state="success"; refs: e4b6332b506146109bc05960a5a56e77
- **44.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:896; refs: a8de5dc7b3914d6b8ff84efcea15395d
- **45.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:900; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:7b2aaddeaa:flower:2", "_entity_type": "flower", "actio; target_id="entity:7b2aaddeaa:flower:2"; visual=unclear; refs: 9b02e02ee9f2432ab5af326016d77c94
- **45.00s | G2** Lifecycle success; obs=gga-1:blarglike:900; state="success"; refs: 9256a6a7a90a4c11aef42aeaa2642d6f
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:900; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 45.2s; refs: cf2aab5143994c69a6267ae8bab42f4f, 4cf0e082e7174f9b8601ee0d3ac83035
- **45.00s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:900; refs: 3832d4be242b433d84b4bed84c8c2f07
- **45.00s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:900; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 3bfe13f5dce949ad94cb2d2b33d1bcc2
- **45.20s | G4** Physical input dispatched: ArrowRight; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:7b2aaddeaa:flower:2", "_entity_type": "flower", "actio; refs: d573d6283fbc4cdd9201ad640c499870
- **45.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:904; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:7b2aaddeaa:flower:2", "_entity_type": "flower", "actio; target_id="entity:7b2aaddeaa:flower:3"; visual=unclear; refs: 85b3849f94cb4a0eb627050ae147b0f7
- **45.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:904; state="uncertain"; refs: 24420c8bf0754087aebe1d06290d6f0a
- **45.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:904; refs: 521c53f8da594147a5b3a3c45090dcb1
- **45.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:908; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 7827aa051cac4d63bdba7ff9a4e27c07
- **45.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:908; expected_effect="reduce distance to the tracked target"; refs: de2d79e1b5ff422d9dcf2735fec230d9
- **45.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:908; state="uncertain"; repeated 4 times through 46.0s; refs: 64446ee26b0c4f51b45ecce7d65b5d9d, b52ea1cfd5f742b9b216ca396ea56fcb, a2de7dc9e25c4ca9badef532149c015b, +1 trace refs
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:908; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 46.4s; refs: 220915326ec34bd1ac9237d42214f3c6, b3d0dfe589eb4d7b972793cf01c73752, 64db5490b4584b659e43678e8b5d113a, +3 trace refs
- **45.40s | G3** G3 inference context validated at 15% utilization; obs=gga-1:blarglike:908; refs: af2f068831494eaea74f3b2f33bf8a0a
- **45.40s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:908; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 7dfb9babb60847c896a65078f50d5bb9
- **45.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d79b5824f96742409a8a92f9becc701e
- **45.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:912; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 7966c583ae7c47cb880d18911f8bfa0e
- **45.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:912; refs: 870e46f07ee74141b32413f4ba7f5439
- **45.60s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:912; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 7c85ad6751af42ad944d3274e277968e
- **45.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:916; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 46.4s; refs: 149a113739fb451fba1a832f1d0e251e, 9d123e9278db4c7ea54a2b88590124a6, 5676e02b49b54372bd5c68db98700f42, +1 trace refs
- **45.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:916; expected_effect="produce the documented effect of ArrowLeft"; repeated 3 times through 46.6s; refs: ba7ec3ac640f4dc38bbd3a610701a9ad, f9257122ee4c455a8725341e106bf1d3, e977785df5b24485bb71a0814a65b034
- **45.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:916; refs: f2b85078fdd145b68fcde38c126382cd
- **46.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:920; refs: c501a2ac7c3c415dbfcf7d34787d96e7
- **46.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:924; state="success"; refs: 04444f117fc441c8beb010130f6823ab
- **46.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:924; refs: 29f5344e939a42a787f3760dd64b0c02
- **46.40s | G2** Lifecycle success; obs=gga-1:blarglike:928; state="success"; refs: f99c59ec23b541d6a13558f621ad6c6e
- **46.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:928; refs: 99e6bb96f642403798ed125ecaf98a78
- **46.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:932; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:7b2aaddeaa:flower:1", "_entity_type": "flower", "actio; target_id="entity:7b2aaddeaa:flower:1"; visual=unclear; refs: 9504cfa04bdb466d942fbb49f2fb7e81
- **46.60s | G2** Lifecycle success; obs=gga-1:blarglike:932; state="success"; refs: 5c22bfa67ede455b9feed467d39efb0d
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:932; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 47.0s; refs: d8a89d7c9fe2424ba119327827987a61, cbf21144415e4306ad402f4053b875c0, 3a5122e3d02048e38f33bdd9b16383cb
- **46.60s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:932; refs: 5c0f32a1be0c453fa0d4e392970ecb7d
- **46.60s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:932; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: bcfa5ee143e94404a265dd8c0db31000
- **46.80s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:7b2aaddeaa:flower:1", "_entity_type": "flower", "actio; refs: 1388b1ee1d904fbfaf8195387d115fe4
- **46.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:936; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:7b2aaddeaa:flower:1", "_entity_type": "flower", "actio; target_id="entity:7b2aaddeaa:flower:2"; visual=unclear; refs: 4d9573d51fa64316b990db9c124006ae
- **46.80s | G2** Lifecycle success; obs=gga-1:blarglike:936; state="success"; refs: 29c72201218745d98a046457497132b6
- **46.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:936; refs: a16633c661d7445c89d8dbb579f6db8a
- **47.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:940; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: d498d9d088f24aa5bb781d58c392d638
- **47.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:940; expected_effect="reduce distance to the tracked target"; refs: 0b7b8a71b8944c6aa1211e26cfef69fc
- **47.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:940; state="uncertain"; refs: 15cf812bc4cc4519b592d172f6e55803
- **47.00s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:940; refs: 2e6db480acf042b7b47c2e13e753efe9
- **47.00s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:940; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: c19c702bdb634ed2995fab376cd11093
- **47.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:944; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 47.4s; refs: db4d7f9f6ac74bd2a00733312547ce35, 35849616890549d38c050d78c52bfada
- **47.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:944; expected_effect="produce the documented effect of ArrowUp"; refs: 8fcdbbfcbd324deea09d8c91a44a95bf
- **47.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:944; state="uncertain"; repeated 3 times through 47.6s; refs: 12ad7c1aa3d743cb98221d857721dc83, 64ac1574587e4ad79c530f6f7b223bd3, 2eb7e97021224b58ab7256194aba27da
- **47.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:944; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 64 times through 59.8s; refs: 419a600fd47b41c5ae093324c7ae13cb, 9ef82d4834aa46e1aa923e002458465d, a3dc63b3720d4b1da96108cfa70fd368, +61 trace refs
- **47.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:944; refs: c12831d6dd37468ba5f42aeb6b806929
- **47.20s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:944; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: f6e86a0ecafd46d0932c76c36473a0e5
- **47.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 3162a290fdc347cf860f59cefabb04d7
- **47.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:948; refs: 8a7c424d1e384ffdacb951213aec53cf
- **47.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:952; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 48.2s; refs: baa33db847e24598b787e810aa5b46b3, 9ff8a0b843264d49b0b65ae223454f0c, 154b132100354d57b1a59975dad03906, +1 trace refs
- **47.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:952; expected_effect="produce the documented effect of ArrowDown"; repeated 31 times through 59.6s; refs: c34ec97620ea469a9cbeb0a0e5705f94, 51bc30f5f5fe4c2f9036ba5ef198fef7, 111366d225c34cf59a46fa9baf2f4def, +28 trace refs
- **47.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:952; refs: c736d97bf9204a238f33d52301d775dd
- **47.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:956; state="success"; refs: a0ce501a157745a2b8ec7738d8e435f9
- **47.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:956; refs: f67b8a49fca846ebb002d6e778ddd292
- **48.00s | G2** Lifecycle success; obs=gga-1:blarglike:960; state="success"; refs: 688f71ea1a8248a893375697296b5521
- **48.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:960; refs: b50cff685da645b1a81cfdddf4836b66
- **48.20s | G2** Lifecycle success; obs=gga-1:blarglike:964; state="success"; refs: 9a987a9f31d04dfc9c0e8c4f69ca375d
- **48.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:964; refs: 89252353792149c682c06d765df5907f
- **48.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:968; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 2624f2824b014cf2b4dd1775d9f964a1
- **48.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:968; state="uncertain"; refs: 6f5163709cf04de4bf62cb68044a6e26
- **48.40s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:968; refs: 42b6f216dac6450c9c31314f0a482382
- **48.40s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:968; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 23af80039f6042599bba2e72eb34a9af
- **48.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:972; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 2f9d80596648479a9faedad4adf65d62
- **48.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:972; state="uncertain"; repeated 4 times through 49.2s; refs: 3f3f8c21cf174a8bbd1467bc591937c4, 22344067e15b43068825fc586cdf0739, cfcefb64908343c89efb1692eecbcc18, +1 trace refs
- **48.60s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:972; refs: 8904a3c09037437db8a5b8cd92e3dfe7
- **48.60s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:972; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 297e4e00ab0e43e984767344913b3405
- **48.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:976; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 6 times through 49.8s; refs: 61da1fb1bc2e4818be6415125251600e, ae7a7c124f104d49842b052f6f5d770c, 975c9fd0691f48c0afa35973d37eba45, +3 trace refs
- **48.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:976; refs: b2f67dbc9d0d4059bc3d2fc741fd92e6
- **49.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:980; refs: 38a6823bba9c41b889c978e3f80b2c73
- **49.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:984; refs: 6f9aa04cf2054e5fab1e9ca887fe8a34
- **49.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:988; state="success"; refs: 1563b71b32394fb8ab3363cebd11d8a7
- **49.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:988; refs: 8c2d23d1823e40a2b13bcb2134239958
- **49.60s | G2** Lifecycle success; obs=gga-1:blarglike:992; state="success"; refs: 02982304499f4923b4d1c73131404564
- **49.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:992; refs: eef193dcdee64b69a6d0bf4bf94e016a
- **49.80s | G2** Lifecycle success; obs=gga-1:blarglike:996; state="success"; refs: 52f57246ea73400887a72c5ec79ad39f
- **49.80s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:996; refs: f34d51b344444418be463a3d2b01fb4f
- **49.80s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:996; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: dc1fd2a3547d40e7ac38d8752a2ad4b7
- **50.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1000; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: ac2b8e5dfed542f587dda0fe76049ee4
- **50.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1000; state="uncertain"; refs: dd46773b689c49229ae40361f4d1da5b
- **50.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:1000; refs: 5a87677578b44eca8b4b61df9c51f8c7
- **50.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1004; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 13f86ddfd73a456bb6848fed18cb02b3
- **50.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1004; state="uncertain"; repeated 4 times through 50.8s; refs: 4a3697b9b2334815bd76977a7be2777a, 8f65ac30cf4c4a3fbfe5d5868a187085, a3c3bde7149a4b8ba10df2d4d1600031, +1 trace refs
- **50.20s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:1004; refs: 09312a436cb04bf5849782b9ff4f1917
- **50.20s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1004; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 389339d9a7444aacaf4c27bb0ce8f533
- **50.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1008; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 6 times through 51.4s; refs: 0d09e685cfde46569d0651a3bbb462cc, 7d3c0da1aa7941dfaa7c18bd57737407, d1a4a9d572c24b39a3b2212df4b70470, +3 trace refs
- **50.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1008; refs: ab2e56aca85649d5a58c040f329374cf
- **50.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1012; refs: e6500d7733d2497ea1824d8b51dcb113
- **50.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1016; refs: 55109f6ba7f24080951e6baa0da5031f
- **51.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1020; state="success"; refs: e8b860667f56480b9ae1ac1be5ce379e
- **51.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1020; refs: 70ec20f250624f28a0eed6c8f83aa685
- **51.20s | G2** Lifecycle success; obs=gga-1:blarglike:1024; state="success"; refs: 8f0506b38fd74f3da0322283b5a4ea25
- **51.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1024; refs: cab17a9df4e2457c960a14f17b09c315
- **51.40s | G2** Lifecycle success; obs=gga-1:blarglike:1028; state="success"; refs: cf9c068ac9a44087aa70c7a6ab9a5fdd
- **51.40s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:1028; refs: 622a961e837d43fe828a52b16c4ec00a
- **51.40s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1028; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 05a8cdd617784b9d91fe982927a5d2fc
- **51.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1032; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 771e4ea6ebcc4a02921d8877013c04c5
- **51.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1032; state="uncertain"; refs: fe7b245c91c84690a95e7a6d3c5fbc97
- **51.60s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1032; refs: 1168ecf0403f4cbca3a1a275af00066e
- **51.60s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1032; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 5925a69bb0db4ec1bfe0d19beb390fa6
- **51.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1036; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: c2989aff89134825a0c259c05839ff9f
- **51.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1036; state="uncertain"; repeated 4 times through 52.4s; refs: 896ceab7592c4a2481b0af2e429d0e53, d0ed89d997a9434b8c3f4f52e1d0277b, a876ae58942f49f2bdd71133d7caaec5, +1 trace refs
- **51.80s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:1036; refs: 3f536c4272954584b24486432c76960b
- **51.80s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1036; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 03c1045545a0477a83b7e4fdb24be8cf
- **52.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1040; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 6 times through 53.0s; refs: a2077910133248a68267b0b290ac6701, f0cf9194f00040508350c58d4a371abb, dd98fa7521a8455593252bbd8b3cf994, +3 trace refs
- **52.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1040; refs: e5e9d9b9dc6b4083b5c0c3bc7120f7a5
- **52.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1044; refs: ee7ed8b277da40979e223a925cc3376a
- **52.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1048; refs: 424530c18686476f87c4b107add7b9f9
- **52.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1052; state="success"; refs: 48effe909c18424dbf4d16f9a695e21c
- **52.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1052; refs: 4d49c5c6c82d4c77ab4b4fd22aa798ef
- **52.80s | G2** Lifecycle success; obs=gga-1:blarglike:1056; state="success"; refs: 3e9d5e96097b4c31914729a53feb1a43
- **52.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1056; refs: fe1229f8e01344a7973e51ed3cbddc2a
- **53.00s | G2** Lifecycle success; obs=gga-1:blarglike:1060; state="success"; refs: bfb69452e0264dfb852271b3d759be85
- **53.00s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:1060; refs: efa0c5d86a4b41768d1c2c7d0ee265be
- **53.00s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1060; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: f3f93f5c2e934635af3a8d8f634dde34
- **53.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1064; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 5b456d17a19b420a916d74c89902d9d4
- **53.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1064; state="uncertain"; refs: cea0989cefdc4c1cac7ab072a3760ac5
- **53.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:1064; refs: 1ed4679a3f41484a8948c5c5350dabbc
- **53.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1068; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 726f98d324bb4dd88ce7a7ff9cc5256a
- **53.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1068; state="uncertain"; repeated 4 times through 54.0s; refs: 6a240a309ec74f5799cbf98c778aacbe, ff0022a3ef3c4d759bd063e043d7cd5b, fcf5d90dcc9b4e1a8808a9f8e42980f1, +1 trace refs
- **53.40s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:1068; refs: 12f7b2c1b6ed4fe98aef67afbd418a29
- **53.40s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1068; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 77dcc31413934d83a70dd7aef7bd7502
- **53.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1072; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 6 times through 54.6s; refs: 3ff0715364444f428a79453eb3212cf6, bb363358dc1a4093a2ec4be4d71e8720, a9713b6700014231afeeaa805c4cdf51, +3 trace refs
- **53.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1072; refs: 011ba920ff694d1ea80e08cd2c642b22
- **53.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1076; refs: 051d88e963914c96a22068d772761b4d
- **54.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1080; refs: a61bcdb6ebf34ce2ac9a41bebc5c53fd
- **54.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1084; state="success"; refs: 12de6c0c922f4f629debf945c7fa3020
- **54.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1084; refs: a2785b4106d84a9e9b5966619408d486
- **54.40s | G2** Lifecycle success; obs=gga-1:blarglike:1088; state="success"; refs: 77454fccc131465287b53539ecc3eceb
- **54.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1088; refs: b067c0f7add44432b7500499306bec49
- **54.60s | G2** Lifecycle success; obs=gga-1:blarglike:1092; state="success"; refs: 107777c310f443adb392ea4b198178b8
- **54.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1092; refs: d4e5652a8eb6438c8a2d5a03725cb827
- **54.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1096; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: e4174c524e1e4734a3ee6fcec04c825d
- **54.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1096; state="uncertain"; refs: 8fb7c6ae2638414c832651fac0c5f858
- **54.80s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:1096; refs: 65cd210059cb4d99afceb6dcb0ad3071
- **54.80s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1096; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 0489cbd2de174a1faafd397b42e94262
- **55.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1100; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: f21b79c0b2824389be3d2df8bbfb7058
- **55.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1100; state="uncertain"; repeated 4 times through 55.6s; refs: 519693bf2e0242c5809367be7d07ecd1, 27578a9d57c3487190e01d44614d8f5e, 2f436caeeefe4cd69c22dc22d4507434, +1 trace refs
- **55.00s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:1100; refs: f50f5cd7c2d14d64bde8dc9be6e5b1ad
- **55.00s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1100; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 233dbee706374515b4d038178fcca7bd
- **55.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1104; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 6 times through 56.2s; refs: 9fc6d09e0a71478c83084fab2840f75f, 3230afbb876d4fe5930d8779698f47eb, e4bfab2fd0864950a7a4dd26906ad127, +3 trace refs
- **55.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1104; refs: 0ac1aae3edb946eb9fb5d2fa344db00d
- **55.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1108; refs: 093015f074204bebb45fee57cd1fb12c
- **55.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1112; refs: 952e5bb922bb43138c6870d92df47e66
- **55.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1116; state="success"; refs: 9ae9cb6fa1d04638831f8934f073cb12
- **55.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1116; refs: c3d457c4cef8410b941d859f65e00023
- **56.00s | G2** Lifecycle success; obs=gga-1:blarglike:1120; state="success"; refs: b31d8c3ee3ff4d769f82055ba7e89293
- **56.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1120; refs: d9ca561c14ca4afaa7be55dd9ddb1fa0
- **56.20s | G2** Lifecycle success; obs=gga-1:blarglike:1124; state="success"; refs: f66907de9a56463daef8622790eabbd0
- **56.20s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:1124; refs: 602822f203bb4e878918abecb9b7b6b3
- **56.20s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1124; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 7b6c0a671c6746fc9d65ba4ea2c27c17
- **56.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1128; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: b60b4e04376840e0a35f345fdbd4ec07
- **56.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1128; state="uncertain"; refs: 45a81c4b6cf4454b9319898833d9ff6a
- **56.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:1128; refs: 7d19449d5d8849ba8795000a828fe2c6
- **56.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1132; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 893f97c2f043473e8c73e63f491f3d40
- **56.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1132; state="uncertain"; repeated 4 times through 57.2s; refs: 54890e2c3a4a42308799f6a21d751b43, d1809135dce34401ae4fa19a723e7824, 01ca2178a00248daa5fab696234669fe, +1 trace refs
- **56.60s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:1132; refs: 00ac79c99ab049ed9619167e7f9d3fa6
- **56.60s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1132; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 2b1ee5df5c234a68a504be379202ea3a
- **56.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1136; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 6 times through 57.8s; refs: 9cb5d8482a11457da4752156806c8a6c, 87b989b6ae1c4a4d9b792f63fa8df115, 59baccb81e734732850f258f2a9702b2, +3 trace refs
- **56.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1136; refs: 16dba38be2cd402eac004d9af76c1758
- **57.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1140; refs: 6ef8c58a777447fe8994f19e9047aec4
- **57.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1144; refs: f1f58f00d19c4742aea98688b227acba
- **57.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1148; state="success"; refs: 99097584368d47128ef6e9db26958b5d
- **57.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1148; refs: c0b4ec1d93e04101ad65553438f8d54b
- **57.60s | G2** Lifecycle success; obs=gga-1:blarglike:1152; state="success"; refs: e7a333a4f5ad4464a4e60dd57d7c7830
- **57.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1152; refs: c98b5ad8bb0348aea40e4c956aebb8a5
- **57.80s | G2** Lifecycle success; obs=gga-1:blarglike:1156; state="success"; refs: e1c85d2b918943668dd99db2613a5133
- **57.80s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:1156; refs: fe3f83634d114e1393ea7ebbec97a563
- **57.80s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1156; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 9c05211dca8645b8b32dc8f6482d7ede
- **58.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 7815d421dd2248e685fc18a515fd74a2
- **58.00s | G2** Lifecycle success; obs=gga-1:blarglike:1160; state="success"; refs: b846a7ca29c1412c81ecc0006baa1e44
- **58.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:1160; refs: 791535d050d04b0e86addbe03bf234e1
- **58.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1164; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: ed242bea42de48ccb8c8ae96524f06dd
- **58.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1164; state="uncertain"; refs: 0c71cc4cf0c045be93f73e9ad9f86e34
- **58.20s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:1164; refs: ad5cc440d6c448fe880b68c8357c737c
- **58.20s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1164; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: afeb464faa4c4d2e82e380806f65c7fa
- **58.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 6 times through 59.4s; refs: 365ab35757194feb8c6576af1aaf62c2, 89251b8c6aca4abbae971a7c1d41169a, 3647c637b09a4f49825bb4e1c7b05bfd, +3 trace refs
- **58.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1168; state="uncertain"; repeated 3 times through 58.8s; refs: 7c158c8683f24f95a56d1f424c36fb49, 41f54dace5e1424eb3971a9f1834b2b9, e98b8117b9d9414081f792c8219a9880
- **58.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1168; refs: 9b0ac5896bfa477aa51b9bf77dcafd73
- **58.40s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1168; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: 5eea95db0d664102a65f61f8e6b56a04
- **58.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1172; refs: 2a505e2e2e0d4e288570e479c012dd41
- **58.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1176; refs: 9d153cd17083453bbe936be3dc2779bf
- **59.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1180; state="success"; refs: 36fc0a5526594128acd1616c1fdaa23e
- **59.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1180; refs: 6ab30f7a6b0c427d81f55f8a3734ba86
- **59.20s | G2** Lifecycle success; obs=gga-1:blarglike:1184; state="success"; refs: 4c582848c5d040409ef89ee10390b87e
- **59.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1184; refs: 78bf3362ee5f4e399c213dd4ca65542e
- **59.40s | G2** Lifecycle success; obs=gga-1:blarglike:1188; state="success"; refs: e0f88579c0cc42d49ab6ddd069a6489d
- **59.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1188; refs: e52532547e1c4ea7ac4c07854e7e7b45
- **59.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1192; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: aa03bda521a048fc963833ec4d1d8b4f
- **59.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1192; state="uncertain"; refs: b44479c493d34da5a39adc66fab73678
- **59.60s | G3** G3 inference context validated at 15% utilization; obs=gga-1:blarglike:1192; refs: e5eac0b4bb714527a8d1a1910fe12086
- **59.60s | G2** Spatial snapshot changed: player=entity:ee8a801110:player_sprite:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1192; player_track_id="entity:ee8a801110:player_sprite:1"; player_identity_confidence=0.96; entities=[]; refs: ffe7f7bd6d3e4827b401ef45380a1dad
- **59.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1196; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: d02bda37ee2b4433b20d6f33fd493899
- **59.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1196; state="uncertain"; refs: a6d24dbac72a4e88977a557108a18e0d
- **59.80s | G3** G3 inference context validated at 15% utilization; obs=gga-1:blarglike:1196; refs: df5152f38727414ca968b1bb7ae6f345
- **81.54s | G4** Inputs released during interruption; refs: c3d3c4149e59409ca6f5b5ad22466849

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 3 | 1 | 2 | 0 | 0 |
| blarglike | tactical_llm | 2 | 0 | 0 | 0 | 2 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | effective | 0.72 | associated | `e741b75adc154e269fc932e8b07c2a28` / `gga-1:blarglike:76` | Pre/post frames show the player moving downward toward a visible flower while battery decreases; no score or nutrient increase is visible. | ac4fc7d2fbbb4237bb42fdd4234708a4, 69e9db15c74c4a68979f509c9f985913, e741b75adc154e269fc932e8b07c2a28, data/experiments/V10.2.25/20261208_1601/episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000076.jpg, data/experiments/V10.2.25/20261208_1601/episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000080.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.94 | unresolved | `4b48ea41f3b14be398b0279b1f194653` / `gga-1:blarglike:648` | Both frames show the mission-success overlay, with no visible change from the ArrowUp input. | 13ab9b85fcd44aa98bcc48d19fb3b742, 4303d09583c940979a30f6ae5ffec93c, aac69634a35547ffb52f75d4aa965c70, 4b48ea41f3b14be398b0279b1f194653, data/experiments/V10.2.25/20261208_1601/episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000648.jpg, data/experiments/V10.2.25/20261208_1601/episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000652.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.94 | unresolved | `0b7b8a71b8944c6aa1211e26cfef69fc` / `gga-1:blarglike:940` | Both frames display MISSION SUCCESS; the targeted resource is not visually established as actionable and the HUD does not change. | e2fa790d7e49496c83548e3575b74f19, 126b9151002348c6aa1211e26cfef69fc, 0b7b8a71b8944c6aa1211e26cfef69fc, data/experiments/V10.2.25/20261208_1601/episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000940.jpg, data/experiments/V10.2.25/20261208_1601/episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000944.jpg |
| blarglike | tactical_llm | unclear | inconclusive | 0.98 | unresolved | `4b48ea41f3b14be398b0279b1f194653` / `gga-1:blarglike:648` | Images are retained, but the evidence does not link their visible state to an executed tactical action; the tactical recommendation was rejected without an outcome. | 13ab9b85fcd44aa98bcc48d19fb3b742, 4303d09583c940979a30f6ae5ffec93c, 4b48ea41f3b14be398b0279b1f194653, data/experiments/V10.2.25/20261208_1601/episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000648.jpg, data/experiments/V10.2.25/20261208_1601/episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000652.jpg, episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000648.jpg, episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000652.jpg |
| blarglike | tactical_llm | unclear | inconclusive | 0.98 | unresolved | `0b7b8a71b8944c6aa1211e26cfef69fc` / `gga-1:blarglike:940` | Images are retained, but the evidence does not link their visible state to an executed tactical action; the tactical recommendation was rejected without an outcome. | e2fa790d7e49496c83548e3575b74f19, 126b9151002348c6aa1211e26cfef69fc, 0b7b8a71b8944c6aa1211e26cfef69fc, data/experiments/V10.2.25/20261208_1601/episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000940.jpg, data/experiments/V10.2.25/20261208_1601/episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000944.jpg, episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000940.jpg, episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000944.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 2, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `106.376s`; investigation duration this resume: `314.856s`; cumulative investigation duration: `314.856s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1294.851s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V883-01 | complete | complete | 90.926 | 200.0 |  |
| V887-04 | incomplete | incomplete | 60.14 | 200.0 |  |
| V886-03 | incomplete | incomplete | 97.949 | 200.0 |  |
| V887-03 | complete | complete | 65.841 | 200.0 |  |
| V889-02 | deferred | None | N/A | N/A |  |
| V889-05 | deferred | None | N/A | N/A |  |

Codex reported 6 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


