# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.16", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 23.256847984157503, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `57a6cdc7eb7d44f99cc2ceda1b0760d7` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7c83a595e68441d98c39d6274861490a` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `001118bf6b694dc4abdf88a73cedabca` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c9516884c23342fc9d8d21a373c1504c` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `257beaed13974a18b05251d175377660` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `de53b45cfa694e3f92c4958a109ce264` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `071688e1b75f47f49793834c20e0c55c` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d5d955fba15c4174b809a97c14e14875` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f3db1bc4dc2b48d6ae0d48c28ce22e76` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b5d20932ebbc49dc9c85b58a62eff570` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `028abc600dc446f3a7955ae9318f234f` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e6d22cf891074663b274343b318601d2` at `2.6s`.

### S-02 — Input-grounded player identity evidence: WARNING
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 0, "physical_input_events": 272, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `32619b14168149c5a2e12a453b214431` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5be90b315d094b8d94d1d3d55451c17c` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b25a025522f5482088223960c64092ed` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0771862c63fd494ab8d0422893412bbf` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8e9301a454a7412da42365224114e2d3` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c1cc472c1d5a47d19cb858a2a1b64daf` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8e8700cf873d4c7c9e92e4715d587a90` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d571f8fa990f451aa33033fdf4ad2711` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `127e4c214df446a8ab50bc6bb51ba020` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `59de044954904f00b7df1f152c68cc57` at `3.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `861ab47a414c40e59f17f110780afadd` at `3.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `35913e4c9eef4b09a2727780a5377df6` at `3.8s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "blarg_v10216_physical_dispatch_trace_60s_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: INSUFFICIENT_EVIDENCE
Expected: Comparisons identify protocol-compatible references.
Observed: No historical reference was selected.
Value: `{"count": 0, "samples": []}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6604, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [6.313579000066966, 25.06130390393082, 14.209803469944745, 5.4312067709397525]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 5, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1, "response_parse_error:invalid situation": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2174, "prompt_tokens": 86848, "total_tokens": 89022}}, "bytes_written": 19394333, "dropped": 0, "dropped_essential": 0, "events": 6542, "finalized": true, "flush_complete": true, "flush_duration_s": 3.801204729825258e-05, "instrumentation_overhead_s": 0.8441129389684647, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 17, "saturation": 0, "serialization_s": 0.1872359790140763, "total_instrumentation_overhead_s": 0.8441129389684647, "trace_bytes": 19394333, "trace_writer": {"bytes_written": 19394333, "dropped": 0, "dropped_essential": 0, "events": 6542, "flush_complete": true, "flush_duration_s": 3.801204729825258e-05, "instrumentation_overhead_s": 0.8441129389684647, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 17, "saturation": 0, "serialization_s": 0.1872359790140763, "total_instrumentation_overhead_s": 0.8441129389684647, "trace_bytes": 19394333, "write_errors": 0, "writer_busy_s": 0.6298743636580184, "writer_terminated": true, "written": 6542}, "write_errors": 0, "writer_busy_s": 0.6298743636580184, "writer_terminated": true, "written": 6542}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.076435, "p95_s": 0.0878, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.01402760128531255, "p95_s": 0.018270609085448086, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.111269, "p95_s": 0.1273, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8ed48a6f813d420e89822260a40675b4` at `80.54827066301368s`.

### T-04 — Tactical recommendation age and processing stages: WARNING
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.8872034690575674 s; successful requests 174/175; stage samples 694.
Value: `{"recommendation_age_s": {"count": 170, "mean": 0.7469132211107268, "p95": 0.8872034690575674}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 170, "mean": 0.7469132211107268, "p95": 0.8872034690575674}, "inference_s": {"count": 174, "mean": 0.4407171452432689, "p95": 0.5355513240210712}, "preprocessing_s": {"count": 175, "mean": 0.015282984649363373, "p95": 0.027795681031420827}, "queue_s": {"count": 175, "mean": 0.15133983317563043, "p95": 0.27117781701963395}}, "submitted": 175, "successful": 174}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 5, "cpu_agreement": 0, "dispatched": 167, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 170, "selected": 132, "visual_view_counts": {}}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 272, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 298, "cpu_suppressed_by_lifecycle": 30, "dispatched_actions": 272, "effective_actions": 273, "physical_inputs": 272, "selected_action_decisions": 273, "selected_decisions": 298}}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 10.261691, "p95_s": 25.061304}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 35.68166530597955}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.21212121212121213, "lifecycle_s": 59.39999999999999, "observed_s": 12.599999999999998}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.39999999999999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 2, "cues": 17, "unattributed": 2, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 35.68166530597955}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"blarg_v10216_physical_dispatch_trace_60s_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 35.42085887002759, "first_observation_id": "gga-1:blarglike:8", "objective_request_delay_s": 10.183974690036848, "provisional_before_first_decision": true, "validated_objective_delay_s": 35.41910913598258}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/blarg_v10216_physical_dispatch_trace_60s_r01_01_blarglike_blarglike/trace.jsonl` event `c43e9c8d9a7247fa91ffdc7738d15e97` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 19, "association_rate": 0.0, "associations": {"count": 19, "samples": [{"episode_id": "blarg_v10216_physical_dispatch_trace_60s_r01_01_blarglike_blarglike", "guidance_event_id": "7aad4d0087dc482a8724b50b8accb1c7", "guidance_request_id": "7240ac2ec41948d6bb39c9e739e95bea", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "blarg_v10216_physical_dispatch_trace_60s_r01_01_blarglike_blarglike", "guidance_event_id": "c34ac6daf0c4438580e1ea9c6ad0bf66", "guidance_request_id": "7240ac2ec41948d6bb39c9e739e95bea", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "blarg_v10216_physical_dispatch_trace_60s_r01_01_blarglike_blarglike", "guidance_event_id": "3e54ec6792f746ed990a07dd23c71f5c", "guidance_request_id": "7240ac2ec41948d6bb39c9e739e95bea", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "blarg_v10216_physical_dispatch_trace_60s_r01_01_blarglike_blarglike", "guidance_event_id": "544432eb785b4bd9b58793d5ff8eb4dd", "guidance_request_id": "7240ac2ec41948d6bb39c9e739e95bea", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "blarg_v10216_physical_dispatch_trace_60s_r01_01_blarglike_blarglike", "guidance_event_id": "9bf14d1bb6cb4be2a7fa2a3c91ac8438", "guidance_request_id": "7240ac2ec41948d6bb39c9e739e95bea", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7aad4d0087dc482a8724b50b8accb1c7` at `27.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c34ac6daf0c4438580e1ea9c6ad0bf66` at `27.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3e54ec6792f746ed990a07dd23c71f5c` at `27.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `544432eb785b4bd9b58793d5ff8eb4dd` at `27.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9bf14d1bb6cb4be2a7fa2a3c91ac8438` at `27.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `debad3fab7004772b7da240c978d6993` at `28.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `45fb7099e75e46929d51d5cb856966ce` at `28.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `28c3a9ebb38b4d77b5a2716ae04b7166` at `28.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cfa7f542c5af4eab8f720d25bbb18f65` at `28.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dcd46db70917413ea84f8faefd442238` at `28.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3ab11654264f4e37ba393ec318cc50fc` at `29.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6aaf5fe7848b4a2aad187203f9bed7fe` at `29.2s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 328}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 328}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 328, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 657}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 328, "pairs": 0, "reward_events": 0, "score_samples": 61, "uncertain_measurements": 328}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 329, "malformed": 0, "scene_transitions": 0, "trial_events": 329}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 221.978 | 0.008942094031446333 / 0.01204578299075365 | 298 / 0 | 268 / 30 | 0 | 0 | 268 / 0 | 272 | 0.23584868226616357 / 0.2638542610220611 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 175 | 130.356 | 0.45826683439114796 / 0.5596599759301171 | 174 / 1 | 132 / 38 | 38 | 0 | 5 / 5 | 167 | 0.23655282085814408 / 0.26332889101468027 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 170 (100.0%) |
| Strategic LLM | 5 | 3.724 | 12.75397325 / 25.061304 | 3 / 1 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 1 (20.0%) / 4 (80.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 272}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.008942094031446333 / 0.01204578299075365 | 298 / 0 | 268 / 30 | 268 / 0 | 272 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 175 | 0.45826683439114796 / 0.5596599759301171 | 174 / 1 | 132 / 38 | 5 / 5 | 167 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 170 (100.0%) |
| Strategic LLM | 5 | 12.75397325 / 25.061304 | 3 / 1 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (20.0%) | 4 (80.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/170 | 0.0% | no attributable action-effect or objective-progress evidence (132); recommendation rejected without an execution outcome (38) |
| Strategic LLM | 1/5 | 20.0% | no accepted, applicable guidance influence record (4) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 93 / 1 | 133 | 133 | 0.0 | 0 |
| 30.0–60.0 | 150 | 82 / 3 | 139 | 139 | 1.0 | 0 |
| 60.0–80.5486523390282 | 0 | 0 / 0 | 0 | 0 | 1.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `4d078db21c674ee59234df46ab49ec5b` |
| 1.2 | 0 | 0 | 0.0 | 0 | `9e6732025d594a45aca8f87073fd539c` |
| 2.2 | 1 | 1 | 0.0 | 1 | `72314843fb6b4e569e9ce02fb405ff92` |
| 3.2 | 1 | 1 | 0.0 | 0 | `5b5c0fe93afb41c7adb9137725feff4a` |
| 4.2 | 1 | 1 | 0.0 | 0 | `540abbe80c5843cfbd2315e38164e52c` |
| 5.2 | 1 | 1 | 0.0 | 0 | `4d0fb8db5b6e43e098c945d5d9f26f63` |
| 6.2 | 1 | 1 | 0.0 | 0 | `2b0bd97ea1f74a9daed00f3ebd38dbc4` |
| 7.2 | 1 | 1 | 0.0 | 0 | `89014024ee9c4b7b974c07b6755a0276` |
| 8.2 | 1 | 1 | 0.0 | 0 | `9f13869cc00345abb3e711bb43e137c6` |
| 9.2 | 1 | 1 | 0.0 | 0 | `7040965bb4944927926b480db9f6fefb` |
| 10.2 | 1 | 1 | 0.0 | 0 | `c446d96abf684dfda7bf8ceeebade8ec` |
| 11.2 | 1 | 1 | 0.0 | 0 | `b74c71c238b74c4e8b3e3c93c4d5ee11` |
| 12.2 | 1 | 1 | 0.0 | 0 | `7cd3c3ca3dc843ceb886e26cdf5781c1` |
| 13.2 | 1 | 1 | 0.0 | 0 | `e9532f14a12145d1b47ff1e8ff120421` |
| 14.2 | 1 | 1 | 0.0 | 0 | `fc120c0ef9014c299dd149ef144ebbe0` |
| 15.2 | 0 | 1 | 0.0 | -1 | `f6ad6b8ea10b4f88a833aba75d786b65` |
| 16.2 | 1 | 1 | 0.0 | 1 | `c6603cd071cf4ee7b81cbf942f2be09b` |
| 17.2 | 1 | 1 | 0.0 | 0 | `2c4f76a341c24dc2b36514ed03191988` |
| 18.2 | 1 | 1 | 0.0 | 0 | `6668708463cd4cb98cf2f44de0ec286f` |
| 19.2 | 1 | 1 | 0.0 | 0 | `83fd277798f94dd7ab13c527c068df35` |
| 20.2 | 1 | 1 | 0.0 | 0 | `260d66ef69bb4562bfc71eec500ff6ae` |
| 21.2 | 1 | 1 | 0.0 | 0 | `cf32e07f0a1347989207c4518765b6d8` |
| 22.2 | 1 | 1 | 0.0 | 0 | `01304b49bc844eeb83a945e3a33fb947` |
| 23.2 | 1 | 1 | 0.0 | 0 | `97fb5a75746340abab7e478158337f6f` |
| 24.2 | 1 | 1 | 0.0 | 0 | `d37b42cd8ef149268d73c9fbcb13a7d1` |
| 25.2 | 1 | 1 | 0.0 | 0 | `4d39e48a2a4e49af920453137893fb78` |
| 26.2 | 1 | 1 | 0.0 | 0 | `a80971ad418b4790a7bc5c56b68f6aa1` |
| 27.2 | 1 | 1 | 0.0 | 0 | `dc3c926d2d74475fa75297b721b277c6` |
| 28.2 | 1 | 1 | 0.0 | 0 | `fe6a44b05bfb4c51b15b5c4faf644b2c` |
| 29.2 | 0 | 1 | 0.0 | -1 | `98bf3112c0754194ba26497e0820f40d` |
| 30.2 | 0 | 1 | 0.0 | 0 | `ffd35b9d2f444413a7cca318fb97d440` |
| 31.2 | 1 | 1 | 0.0 | 1 | `229336f68d784090ac79a3b35a3d10f2` |
| 32.2 | 1 | 1 | 0.0 | 0 | `c5a0a868b9134dddb290f02e401b616f` |
| 33.2 | 1 | 1 | 0.0 | 0 | `e736cf4e20484524ab023e5be08991b8` |
| 34.2 | 1 | 1 | 0.0 | 0 | `289563af3bb742aeaffe300af3271a7e` |
| 35.2 | 1 | 1 | 0.0 | 0 | `a136754ae8c640e1a1f0a10ac7fdc1a8` |
| 36.2 | 1 | 1 | 0.0 | 0 | `fcf5860705094cf6a166cc2bc770d63a` |
| 37.2 | 1 | 1 | 0.0 | 0 | `bf45ac768f5049ec9d38da1e1ce6f291` |
| 38.2 | 1 | 1 | 0.0 | 0 | `67dd26c7bd38472aaec819a57d38182e` |
| 39.2 | 1 | 1 | 0.0 | 0 | `03f8a1af35ef4bea80023b00baafc914` |
| 40.2 | 1 | 1 | 0.0 | 0 | `ba70ef493a19434cbfa697a6d13df0aa` |
| 41.2 | 1 | 1 | 0.0 | 0 | `28b1b7da3fd747da872fd7cd1dfa37cd` |
| 42.2 | 1 | 1 | 0.0 | 0 | `be750c0c31f140ce89f7f51dfb74fb6a` |
| 43.2 | 1 | 1 | 0.0 | 0 | `a0f4813d1128436984b7657e959d2ccf` |
| 44.2 | 0 | 1 | 0.0 | -1 | `59b2b8d73c304998bea36a2a3859b409` |
| 45.2 | 1 | 1 | 0.0 | 1 | `855db77906554147aa51e1d1017de679` |
| 46.2 | 1 | 1 | 0.0 | 0 | `e2c6788d601947699513f02988596db7` |
| 47.2 | 1 | 1 | 0.0 | 0 | `52bf47a0929b4f788b011f3381099617` |
| 48.2 | 1 | 1 | 0.0 | 0 | `2e0720f14f564d1782a7c82bc41dac0b` |
| 49.2 | 1 | 1 | 0.0 | 0 | `14fe79c620354825b801a857213f2a8e` |
| 50.2 | 1 | 1 | 0.0 | 0 | `b8f23829445b48768e8e4bba799ca92c` |
| 51.2 | 1 | 1 | 0.0 | 0 | `f5d66cb72dd84197b6ca096ff53409f7` |
| 52.2 | 1 | 1 | 0.0 | 0 | `f025f3bfcda541e68359aab4d29537c7` |
| 53.2 | 1 | 1 | 0.0 | 0 | `9fa938e31a4b4998ae716b037778ee60` |
| 54.2 | 1 | 1 | 0.0 | 0 | `49740b636adc4351ad0fcd65ba30945a` |
| 55.2 | 1 | 1 | 0.0 | 0 | `31ec8c9e44fa4e5e8c07213d5d2334f3` |
| 56.2 | 1 | 1 | 0.0 | 0 | `8e02656f47d74927b2da69591d4f6e3d` |
| 57.2 | 1 | 1 | 0.0 | 0 | `1b44a3fa9eff4178a611b0c4d5efed06` |
| 58.2 | 0 | 1 | 0.0 | -1 | `c30ac775618b422abbfc0c964bb83039` |
| 59.2 | 0 | 1 | 0.0 | 0 | `91c945be539348308742ac4994ab90d2` |
| 60.0 | 1 | 1 | 0.0 | 1 | `092a7654e5ec4a7884acfef068c7c910` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | ebe08868997743a4b33b6c77db8b6ad4, fb7718d474b44534b4e54bdeddb29205, 35449a60bd8e4c009ee030a83525779d, a5ad70816b6843d09707f8fc4151bb63 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | d02136d4058b42c59942cef08a42a6f0, a115555deca845d4987d1fccfa549f31, a6726a976ef441f5be5f3bdec1ac17f8, 9f38b0e562d243bda7edafd1b0d68825, 0dc44c6ef8fc44c9917daaf695a5c61c, 14df3c7b41f748428c6287fa00509c20, b6f92209e1c34515a145cd73eda02692, 194de4284acf4dfa807c019beb9f695c, da380994ea3a41aa96a61d7d228fd70a |
| repeated_stagnation | ineffective | 0.9 | 35449a60bd8e4c009ee030a83525779d, a5ad70816b6843d09707f8fc4151bb63, 12191d44658b4f5194728c23fb21a5ce, 208dffffa9024308989bd0cae415904b, be9444ae1d0147cc9f0cf1ff27e2899a / action:2ddac5e22c8f2383, action:88dec47c43791522 | 627622b08fbd45bbafc3c7a95b2cd46b, 14df3c7b41f748428c6287fa00509c20, b6f92209e1c34515a145cd73eda02692, 194de4284acf4dfa807c019beb9f695c, da380994ea3a41aa96a61d7d228fd70a, 993b5e0f4032487c99adede67e505a02, c224f6905602424db6011c95e56ab9c2, ac8e8f53e30f4a7cb38854b015f3f96f, cc28a09dfd714a59b138a96bf94a928f |
| repeated_stagnation | ineffective | 0.9 | 35449a60bd8e4c009ee030a83525779d, a5ad70816b6843d09707f8fc4151bb63, 12191d44658b4f5194728c23fb21a5ce, 208dffffa9024308989bd0cae415904b, be9444ae1d0147cc9f0cf1ff27e2899a / action:2ddac5e22c8f2383, action:88dec47c43791522 | fa9778aa412442e2aca917e6fcdbd896, 14df3c7b41f748428c6287fa00509c20, b6f92209e1c34515a145cd73eda02692, 194de4284acf4dfa807c019beb9f695c, da380994ea3a41aa96a61d7d228fd70a, 993b5e0f4032487c99adede67e505a02, c224f6905602424db6011c95e56ab9c2, ac8e8f53e30f4a7cb38854b015f3f96f, cc28a09dfd714a59b138a96bf94a928f |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `842b3bcda3fa422cad9e58619a7455f1` / `gga-1:blarglike:40` | 9287d50692264802af7ecb5be6ac76e9, 5ad167b9f74947fc959079447baaa700 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `9c1e5fef95f5467eaf1e1c8f0d837932` / `gga-1:blarglike:48` | cd88eac7f73e4a169008bdd445e640e0, 6027fa1164494b0ab587998d368005ad |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5898bad821f1407f9266a43bd1bd9998` / `gga-1:blarglike:52` | ef32132824124b038bb87924c7c1de48, caba86bd0468432684aead9f09aa0e80 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b1d1d3e1baa043fb9a0c479422a80faf` / `gga-1:blarglike:60` | 51305a79c87e425597d10db4f0e4c3f1, 5e49da50f50e488392761c49ec55da77 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `7e672db3b75647149cfdc081899e2984` / `gga-1:blarglike:76` | 2a0df620c8c5412db05ef848dfbdb9be, 3b3e573f419547dd97a803281de6242d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `8804f69f55e94fea87c77d4f17542f18` / `gga-1:blarglike:84` | d5ed9847c87d42bea2e893c5676a7394, b7ad9b00852a4276be3a0fdc93d24339 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `e7d761a164484e1bb9605bc4ef0b4daf` / `gga-1:blarglike:196` | 46eb11fc2c9c4eeba906d79493207e02, c6d3ed94a8b445699ec831dcd6fa447d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `a70024d9f44b4ed6ae237b462174b753` / `gga-1:blarglike:296` | c4ea9a5d2dea4038bb8f3909211fa17a, d02e3241eaa5483c870c107065491c25 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2a30f8d6643f4166af0328065e9da7d8` / `gga-1:blarglike:300` | 2452ea82d7784bdea7a4943fbba64aa3, 56b5c431fa8d4cf6a8ea05972541aedf |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2c356b5f80de44f2a9159b638e3f808a` / `gga-1:blarglike:304` | 65f7db3d676c455fbfdf309e805ca8f6, d17ac283a4fa41239f98444007da2ad6 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `1be63b0cd83748d08e98b7251a4e54f4` / `gga-1:blarglike:312` | 842639b0875449ba9a6d0ead3e8ba8b6, cc53f8cdce4b475ea6a2506ada077bbe |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6cc93c581d10465fa2c5ff0479c905cb` / `gga-1:blarglike:416` | 3ea519d5772d4ebb8bea6753f73f88f3, 8ad6d79db8b44b319ec89924e2a39a7d |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 1 | trace_explicit_signal | 679bae715d60437598aa2f3ebf0de6c5 |
| learning_failures | 328 | trace_explicit_signal | ff06c547e53a4cef8304749b7ae136b3, 3e406c629a6748beba651027e0fcb47c, 7469328ab29f463a98a5e7ffb8cf34c6, 2c9744d4546a4aa0aa1f557ba5f25bb4, 65dd0543ea974c58bedbbe226168ca7a, c73a763754e746a4a6830b064940f5e6, 825713a5c6a24f81b5a8384c41b95f36, 9edc5d0435d045f3b60416424ffcff7d |
| objective_misalignment | 1 | trace_explicit_signal | 679bae715d60437598aa2f3ebf0de6c5 |
| stale_guidance | 1 | trace_explicit_signal | 8ed48a6f813d420e89822260a40675b4 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=170
- **Strategic LLM:** insufficient_outcome_evidence=4, invalid_or_erroneous_recommendation=1

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 0 | 4 | 3 | 3 | objective_model_unavailable=2, another_strategic_request_selected=2 | 0 / 328 | 27 | 0 / 328 | 0 | measurement_applicability_or_extraction | extraction unavailable or outside expected range=328, lifecycle_epoch_or_applicability_changed=18, lifecycle_state_not_applicable:success=63, lifecycle_state_not_applicable:uncertain=111 | f19e0263047f4105afd17cbf2232ca11, 8e1a44ae83b843999f14080ebb2bf382, eb8ae499ea7342bd9ee42c133c4e2748, f7a1ea62ce254ce3824ae0003b0544fb, 68408cc2e6f641beafaa62d874e45e23, 4ff06ad8f82a4d449ab02e2d77265c7f, 358a657c0d424f9584fb0f9f7ba87388, 0ebca21e23564cbaa331700a2d21b334 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 204 | 6 | 64 | available (98) | no_positive_active_gameplay_evidence=94, two_frame_activity_or_title_transition_confirmation_not_reached=94, no_confirmed_post_dispatch_gameplay_input_interval=91, feature_frame_not_fresh_valid_or_same_episode_scene=69, current_terminal_loading_or_overlay_evidence_blocks_active=10 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — blarg_v10216_physical_dispatch_trace_60s_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: b8c7f7f075f1454099a0952410c9b78d
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 8 times through 1.8s; refs: b1a36d20a602438aa38780024024bfe4, f7e3c9017f7c4534afac2840910a82e1
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: ffd5779dff694c59bc28ad1792586832
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 45.4s; refs: f19e0263047f4105afd17cbf2232ca11, e4236a4e57b042a997718512414a2137
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: dc71695b464a4b0f88fe0da4a999ade0
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 57a6cdc7eb7d44f99cc2ceda1b0760d7
- **0.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 32619b14168149c5a2e12a453b214431
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d7b3357c11e749d78482874741ce954e
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 1c445bf6bff84e8c9fa9bc488ca910e1, 4b6138bc9a554ef9a1c14907cacdbb5a
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: db15979d6d1b4981974c0b71ac5354ec, ba7e91581cbe4d2582469fc5e19b2e01
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7c83a595e68441d98c39d6274861490a
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.24, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.24; entities=[]; refs: c9516884c23342fc9d8d21a373c1504c
- **1.20s | G6** Action trial ended: 1b08f341c1384c77bdb9b51a50f258f1; obs=gga-1:blarglike:24; refs: fd652a372d864025bfcf54567487c42e
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: ea316256654d497295b7efbc5a925547
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 7cd2920bd2c24b47b2a3b87f7d222bd1
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: c1fba14cdabd4d5da0cf48983f0481b1, 087ba01018f64bf197d8f6c3509b41f4
- **1.80s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:32; changed_cpu_decision=true; visual=unclear; repeated 2 times through 3.8802378800464794s; refs: 24e5d586e56548a4a9da5d5b0dacfa13, 7f86b2e499594080bb8c4dc2ff71bf6a
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 5be90b315d094b8d94d1d3d55451c17c
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 1e857fa7471e45b3921d27f93a3a35db
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.13, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.13; entities=[]; refs: d5d955fba15c4174b809a97c14e14875
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 2.2s; refs: 7a9166d2c169496e8e5b74ffc89b7d4a, e975fc80090545d0837e28fbe89dd030
- **2.00s | G6** Action trial completed: cfa5f2eeb89b4ee8b22edc8967dc8a26; obs=gga-1:blarglike:40; refs: a6726a976ef441f5be5f3bdec1ac17f8
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 12 times through 4.2s; refs: 820456b97ba546ebb18d27f778e37722, dd9ec068126f49668d16b04792fffd3a
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 7aed595def6a4b1082b197716523b09f, 696d3740852e4fc69d1d6a6d921b6ab1
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.13, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.13; entities=[]; refs: f3db1bc4dc2b48d6ae0d48c28ce22e76
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 0771862c63fd494ab8d0422893412bbf
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.13, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.13; entities=[]; refs: b5d20932ebbc49dc9c85b58a62eff570
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 2.6s; refs: bb73c322798b46edb3b7f429af96bc14, da031943713143f9b4c5d8edd04a8dba
- **2.40s | G6** Action trial completed: 08938c4360d64f8cbd554c1f600b093d; obs=gga-1:blarglike:48; refs: 87bc1d9b6b76407aa06401f947913df3
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 2b8f7f72468d466aa8944d060781d511, 69e488d6fa4d4d4880ba9fc0a1849157
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.13, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.13; entities=[]; refs: 028abc600dc446f3a7955ae9318f234f
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: c1cc472c1d5a47d19cb858a2a1b64daf
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.36; entities=[]; refs: e6d22cf891074663b274343b318601d2
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 3.0s; refs: 6657519f9e1e4516a0d0de0861eec7f9, f3c893b7e8294d51a979c54ac2f2c866
- **2.80s | G6** Action trial completed: 58286a490638474a8f5d3c248bebe9c6; obs=gga-1:blarglike:56; refs: 1d400420b0134c10a7b54cc6781e639e
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 3.0s; refs: d4511ea8f4524cc48e2e1ef421f6344b, 17ec6fc608e541849e1c891e7144eed3
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: d571f8fa990f451aa33033fdf4ad2711
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.54; entities=[]; refs: 0435920c1f0e460b853dd8bef7b66d2f
- **3.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:64; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.15, switching_cost=0.035"; visual=unclear; repeated 2 times through 3.4s; refs: f02741d073db4c2eaadb99bd26dbd776, bb526b698e0748258ad45525a2719c94
- **3.20s | G6** Action trial completed: 019f4eadcc3a4e8c99076978008a132b; obs=gga-1:blarglike:64; refs: f229b93941944defa6d7555e9f3423bb
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:64; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 3.4s; refs: 61d87b79384344f3a391d888f963f1cf, 454929b7690642c28efaac06a78dd540
- **3.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 59de044954904f00b7df1f152c68cc57
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.41, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.41; entities=[]; refs: 88de67fa012b41c38be0b665cc7c0e3e
- **3.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:72; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 3.8s; refs: ed7f2eb80da3495aae2c14ad5d4a45e9, 69e03d73de5c482d9a18df9c37c8647c
- **3.60s | G6** Action trial completed: ddc243c40a9a41c5adb346d9e1f69fb3; obs=gga-1:blarglike:72; refs: bd1fe1c57c5b41caa983a2834acab1b6
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:72; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 30 times through 9.4s; refs: 003ba1350e074887bd0e08266403324d, 4ff606ff4a6c4cd2bfeaa4f033ddb0e7
- **3.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 35913e4c9eef4b09a2727780a5377df6
- **4.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:80; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 4.2s; refs: 8d3fdc608a2442548ee325256b33aba5, fd7961d06ede48e18da12c84bb89153d
- **4.00s | G6** Action trial completed: dcbfd059713e424cb769cf005960d818; obs=gga-1:blarglike:80; refs: c718d6a7f36d442d81550ed7714d5d83
- **4.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:88; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 5.0s; refs: 13a2bdd00fe240d2ab0301d78124ce2c, 8ca7522a020248b6be0921aa6cbebac7
- **4.40s | G6** Action trial completed: e25be896e27744cd81435a10325183a5; obs=gga-1:blarglike:88; refs: b84ff7f237454fee9e460648f053e829
- **4.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:88; state="active"; refs: 7b7095816675476b8ae12c321f7c1f15
- **4.46s | G3** Tactical recommendation selected; obs=gga-1:blarglike:72; changed_cpu_decision=false; visual=unclear; repeated 17 times through 12.321400135057047s; refs: 1998cabdef5b466cac9fe4e1d5e5c08b, 04d876c8cf0b4331b1568d76e9a4fa79
- **4.80s | G6** Action trial completed: 8a416f827a7c49ec9f6242d5513552a4; obs=gga-1:blarglike:96; refs: ae5cb789bbcf4afd853be3754117cd23
- **5.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:104; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 5.8s; refs: 660967b55eb745199f166f48ca8d768b, 1e7a7bb5df3a4a62a29a1adc63b64ac5
- **5.20s | G6** Action trial completed: c62820bd2d8d4d5cb7bb0d9291a32eed; obs=gga-1:blarglike:104; refs: 34c2d9612aae4f13863139f44eb50396
- **5.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ec1d46f117da463da351287a9579910f
- **5.60s | G6** Action trial completed: de19f6fdaa474815847798a3d7859094; obs=gga-1:blarglike:112; refs: c56ae95cc12641dcb7a7ddb200ed526c
- **6.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:120; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 6.2s; refs: 5872ca93eed54c1aa6f804cdfa0fef53, b343606877b4442dbb90de3736a4e6cc
- **6.00s | G6** Action trial completed: f2b6a4b3ea134192a2787df02533444a; obs=gga-1:blarglike:120; refs: e6f694933a0d431181329bef5dfda01b
- **6.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:128; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 6.6s; refs: 935e56e99ccb4205bc449b0b7e103837, 883d564dcc5a49c292b2b2aba725e4af
- **6.40s | G6** Action trial completed: 42e07c00eb8b4f3983fc4a05f232d250; obs=gga-1:blarglike:128; refs: 346ac7b27857457a93b4f59793276de5
- **6.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:136; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 7.0s; refs: 77a2e8025eff43d5acf9486dd781b158, 6d0ea787b892410981ef4bf15c92ed9b
- **6.80s | G6** Action trial completed: b326a9187ce7457092fd4f64e84201cc; obs=gga-1:blarglike:136; refs: 0d84d8568b224d759fa417a3288fd913
- **7.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:144; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 7.4s; refs: 9f4e96255698454f814ec10172b86677, 989d1f4b2bf142dab73f3cc9664ab8d9
- **7.20s | G6** Action trial completed: d2841f8197e24202acfd8613516fa4e4; obs=gga-1:blarglike:144; refs: a3b499eb0df14ea38fe806a35082e138
- **7.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:152; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 8.2s; refs: dbce151ea7cc4049ab8750a4f964cbdb, 6eefbf094f7640c0a5f1adeefb1f4d35
- **7.60s | G6** Action trial completed: a28279d4d03b4d08b4780ace4b99c2a5; obs=gga-1:blarglike:152; refs: dc6e2ea5c38f4b2aa6f34d92bacce987
- **8.00s | G6** Action trial completed: 22ad5ea48ccd4d1fa3587fa65eb4f56a; obs=gga-1:blarglike:160; refs: eefdf14c879f496a99762ad85133e9fa
- **8.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:168; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 8.6s; refs: 24aa8e413409445bab26f4d2645ece18, 3a813be9dcfd4d7088f0076bf40176cb
- **8.40s | G6** Action trial completed: 2d836b2e278148c6b02cba12375e1e25; obs=gga-1:blarglike:168; refs: 194e163c88f540bcbac46ee7d256482f
- **8.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:176; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 9.4s; refs: c4a0b067666d487497989e6e7558d8ed, 3c2f5c6437464c2385602328d58d6069
- **8.80s | G6** Action trial completed: ad7f591a808f40b694e4b8b23828b3d9; obs=gga-1:blarglike:176; refs: 76bd9730ba67488dbf84e013639f64d6
- **9.20s | G6** Action trial completed: a2f4b0facd3f4f85b4aa3539389032f6; obs=gga-1:blarglike:184; refs: d7bf51ca0757406e9ee538a84524219f
- **9.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:188; repeated 2 times through 11.2s; refs: 6f3d25d26d6448518db0d9dc611bdb33, d34baaa89b5242f7a80a0ec119fd8c0e
- **9.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:192; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 9.8s; refs: 8e20ff2efb4e4a12a67e821f87f2b8c2, 00cd7b9e21084026bafe0777108b9519
- **9.60s | G6** Action trial ended: bef46c800dda478493bfb9f8154474b0; obs=gga-1:blarglike:192; refs: 72129925c45649b9823c0e7b5feadd50
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:192; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 14.4s; refs: 7e1f420884f24f53accb64e7155f98e7, 86720a84447b41798ea8d6fc24230928
- **9.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 0a03b620bea649c986913c8d0780d526
- **10.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:200; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 10.6s; refs: c321c62852424b95b91f0909285cef9d, bfe897da5295462aaf0704f379e05a28
- **10.00s | G6** Action trial completed: 746614ff51a444caaa78a848be0e1c79; obs=gga-1:blarglike:200; refs: c884e2449d8c4ed599e64d6aa911a0e1
- **10.40s | G6** Action trial completed: 625c43abe3ec4f05b920e2f575e68f52; obs=gga-1:blarglike:208; refs: b17c775ce06342e09a4f46bf5c36d337
- **10.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:216; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 11.0s; refs: eb285116b70344b1ad4f75222675f4b9, 381504e64f2444d68307812695690715
- **10.80s | G6** Action trial completed: d72ff88235a7476bb10aa13d2ff85e10; obs=gga-1:blarglike:216; refs: f6569721793c41ab818b5fc834a2081a
- **11.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:224; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 11.4s; refs: 644950f642c042708fdb04d5cdfc6fdf, cc5a6350e99e4e63b2c7cb46f7b75a15
- **11.20s | G6** Action trial completed: 712198a6e3aa4ab9b26647019eda13f7; obs=gga-1:blarglike:224; refs: dd432587afea4fee8177a7ec1ac1bafa
- **11.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:232; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 11.8s; refs: 2c24111804a3473db518dd9f1e8ae495, eefc37f40cd140a1ae268377e3e5aa55
- **11.60s | G6** Action trial completed: 2d6589a4a5a24d01b78d7f992b8ed54b; obs=gga-1:blarglike:232; refs: 2de9b7643a014b95886c1326a88f6ab4
- **12.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:240; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 12.6s; refs: 9031cc6a2c094d4f9010b4fec1b1fb64, 4b2f7380184349588f733201b26da549
- **12.00s | G6** Action trial completed: c1a15a9f6d0d42e8972bb4b808657018; obs=gga-1:blarglike:240; refs: 0f83aacc9d8c4f03b7a6e351d696ee78
- **12.40s | G6** Action trial completed: 69e78a198aa944be9f51d44a5f11551c; obs=gga-1:blarglike:248; refs: 2f0262a93b464946814035528eee9784
- **12.59s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:192; repeated 252 times through 79.71091495605651s; refs: c6966fc25292462cad2e162ae20b950b, db3695e490634265834f76eaedd68895
- **12.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:256; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 13.0s; refs: 989e6bbd9207441d963ae4aca5459ff5, 9c9c069a55d3477f92a7a9a42f1ed2cd
- **12.80s | G6** Action trial completed: be7a666243334bb7a8ec535756884ff7; obs=gga-1:blarglike:256; refs: fc38efb986944268a34c2d3b83297e10
- **13.00s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:260; repeated 3 times through 52.6s; refs: 8381c99ffd134bce84a95999794c8094, 9d91b6ebe9f54f708b4bda26ae813a14
- **13.12s | G3** Tactical recommendation selected; obs=gga-1:blarglike:200; changed_cpu_decision=false; visual=unclear; repeated 31 times through 26.75786059908569s; refs: d8398491f69643309e18d51c61c1c1c7, 1a6db063192d46d48c417b3f29bd8aff
- **13.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:264; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 13.8s; refs: c9eb19f831724b98b5a47039b403d0d5, 33e1301d03474498a070db18bd012c5a
- **13.20s | G6** Action trial completed: 85e55115f0cd498c9c3f2d5df4d1aa5e; obs=gga-1:blarglike:264; refs: d0c9dab8a9df452ea7b0eb1b3e0e5ce7
- **13.60s | G6** Action trial completed: 62566b8ff7fc4935a5691dd5abf18def; obs=gga-1:blarglike:272; refs: 22d3de3997e9470e8a079373b51daeb1
- **14.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:280; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 14.2s; refs: af792c71949f4a88b265c9abcfd89820, 2e407760744e4bd2bc7dabbe3916a4e2
- **14.00s | G6** Action trial completed: 4636afae735f469babac9e03c7a01aa1; obs=gga-1:blarglike:280; refs: e411d2d748db49dfa6e052bb5a242036
- **14.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:288; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 17 times through 17.6s; refs: 112443e3868f4e889e4f96369bf901ca, 15d5b7f7293447d6b7fd6b84c8d3aa64
- **14.40s | G6** Action trial completed: d5cb22218330414ab9cf0a17f57f79a9; obs=gga-1:blarglike:288; refs: 5d3d4c6a5a7d4d859a16107a05ea1c77
- **14.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:292; state="success"; refs: 5254713cac844156a681bb1ea7ed03af
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:292; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b418b544417843d8a4349a2376e3b269
- **14.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 8771ff2b0d3443c790d418d0e96b5313
- **14.80s | G6** Action trial completed: eba2cfe049fc41d584a5bd165c9916e2; obs=gga-1:blarglike:296; refs: eacdb3506cde4c1099f2c054eabac775
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; refs: 3118e1689d9848e99c8bcff1473156c9
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.6s; refs: 011921286fbb4c50b05f9d5224377389, 2c2fe86afb5a4974b50193c57f71515d
- **15.00s | G2** Lifecycle success; obs=gga-1:blarglike:300; state="success"; refs: f0bf5f34f56a4d6faa2568e375538b25
- **15.20s | G2** Lifecycle success; obs=gga-1:blarglike:304; state="success"; repeated 3 times through 15.6s; refs: d8f9251e8af94f45a738d12a8c4c4507, a76cd0de0f9a40e28df9e2dc74c84531
- **15.60s | G6** Action trial ended: f8a48f238d954b6998236d7ebfcbce86; obs=gga-1:blarglike:312; refs: 147f539f21fb46a19c72ef3c97c1b5f4
- **15.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 7f26caaee4b143518dacbcde842de8dd
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:316; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 20.4s; refs: 519e354374274e24b7c9c2040ef0d5c0, 5379552b0e1b4520b33dd14ff0b075a2
- **16.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 7f24e288610f4b0c98f2b1c2aebd0d4d
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: a3f35c3b80124c8b91b04294f2624703
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+57 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 576f592d72fc432da47c781c6bef5d2b
- **16.20s | G6** Action trial completed: 0c953f17ec984044909048e70bee2b59; obs=gga-1:blarglike:324; refs: 0dc44c6ef8fc44c9917daaf695a5c61c
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: 77327d8161424e6eaeeb64d6a31da5ca
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=57 (+3 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=57; refs: 48ba138b8b904e10bed81b9725a725f4
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; refs: 2add6d9055dd4f888d54f2a799d6b811
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: cef80d27c9d84fd9a4c8ceacfd35eac4
- **16.60s | G6** Action trial completed: c6b6975d1bd8479fb7abfd1c6a67987e; obs=gga-1:blarglike:332; refs: b6f92209e1c34515a145cd73eda02692
- **16.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:332; state="uncertain"; refs: ad0f46ceca274590aa04dfded6dc9796
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: b87b7f02d8ff46eab86dc5241fdf59be
- **16.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:336; state="uncertain"; refs: eebc5c40bc8b465da9dd62e2d96e921c
- **16.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0cb344378dfa4dfd9edd8264e0210089
- **17.00s | G6** Action trial completed: 8c278fea078f44c8be20566196cf3cd9; obs=gga-1:blarglike:340; refs: da380994ea3a41aa96a61d7d228fd70a
- **17.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:340; state="uncertain"; repeated 9 times through 18.6s; refs: 31d15a92d95f4f6fb9da67bdabc80d12, 46784f5d6cf14a379949ccd100fe106a
- **17.40s | G6** Action trial completed: 4262899852e942f68851fea688164cad; obs=gga-1:blarglike:348; refs: 3ff3e8ea8ea44780ac48db456e07f04e
- **17.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:356; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 18.0s; refs: 26618394217a4f59bbf7f19beeac1976, 3826a91fb9204683b3bbba041a33066e
- **17.80s | G6** Action trial completed: 97b4993c567c4d019adb4d47a2ffbf81; obs=gga-1:blarglike:356; refs: 8ba7c566efe640f9b1d3ab25c3a9f126
- **17.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4514, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_track_id="cpu-provisional:gga-1:blarglike:4514"; player_identity_confidence=0.25; entities=[]; refs: 9ea1e0d622c84d00ae559ad714cffba9
- **18.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:364; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 18.8s; refs: 229f5ea64a49477e8ea34906f3d2cde2, 678c5c65df7b4518926e6d58829c2cd9
- **18.20s | G6** Action trial completed: 9fc91c187102470a8ebe686de5bfca78; obs=gga-1:blarglike:364; refs: 4787ae511835486e8fbe5c726a8a3e7f
- **18.60s | G6** Action trial completed: 9be2fdf00a62432194c927a530377323; obs=gga-1:blarglike:372; refs: 381cf062204e4e2bb07917b89ddb872c
- **18.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:376; state="active"; refs: 09c67b079c7b4233be5513d52ffec4f3
- **19.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:380; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 19.6s; refs: f8a40d9e26a845fe961b69cba4f7c9c1, 1a396bd059a74b3db7c2ee8ef250a6d8
- **19.00s | G6** Action trial completed: 2841e246975740f8a6af36935c1f5474; obs=gga-1:blarglike:380; refs: 644462583f0c49f0ac2ff939d7398b85
- **19.40s | G6** Action trial completed: 415b8f62e60b4a19a5d1981496234e6d; obs=gga-1:blarglike:388; refs: cb0b6ee3a3a540ef8ce672102ffd6527
- **19.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:396; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 20.4s; refs: a6aac84e647746e087aa045cffee6574, c4f4aad0bbb04ed8ace5bbdf2a07659d
- **19.80s | G6** Action trial completed: 11678db71da64671bf1bc96dc95ee6e6; obs=gga-1:blarglike:396; refs: b4074f56a9714193a8baafc0a39887f3
- **20.20s | G6** Action trial completed: d690cd1a4c0849b9bf3ad5b0e35d295a; obs=gga-1:blarglike:404; refs: 110aabeba2a54c2ba1354c1c5b447d39
- **20.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:408; repeated 2 times through 22.0s; refs: b782d6fe5d384012ba6e0c8f38aa75fc, df53a28f7b924940a98c486b7d7b4e2d
- **20.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:412; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 20.8s; refs: 4a38e05be45f4c4fb63b3e5197401a01, caba29b63cbf4c77a25da6c621be156c
- **20.60s | G6** Action trial ended: a3d0bd5fdc024ca99ac5286eb2928357; obs=gga-1:blarglike:412; refs: 739874d077524d7999124fb51e39b2dc
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:412; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 25.4s; refs: a747c223ad87447a96f9f46a1d859e31, c4bf7623aa094b39844fcf8c9d828583
- **20.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 53a8856be05547259185f70d0a8e3d4e
- **21.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:420; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 21.2s; refs: 59f8122f61c748d1af033e7c937c930a, e9bc4b4ed37d4986b3e29bfc8963431c
- **21.00s | G6** Action trial completed: 634fd95727ad4f85aa68da0bb1b1c1ff; obs=gga-1:blarglike:420; refs: 19a41da0a0e44f62b270dacc44a8b8b6
- **21.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:428; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 21.6s; refs: d05ff52a817f43c19f67edaba8fb697e, 71dfdb4a179f4cb6bc64b1c218b75b6c
- **21.40s | G6** Action trial completed: 26ebaed46e4e43faa344e859d822bc48; obs=gga-1:blarglike:428; refs: 547644a0cd544650a8ee080e73c41ade
- **21.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:436; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 22.0s; refs: a4d0a5a02b7944bf91df89fb09346f90, 461dbda7326b43598acd493eea0b7bc5
- **21.80s | G6** Action trial completed: 3b017a3a0b364b47a0567313eff3ca7c; obs=gga-1:blarglike:436; refs: 805e51d06440476aa19cdef5f187b1c0
- **22.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:444; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 22.8s; refs: 137d44687a8a418fa5e7ab0a66b340b9, f496c25b931d4060841e408408837395
- **22.20s | G6** Action trial completed: 503d0d65cc2d49b9818a9bd1bc163d67; obs=gga-1:blarglike:444; refs: 6481941251544337a1d26877761ed5e5
- **22.60s | G6** Action trial completed: 2eafa686b31644599c8e7169c3efa14d; obs=gga-1:blarglike:452; refs: 3d6470f2380d4ee3948b5c4811f0947f
- **23.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:460; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 23.2s; refs: bfcb156df8bb48a28e45ae6ea72443bf, 297959fbee92489595acb64216329b03
- **23.00s | G6** Action trial completed: 35929cdaddd74c3ba624e7254208a48e; obs=gga-1:blarglike:460; refs: a538db93a8344e6b93f5499c48ad9a8e
- **23.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:468; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 24.0s; refs: 0c223d063f4d4a46876ddeeffe580877, 958a491103284125beef703ff1c85a66
- **23.40s | G6** Action trial completed: 4de13679d9884612ad399f7b590fff76; obs=gga-1:blarglike:468; refs: faf638431cf944729df687a18d638a8e
- **23.80s | G6** Action trial completed: 8184653d5ef045a58a27d4c23e6fb3fb; obs=gga-1:blarglike:476; refs: 5f70b4aa6bfa4e9987a8638718fab0bd
- **24.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:484; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 24.4s; refs: f08d58e6d57f42c8b500ca652557a8d4, 847f5001ba9b4e159c738421eb1e03cc
- **24.20s | G6** Action trial completed: 87d1e76c5fea4339a8a35990b4193edd; obs=gga-1:blarglike:484; refs: 47df9382b35d48809f390ad2881ddaef
- **24.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:492; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 25.2s; refs: 3bdec17d8095412cb78555359aff59a5, a9e0b5ecbe764cbcb350f30b59ad6ded
- **24.60s | G6** Action trial completed: 4d0b9c8db8e649f69ae748d27cacc939; obs=gga-1:blarglike:492; refs: 2a57195571d34f348d7358a6613d37d4
- **25.00s | G6** Action trial completed: 1f7d19504d004dc6866211ffde2381fb; obs=gga-1:blarglike:500; refs: 40111b09f97e4d819b2964741441e05e
- **25.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:508; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 0e7b4b0143c9431b8354f61a4460f177
- **25.40s | G6** Action trial completed: 065fdc9576104b1ba35024769a890bcb; obs=gga-1:blarglike:508; refs: 5a9246f5715a419dad679998391d67df
- **25.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:508; repeated 2 times through 27.0s; refs: da77d026f7c248baa97f33f6a16f501c, f77552012f154eb9bec0b010f8745864
- **25.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:512; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 25.8s; refs: a1d3acad9b4e4d74a0f8a8062f0007b6, 4c796960230f4722a17fac27f96ef0ac
- **25.60s | G6** Action trial ended: eb279c53dfa5484988abfbf101c646cc; obs=gga-1:blarglike:512; refs: e350eb6a59de47428bb7a5e4071dfd0c
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:512; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 28.6s; refs: b63243d27af44ea99b08361fe7782571, bf289a38abc34d95abfcb67c022321ea
- **25.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 06fb2fa4bd1e46d98f1f8a0a7f014e90
- **26.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:520; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 26.2s; refs: e744650ea27e431c85673580fb244ffb, 4a87222382f24bd096c14870d7f35cbe
- **26.00s | G6** Action trial completed: 89e44031d07240dd8f810ab771de4d17; obs=gga-1:blarglike:520; refs: 31ddd4468bee4106b88c98a16dda06b6
- **26.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:528; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 3 times through 26.8s; refs: b45a6e83473148149dea0ce71e6986ba, 6a66a163208b489ba789296be75de234
- **26.40s | G6** Action trial completed: 687ea61b6cdd4d7ab94a786d972b8c27; obs=gga-1:blarglike:528; refs: 9b145b25d1a548429353b28ed562f72d
- **26.80s | G6** Action trial completed: 56e3006417734751aed051514b215519; obs=gga-1:blarglike:536; refs: 0306e674cb03471fb5d7b657921ec7c4
- **27.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:540; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 27.6s; refs: 7e0feaa8772c4fd89e13dad7131b1d2c, 0dd8f6b08eff44ed96abf1a117837104
- **27.00s | G6** Action trial ended: 39269fabde3342599fb6ff5bb872eeb1; obs=gga-1:blarglike:540; refs: 274ae9b9c5944fbd99b5694ba03e04a7
- **27.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:540; reason="extraction unavailable or outside expected range"; valid=false; refs: 358a657c0d424f9584fb0f9f7ba87388
- **27.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:540; reason="extraction unavailable or outside expected range"; valid=false; refs: 0ebca21e23564cbaa331700a2d21b334
- **27.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:540; reward=0.0; refs: ff06c547e53a4cef8304749b7ae136b3
- **27.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:540; reward=0.0; refs: 3e406c629a6748beba651027e0fcb47c
- **27.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:540; reason="extraction unavailable or outside expected range"; valid=false; refs: 4317248e276a4185babe131f292656e0
- **27.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:544; reason="extraction unavailable or outside expected range"; valid=false; refs: 495d1d79f30f4e0baffd8e32034acff5
- **27.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:544; reason="extraction unavailable or outside expected range"; valid=false; refs: c918a380d8774e278b7a1da3389d43c1
- **27.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:540; reward=0.0; refs: 7469328ab29f463a98a5e7ffb8cf34c6
- **27.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:544; reward=0.0; refs: 2c9744d4546a4aa0aa1f557ba5f25bb4
- **27.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:544; reward=0.0; refs: 65dd0543ea974c58bedbbe226168ca7a
- **27.40s | G6** Action trial completed: 6b0fc36551a446d5b41c801d8464e128; obs=gga-1:blarglike:548; refs: 63568ce0dccb40c4b77d5f60bf05c21e
- **27.59s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:420; repeated 37 times through 79.72055697708856s; refs: 32f65ff7229b41dea92b9fd2b1ab2e62, d4fc517a1f3441f59cbdc73b563ee6c6
- **27.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:548; reason="extraction unavailable or outside expected range"; valid=false; refs: 97b9fb0dabfc421dbd2188327a55776f
- **27.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:548; reason="extraction unavailable or outside expected range"; valid=false; refs: 3a2f339466fe4ad39ff6af95de5f94b5
- **27.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:548; reason="extraction unavailable or outside expected range"; valid=false; refs: 21fdda3d5ce14c60bb00fe48927f67d4
- **27.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:548; reward=0.0; refs: c73a763754e746a4a6830b064940f5e6
- **27.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:548; reward=0.0; refs: 825713a5c6a24f81b5a8384c41b95f36
- **27.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:548; reward=0.0; refs: 9edc5d0435d045f3b60416424ffcff7d
- **27.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:552; reason="extraction unavailable or outside expected range"; valid=false; refs: 23d0e680bd5b424eb858fda3928786bb
- **27.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:552; reason="extraction unavailable or outside expected range"; valid=false; refs: 134a4fea1b4b420abc83e7ffa39829ae
- **27.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:552; reason="extraction unavailable or outside expected range"; valid=false; refs: a3ad41098f1c47debfb1cac0ef9f2833
- **27.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:552; reward=0.0; refs: 72602208d8e14cd8ab4ff0f96d72d78a
- **27.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:552; reward=0.0; refs: 56d44ba7222d4d99b210b44778ace3ae
- **27.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:552; reward=0.0; refs: e1d998a8ed834eefbd57055cf5881002
- **27.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:556; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 28.0s; refs: 85eacb9afc1e4166915995e22d42fa13, 5430411cef5a4646bcfba7c50be2ab14
- **27.80s | G6** Action trial completed: 2259597372e84c3ebcdfe6b70fabf625; obs=gga-1:blarglike:556; refs: 3a1f6943d70f41c28b69ac52bd3539ab
- **28.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:556; reason="extraction unavailable or outside expected range"; valid=false; refs: d944dd787766496fac61ab989e5726d4
- **28.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:556; reason="extraction unavailable or outside expected range"; valid=false; refs: 6304a1a561884d1faa076d016b0921d2
- **28.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:556; reason="extraction unavailable or outside expected range"; valid=false; refs: 4a4de75e2ca7444db0a26259ee591dfe
- **28.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:556; reward=0.0; refs: 268376e2b44f40d1a910b5eac3bfd4dc
- **28.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:556; reward=0.0; refs: bf40192da1c244f9b9754736808ab70e
- **28.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:556; reward=0.0; refs: 31de7aebfe194868a48ca71b666fd034
- **28.14s | G3** Tactical recommendation selected; obs=gga-1:blarglike:428; changed_cpu_decision=false; visual=unclear; repeated 14 times through 33.25626715901308s; refs: 476a919314704b01a01da7a8ba7cdcb2, d930d16356a648d788a518e32fbed6f2
- **28.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:560; reason="extraction unavailable or outside expected range"; valid=false; refs: 69c49261459640b9818aecb505f97f7b
- **28.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:560; reason="extraction unavailable or outside expected range"; valid=false; refs: 00b93cd35f3c4d60a90284ed68477086
- **28.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:560; reason="extraction unavailable or outside expected range"; valid=false; refs: e1d56270197c47259f96657b6ee9be58
- **28.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:560; reward=0.0; refs: bc93e2dd4cad4582a41968f18f574a1b
- **28.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:560; reward=0.0; refs: 9561629c326547829744e270fe5ba0ad
- **28.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:560; reward=0.0; refs: 3c9f546dc41940219b0dd62a96923f0f
- **28.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:564; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 13 times through 30.6s; refs: 98f37cde876644fb885c6d1de5c7d168, 66c93f1fe8b34ff584ace462ce99c1f4
- **28.20s | G6** Action trial completed: 388fff0f777d411d8b29472c9aa7bc9d; obs=gga-1:blarglike:564; refs: 872c07e4f6b548fd897ad09def3a3589
- **28.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:564; reason="extraction unavailable or outside expected range"; valid=false; refs: d52fdc47c62246568e33e4ec17f246b3
- **28.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:564; reason="extraction unavailable or outside expected range"; valid=false; refs: adb0663722214231aa9b8deb2338c177
- **28.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:564; reason="extraction unavailable or outside expected range"; valid=false; refs: 9e6e33c4a1864b39bb9fa33274215705
- **28.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:564; reward=0.0; refs: 33403c8edea84c529fd79c6c59edf3df
- **28.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:564; reward=0.0; refs: 1bb5d50838194c8ba8d325a3009611c4
- **28.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:564; reward=0.0; refs: de78dc5ee6b74f2980b970d8e5b2eea9
- **28.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:568; reason="extraction unavailable or outside expected range"; valid=false; refs: aa3da459e3c540eaabe3c5a019ff8b1a
- **28.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:568; reason="extraction unavailable or outside expected range"; valid=false; refs: aeeda79534954d5daac8bee0c360e003
- **28.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:568; reason="extraction unavailable or outside expected range"; valid=false; refs: 6d983fb783a242eda955e76a714eb71a
- **28.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:568; reward=0.0; refs: 9e7705173ef94e4196a545331dca3954
- **28.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:568; reward=0.0; refs: 2e468f57009349c39cbd8b30d239ae01
- **28.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:568; reward=0.0; refs: 4223b3666a1340b2bb891b46c423a781
- **28.60s | G6** Action trial completed: f2e164e63e704a34a2d5b36036a20f77; obs=gga-1:blarglike:572; refs: 384ff6c49fd244949bebed78ecc1c86e
- **28.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:572; reason="extraction unavailable or outside expected range"; valid=false; refs: 72d009db6ca44b76bf064dcf5df56379
- **28.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:572; reason="extraction unavailable or outside expected range"; valid=false; refs: 1fed92f1d97a4058be6931505f2bd4e9
- **28.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:572; reason="extraction unavailable or outside expected range"; valid=false; refs: c636f801138c4b75acae38499b971d91
- **28.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:572; reward=0.0; refs: 140996c4b0ae4a65824425b82154526f
- **28.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:572; reward=0.0; refs: 6ea6d3188dd849f8a9983bce8497f7f1
- **28.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:572; reward=0.0; refs: 691fbdd4de3546af91bd105498ed9bcb
- **28.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:576; state="success"; refs: bf6f545ba87c4033bc34a8b3fb18f555
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:576; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: bf45bebd3f264c89a8fcffc064e4ba43
- **29.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 1ca430060d4e4f98b913ec9cf58ee148
- **29.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:580; reason="lifecycle_epoch_or_applicability_changed"; refs: 2f3c3de2bfd04b3b8ccfd365398e1037
- **29.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:580; reason="lifecycle_epoch_or_applicability_changed"; refs: e7fbf1d3b0d849a7b5e42e7653623ae8
- **29.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:580; reason="lifecycle_epoch_or_applicability_changed"; refs: fe4298059d414bfd8f22d64c7d3cc797
- **29.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:580; reason="lifecycle_state_not_applicable:success"; refs: 16f8bf3d3d9f44189bdddde29d1b8ca5
- **29.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:580; reason="lifecycle_state_not_applicable:success"; refs: 4688d9e3753e40cbb47679a8d8a77d07
- **29.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:580; reason="lifecycle_state_not_applicable:success"; refs: 7ea287c40e4b4264acecc5e61f7e7ece
- **29.00s | G6** Action trial completed: 43a07b7330794d34b1cb175f2a9ddffe; obs=gga-1:blarglike:580; refs: 347a05ae041344ef8724ca020667eced
- **29.00s | G2** Lifecycle success; obs=gga-1:blarglike:580; state="success"; refs: 7ea61ef2bc8e4d10a861e6df410a2a44
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:580; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 29.8s; refs: ce245a5de61649d788e421e71dc1de53, f411e4b5d46a4f9c93f9659f0621a904
- **29.20s | G2** Lifecycle success; obs=gga-1:blarglike:584; state="success"; repeated 4 times through 29.8s; refs: 00861d251c0d4ce1beb59fd0ad53d007, 135ac35261f946768c856ee7b1edfa42
- **29.80s | G6** Action trial ended: 18fffe97036441a3962cde23296a628a; obs=gga-1:blarglike:596; refs: 8a2588bcd0164decb178038c5ba3ecfe
- **30.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:600; state="uncertain"; refs: fde21a8aef5844b0b97ea3007cce0c4f
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:600; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 34.8s; refs: eb1842b196994d71a97eddae54be9c26, efbbf4adfff1412e8202256300b5e4f7
- **30.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 53dcf0678e0546a39c4fee2f5df64266
- **30.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:604; reason="lifecycle_state_not_applicable:uncertain"; refs: 13f9027605dc43ad811cc0074b67a2dd
- **30.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:604; reason="lifecycle_state_not_applicable:uncertain"; refs: afd5a89aa09f4bf4bdb7ee8c6f3dfe34
- **30.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:604; reason="lifecycle_state_not_applicable:uncertain"; refs: 5d57ef7ff91847a3802aae4014eb2203
- **30.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:604; state="uncertain"; refs: c67904c6b9ff4f818ecb6e1a28fdcc44
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4514, identity=0.26, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:4514"; player_identity_confidence=0.26; entities=[]; refs: 962a27d506ab4db18241b24550415bd3
- **30.40s | G6** Action trial completed: d9fb19b5d2c143ad80a4306c2b58fe79; obs=gga-1:blarglike:608; refs: c224f6905602424db6011c95e56ab9c2
- **30.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:608; state="uncertain"; refs: 0a9c25742733411ea24d2d2e05eda817
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4514, identity=0.26, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:4514"; player_identity_confidence=0.26; entities=[]; refs: 5f4f5fa0e97b4e499b84ec1fd9225db6
- **30.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:612; state="uncertain"; refs: 93605880962042c7aecdb1926f7be4b7
- **30.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4514, identity=0.26, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:612; player_track_id="cpu-provisional:gga-1:blarglike:4514"; player_identity_confidence=0.26; entities=[]; refs: e0e2a79115514fd9a8e798c952eb001e
- **30.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:616; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 31.0s; refs: b09705a1a3224dc197cd123b2557162c, a7e97485ced44250b1d5ac358444fa9b
- **30.80s | G6** Action trial ended: fe58590c968b43dca5ffbf627d3f797f; obs=gga-1:blarglike:616; refs: cc28a09dfd714a59b138a96bf94a928f
- **30.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:616; state="uncertain"; refs: d361a2ecf02445e1a0040ae95ce87eb1
- **30.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8256, identity=0.39, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="cpu-provisional:gga-1:blarglike:8256"; player_identity_confidence=0.39; entities=[]; refs: 65c77d4561de469a9d6285f5b6922a4e
- **31.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:620; state="uncertain"; refs: 7801b33751cc477ca25324d800d9f334
- **31.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4514, identity=0.26, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="cpu-provisional:gga-1:blarglike:4514"; player_identity_confidence=0.26; entities=[]; refs: 2b846604cf3f4880b8b89364485f9238
- **31.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:624; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 31.4s; refs: fb4b54a6eff04c33a48d1a96d0b12b63, 1bedcb745da2403f8de08f6273e3dfd5
- **31.20s | G6** Action trial completed: fd39c795cb424fdcbc278a8d5764dc02; obs=gga-1:blarglike:624; refs: 1df2f800c2974ffdb6a21b7cb8393580
- **31.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:624; state="uncertain"; refs: 1c4923166f844cc09d363f3710870273
- **31.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:628; state="uncertain"; repeated 8 times through 32.8s; refs: 5a80a4b00b494f96b863c72c03da496f, 93f6630f4f754c5a849f33833967b696
- **31.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4514, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:628; player_track_id="cpu-provisional:gga-1:blarglike:4514"; player_identity_confidence=0.25; entities=[]; refs: c607914b9d3c4620887b2c69f62eeac2
- **31.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:632; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 10 times through 33.4s; refs: e114c2171d5c40ff975def6b5c7c2b66, 9aa6f3df5bdc47a29c8a9fb2e9ab7941
- **31.60s | G6** Action trial completed: 37c3de40d5d04c2989ec1f4239e24458; obs=gga-1:blarglike:632; refs: 1455b36efe7d495fbb717ff7a4c45834
- **31.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4514, identity=0.26, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:632; player_track_id="cpu-provisional:gga-1:blarglike:4514"; player_identity_confidence=0.26; entities=[]; refs: c557b7fcb13d4eaab29075527987f3f1
- **31.92s | G6** Learning update: action_sequence; obs=gga-1:blarglike:484; outcome="repeated_stagnation"; repeated 3 times through 52.270920067094266s; refs: d02136d4058b42c59942cef08a42a6f0, fa9778aa412442e2aca917e6fcdbd896
- **32.00s | G6** Action trial completed: 7607111050874a0d8ea8abf5aebd4e88; obs=gga-1:blarglike:640; refs: 3e1a0b16861444dc8718890ec4f07e34
- **32.40s | G6** Action trial completed: 381a599aeb7e4a2b8ddc5a2e3c2c9e75; obs=gga-1:blarglike:648; refs: 385dede5a6b04def93e4a28d251f4d66
- **32.80s | G6** Action trial completed: 09daa02b0ea34531a7e51ff97ecbe77e; obs=gga-1:blarglike:656; refs: 8a2bd6ad2c8a40b09b537b202c74fe3b
- **33.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:660; state="active"; refs: 679fc089ef1f4b1887cbf758cefdb05e
- **33.20s | G6** Action trial completed: 3937d0b5f5c545989ade43b93549bb54; obs=gga-1:blarglike:664; refs: 7ffa789cfa1841c2a7557d7d6b9da27f
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4afd5a70d2d54d8e92f9faae4819ad99
- **33.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:664; reason="extraction unavailable or outside expected range"; valid=false; refs: fd1a227ac61849199e50ef4079979849
- **33.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:664; reason="extraction unavailable or outside expected range"; valid=false; refs: 267ba42ab2fc4dd9b993d12dbcbf231f
- **33.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:664; reason="extraction unavailable or outside expected range"; valid=false; refs: 116e6cb2fe05490ea7beb476358fb3df
- **33.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:664; reward=0.0; refs: f45dea9c167d44eba7e6afb77c19b6e2
- **33.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:664; reward=0.0; refs: 8524c5f259b6486cb1e50b3ff8480937
- **33.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:664; reward=0.0; refs: 13a940adcc86415b823889994456433d
- **33.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:668; reason="extraction unavailable or outside expected range"; valid=false; refs: fc13200bf5af44ff8c87cc67105f4f91
- **33.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:668; reason="extraction unavailable or outside expected range"; valid=false; refs: f29c4b2596654e43a3e0de060b92bdcd
- **33.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:668; reason="extraction unavailable or outside expected range"; valid=false; refs: 7acbf1b7d2164109b8a39d3d3a45df37
- **33.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:668; reward=0.0; refs: a36e3bcdf0a2459d9df4941f3cce791d
- **33.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:668; reward=0.0; refs: 1891e70c6c89432aa843339839d9d759
- **33.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:668; reward=0.0; refs: b997f062339e424faf151034e46ee9aa
- **33.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:672; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 6 times through 34.6s; refs: 959aefc17a4444b1aeb03d740ac58286, d32277b5ce3a4e59b732cb54d03e0b66
- **33.60s | G6** Action trial completed: ec7c840dcbba4ba094f6add49d0ab6ca; obs=gga-1:blarglike:672; refs: 3081b9c282174a25ba7969e6c1f9e793
- **33.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:672; reason="extraction unavailable or outside expected range"; valid=false; refs: c2508e0c9c2742ca9eead52fbc5139cd
- **33.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:672; reason="extraction unavailable or outside expected range"; valid=false; refs: f5d54da16e98472cb980e2abb8f8f83f
- **33.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:672; reason="extraction unavailable or outside expected range"; valid=false; refs: d422df2156c3424faa443c719b7c93e6
- **33.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:672; reward=0.0; refs: 799343a1d4bb423b8ab63ae6bc8fdb23
- **33.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:672; reward=0.0; refs: 419b83c797db4d6788af2b2acbb56e1a
- **33.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:672; reward=0.0; refs: d0b137dd19fb450094f35fe5ea91bd92
- **34.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:676; reason="extraction unavailable or outside expected range"; valid=false; refs: 31e391db05e74b99a7db9e3cea49882a
- **34.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:676; reason="extraction unavailable or outside expected range"; valid=false; refs: a9b0094d04c547af8f4be74c3111944d
- **34.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:676; reason="extraction unavailable or outside expected range"; valid=false; refs: d7926938f90e4c19b8a3483c2fd45727
- **34.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:676; reward=0.0; refs: 3badc5ff74854882952063c50dca410e
- **34.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:676; reward=0.0; refs: fe6fe646a354448f9c1dc7ac1e09b4f6
- **34.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:676; reward=0.0; refs: b52e080c96674e8cbe234082788f6495
- **34.00s | G6** Action trial completed: fbb9fefcf96140d798a87209f65427a8; obs=gga-1:blarglike:680; refs: f11c0d7d7efb4408a515ba29e104b242
- **34.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:680; reason="extraction unavailable or outside expected range"; valid=false; refs: ce102b1fe38c421ba488e12760e8711c
- **34.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:680; reason="extraction unavailable or outside expected range"; valid=false; refs: cd85d7ecbb2548f1b1ef939b2d3ace47
- **34.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:680; reason="extraction unavailable or outside expected range"; valid=false; refs: 1d9c1d81788e43a4a094a5a27d8f8b93
- **34.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:680; reward=0.0; refs: c5c488f29fc24dafb49f68a39e2ff051
- **34.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:680; reward=0.0; refs: dbe89a68a0194a5b9d55bd2d229ea5ff
- **34.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:680; reward=0.0; refs: 842ae7b4a5ea4bfd9aea5e7ee436acf9
- **34.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:684; reason="extraction unavailable or outside expected range"; valid=false; refs: fb3fa5e3ee5f4698b75d04e002ee669a
- **34.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:684; reason="extraction unavailable or outside expected range"; valid=false; refs: 925418c3a19b4543a0661c5306e08f34
- **34.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:684; reason="extraction unavailable or outside expected range"; valid=false; refs: e2fb4d1948334d9483ba57d577417b8e
- **34.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:684; reward=0.0; refs: 6be28daa727f4f3dab98bf8ff3271d5b
- **34.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:684; reward=0.0; refs: 83adbd8f5ff04bd7b9d6d318779591ef
- **34.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:684; reward=0.0; refs: 19178fcba0b14553a117a4ccea4533a7
- **34.40s | G6** Action trial completed: fb673bf535b84ba3ae81e7ceb7712930; obs=gga-1:blarglike:688; refs: d37d5831c0e247ab903269428473e701
- **34.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:688; reason="extraction unavailable or outside expected range"; valid=false; refs: 2ad11f703c63452cb3471f92244b87f2
- **34.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:688; reason="extraction unavailable or outside expected range"; valid=false; refs: 4e70f04ddfe14dceb4eba82d9225bb05
- **34.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:688; reason="extraction unavailable or outside expected range"; valid=false; refs: aaa665c05c424806b4a9f3fa4f482e56
- **34.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:688; reward=0.0; refs: 9ae699552c0a4eb797e2e4d01eff8267
- **34.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:688; reward=0.0; refs: 6a71b0246cfc4324a3296dd03b8cef7f
- **34.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:688; reward=0.0; refs: 1b94e32044334af48a26021732cae55c
- **34.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:692; reason="extraction unavailable or outside expected range"; valid=false; refs: e1d9288c79644072a24b287553acf137
- **34.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:692; reason="extraction unavailable or outside expected range"; valid=false; refs: 1c7cc32b34b34a98a67909ec3e5e4399
- **34.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:692; reason="extraction unavailable or outside expected range"; valid=false; refs: 70f913a5b9cd47e0a97c47044af0695e
- **34.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:692; reward=0.0; refs: 98f67003f0de467295034b28a2f40e11
- **34.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:692; reward=0.0; refs: 859f4f96e39e443da94ccccceeee7dd6
- **34.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:692; reward=0.0; refs: f3c130436b444beca552ca3f06f137b2
- **34.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:696; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: eecb4ed6ce1f44d999f163eaa9211344
- **34.80s | G6** Action trial completed: 6453be58d47f4a30a2ec211291df40f1; obs=gga-1:blarglike:696; refs: 774ce0456bfa4480acd9a4647c7eacfb
- **34.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:696; repeated 2 times through 36.4s; refs: 4479715b6b784619b2811093bbcfdd90, 7988516f123a438eb66f23b732bf179e
- **35.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:696; reason="extraction unavailable or outside expected range"; valid=false; refs: a553657d07d446a5af367cdb943b8939
- **35.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:696; reason="extraction unavailable or outside expected range"; valid=false; refs: dc3e28c577b54c9994115131a282b7db
- **35.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:696; reason="extraction unavailable or outside expected range"; valid=false; refs: 337ae5769d414134a1211e0989188b6b
- **35.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:696; reward=0.0; refs: 841199800b2244779539f590e42d2ff5
- **35.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:696; reward=0.0; refs: 95f4bf227242432aa3396deefdb8f5d2
- **35.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:696; reward=0.0; refs: 8af5d5436d164296b6edcbcf4b716133
- **35.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:700; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 35.2s; refs: ba5feffc080b42c7be55dfc791299b0d, 2578095bd95f46b9bb70f4c8c6d2acb3
- **35.00s | G6** Action trial ended: f16d0200caf045bb8f13d771ff1ecea7; obs=gga-1:blarglike:700; refs: 4b668b5dfe584206bba7e931c34a50cc
- **35.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:700; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 41 times through 43.0s; refs: 0cc157e54912489daae7357971f0e35d, e101bbb1b2fb41da98d2ad79599f1dd2
- **35.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 33df6adb05b0476da6e00a06ace91bdd
- **35.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:700; reason="extraction unavailable or outside expected range"; valid=false; refs: fe85d59d78e64e268670a845cf4e6bc0
- **35.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:700; reason="extraction unavailable or outside expected range"; valid=false; refs: b22af477f24c4197a1e3ac594c9052f3
- **35.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:700; reason="extraction unavailable or outside expected range"; valid=false; refs: 726de613524f46fd98fa91fe49360bbe
- **35.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:700; reward=0.0; refs: a5cafb0beb984d84995f04fb544f19e7
- **35.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:700; reward=0.0; refs: 3882268f40104d6d98ccd9f3385e85dc
- **35.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:700; reward=0.0; refs: 4982085dca32409192e1324330f0f173
- **35.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:704; reason="extraction unavailable or outside expected range"; valid=false; refs: 842b44e57cc44f52b3a80c3f193875f3
- **35.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:704; reason="extraction unavailable or outside expected range"; valid=false; refs: 1f4cdf78a99c4dbe9b5b83b14f8cbc33
- **35.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:704; reason="extraction unavailable or outside expected range"; valid=false; refs: 18c7885cccaa43f79fcb8a4a6ec89963
- **35.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:704; reward=0.0; refs: afd2bc547ac845cb8db8a7e987c8ec1f
- **35.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:704; reward=0.0; refs: ca37530079e6471f9a864d907f7b4281
- **35.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:704; reward=0.0; refs: 6050947c06944fb49007de0680b7c8b9
- **35.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:708; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 35.6s; refs: 69bd96b5d94e4c478eb3c7bd8685df51, 8cc4de1e6471458fb29b359397eeed98
- **35.40s | G6** Action trial completed: 88f12d638a5747a3b1f7968c56449c6b; obs=gga-1:blarglike:708; refs: 22d3d29c44e84d2aa4283ca1c9d1ef7d
- **35.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:708; reason="extraction unavailable or outside expected range"; valid=false; refs: 119615d40cd44ee8959390aa5ad6811e
- **35.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:708; reason="extraction unavailable or outside expected range"; valid=false; refs: 1e793c95efd74ec6b98ff97b686fca27
- **35.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:708; reason="extraction unavailable or outside expected range"; valid=false; refs: 7c7105a9393c488b8e186e3d819e5fa8
- **35.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:708; reward=0.0; refs: 25693876b0b94659a6cd2b1df59ef3e6
- **35.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:708; reward=0.0; refs: 4678b43bb00044d4ab4c3a6c2f93741e
- **35.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:708; reward=0.0; refs: b65aa9ae7fc0489c83a15cf3dc483d7b
- **35.68s | G1/G3** Objective refined: {'primary': {'text': 'Gather nutrients and batteries, then reach the stairs down before battery runs out.', 'source': 'documented', 'evidence': {'kind': 'public_instruction', 'refe; obs=gga-1:blarglike:160; reason="Initial state: limited battery and a constrained dungeon layout make efficient navigation the immediate priority."; refs: 5ec6d0d5e9b84a559ae1128a4e61048b
- **35.68s | G1** Objective validated: Gather nutrients and batteries, then reach the stairs down before battery runs out.; obs=gga-1:blarglike:160; refs: c43e9c8d9a7247fa91ffdc7738d15e97
- **35.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:712; reason="extraction unavailable or outside expected range"; valid=false; refs: d83373ad0f154ad3bade900d60023573
- **35.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:712; reason="extraction unavailable or outside expected range"; valid=false; refs: 29eeaef62e994f9e96ee21b6a2ddba7d
- **35.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:712; reason="extraction unavailable or outside expected range"; valid=false; refs: 7db82d48f3bb4180901aa96baf9159b2
- **35.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:712; reward=0.0; refs: ee15a6935f1b4b57a8c63e03d569cddf
- **35.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:712; reward=0.0; refs: 20fe391bdb0947d89348c06191605924
- **35.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:712; reward=0.0; refs: ffc2a0c861be431581aaa935c216e1f7
- **35.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:716; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 36.4s; refs: 535cd47bd714417bb76c92dbcce08641, 473936c7902844d2ba7e35e3d4e5d2dc
- **35.80s | G6** Action trial completed: d46dfbcab0684fe491b41e78c31904f9; obs=gga-1:blarglike:716; refs: 05476313939c459eb11eed77cc6e41b1
- **36.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:716; reason="extraction unavailable or outside expected range"; valid=false; refs: 60d2aac6f2314b6d93e9059467d205e6
- **36.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:716; reason="extraction unavailable or outside expected range"; valid=false; refs: 252f5a25ec424999987101590428e179
- **36.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:716; reason="extraction unavailable or outside expected range"; valid=false; refs: 36d31e0d9967479bbc9dee3d6b75539e
- **36.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:716; reward=0.0; refs: 9ab347e1e6f5465ebd19932007d83c9e
- **36.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:716; reward=0.0; refs: 3d448062a0bc47bc9609534a74716b24
- **36.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:716; reward=0.0; refs: e0951cbb3b894033bbb577db5301a80f
- **36.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:720; reason="extraction unavailable or outside expected range"; valid=false; refs: 1adfc59f01f244dea49d71b01f9f4dfe
- **36.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:720; reason="extraction unavailable or outside expected range"; valid=false; refs: 6139f12a59bf4377a58efe48a202261c
- **36.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:720; reason="extraction unavailable or outside expected range"; valid=false; refs: aeeff607cb4046748a2758b84f6d61b8
- **36.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:720; reward=0.0; refs: 5ddec46c18974b9da5aa0cb22d5fb1e0
- **36.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:720; reward=0.0; refs: 96fba4a60d164556852f3a4b8a1536d2
- **36.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:720; reward=0.0; refs: edddb48d25ff4c7584c8021c98a58aad
- **36.20s | G6** Action trial completed: fccc588beb8a4f148d7d1595b9dbf8c7; obs=gga-1:blarglike:724; refs: c878dec52dbe469eb1d9a7ab0cf6ba69
- **36.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:724; reason="extraction unavailable or outside expected range"; valid=false; refs: c9773270ed164e6a92890c6edb7953e5
- **36.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:724; reason="extraction unavailable or outside expected range"; valid=false; refs: 5d4bbb8ff5cf45e5a89c23d111aa1491
- **36.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:724; reason="extraction unavailable or outside expected range"; valid=false; refs: 2b244ce8e6ed449b8671e88ee0d6a6d2
- **36.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:724; reward=0.0; refs: abeaf668e92a45a1b898c63e600254b7
- **36.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:724; reward=0.0; refs: 66f8df3834b5431da6031d7e1df3e0c7
- **36.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:724; reward=0.0; refs: 8c2094628f67464d9c89f2e8915047ea
- **36.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:728; reason="extraction unavailable or outside expected range"; valid=false; refs: 2054cdeda8754a7c88235d74889b4556
- **36.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:728; reason="extraction unavailable or outside expected range"; valid=false; refs: 8ca670c41956459592c30556c2efdecf
- **36.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:728; reason="extraction unavailable or outside expected range"; valid=false; refs: 70550e4f249740c2ab23e79323e6c415
- **36.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:728; reward=0.0; refs: c147a000f4ae4c1e953ec080f6998825
- **36.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:728; reward=0.0; refs: e5b86564ae2041a49c02714752ef5fe5
- **36.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:728; reward=0.0; refs: 2146617af29044ca99c3283e983c4f31
- **36.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:732; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 37.2s; refs: e0d98186e15f4597a8fb83c89192b078, a4506b2e964a4985aa4cba8c4f7c20b5
- **36.60s | G6** Action trial completed: ebb2dcec8c2d44d48e36d46bad7fdebf; obs=gga-1:blarglike:732; refs: 87cff7f9fd384dc38bc2934326281841
- **36.79s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:556; changed_cpu_decision=true; visual=unclear; repeated 3 times through 37.589004253037274s; refs: f50f2a19ff5f4906bbb170d34977aa07, f585343fa28a45e49d528ec6fac0f530
- **36.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:732; reason="extraction unavailable or outside expected range"; valid=false; refs: 1cab3ec180494dd3aecd7bbe04deab96
- **36.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:732; reason="extraction unavailable or outside expected range"; valid=false; refs: 81180001d90c40e69b0e364a01a2455e
- **36.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:732; reason="extraction unavailable or outside expected range"; valid=false; refs: c63e50e8468f427bb4a0578e03a9d285
- **36.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:732; reward=0.0; refs: 1863cdd030ed4f379dac521082f0ea70
- **36.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:732; reward=0.0; refs: 3cc73a605b4140a381c339c0990eeb75
- **36.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:732; reward=0.0; refs: 04d26c4130214c7f998cb6631563bb3b
- **37.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:736; reason="extraction unavailable or outside expected range"; valid=false; refs: 32ab10801e1b477e9318913563e3b615
- **37.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:736; reason="extraction unavailable or outside expected range"; valid=false; refs: 7bd242b376fd4cd1b48be11073a7b8be
- **37.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:736; reason="extraction unavailable or outside expected range"; valid=false; refs: 5d59bb3035ac499ba52c0aca8fc129ce
- **37.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:736; reward=0.0; refs: 1c76cbacc71c4b328f319e155188a65e
- **37.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:736; reward=0.0; refs: d827ab6f340e4deebb77990e0cbce3f0
- **37.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:736; reward=0.0; refs: 97c27d6828724ffd932bf9c0ba806ef9
- **37.00s | G6** Action trial completed: 79f982ee4bdf49129c7a28eda7a8ab66; obs=gga-1:blarglike:740; refs: dd54e5b14ed84d33b4fcb1933dbeb029
- **37.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:740; reason="extraction unavailable or outside expected range"; valid=false; refs: f92d396beed64ec6980408fedf01d49b
- **37.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:740; reason="extraction unavailable or outside expected range"; valid=false; refs: 3178b34f34cd4d8e894aea0571696e21
- **37.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:740; reason="extraction unavailable or outside expected range"; valid=false; refs: 130546ff60204fcd8a890b3873dfc55d
- **37.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:740; reward=0.0; refs: 43c79da4d34d4b3980c152e5c250a6c5
- **37.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:740; reward=0.0; refs: b0dc1b6c8cb14ca194a658a4f3154792
- **37.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:740; reward=0.0; refs: dae639899cf04758bc5ee350ac0f5b3f
- **37.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:744; reason="extraction unavailable or outside expected range"; valid=false; refs: 45032edc22a7469eaffb627ca3140065
- **37.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:744; reason="extraction unavailable or outside expected range"; valid=false; refs: bca3a4e1863a439493e3445eee31f97b
- **37.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:744; reason="extraction unavailable or outside expected range"; valid=false; refs: 50191dfd84814a3ab4e5d863ec3cf666
- **37.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:744; reward=0.0; refs: 47962572258f40c5ad5fe60ef9758b19
- **37.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:744; reward=0.0; refs: b751993ad3ae4fee99f79f69b1e2a627
- **37.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:744; reward=0.0; refs: ef8e6608fcca48a0b7decaba17c60839
- **37.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:748; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 6 times through 38.4s; refs: 51f6c1aa37a049ab883d5c214b6eeef6, 18a8adc851674a44b6b9722c91c03a49
- **37.40s | G6** Action trial completed: 9507c02d6c5345578885c27a2fb8a202; obs=gga-1:blarglike:748; refs: 33ffd09d514148b8ba34d23c02d3bb4d
- **37.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:748; reason="extraction unavailable or outside expected range"; valid=false; refs: 99ea609f8b7d424699add95811907aa8
- **37.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:748; reason="extraction unavailable or outside expected range"; valid=false; refs: 96ec3ff8e20642d49006651097962d16
- **37.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:748; reason="extraction unavailable or outside expected range"; valid=false; refs: 9f719eabd59d4d299b998597cd2ed9df
- **37.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:748; reward=0.0; refs: bdbac4210c714bb89416ad4f4cb7e16a
- **37.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:748; reward=0.0; refs: ce1f4a1a18ce432fad5eadc85f201644
- **37.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:748; reward=0.0; refs: bb51d75074b64fbb9ca963a99f2c3f1d
- **37.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:752; reason="extraction unavailable or outside expected range"; valid=false; refs: 358a26001a4b49d58e5766c45e9782db
- **37.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:752; reason="extraction unavailable or outside expected range"; valid=false; refs: 83f41f9645394e6792e4aa21f3641f65
- **37.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:752; reason="extraction unavailable or outside expected range"; valid=false; refs: b3d6d5d8fa06408c84a4b2013a972ae8
- **37.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:752; reward=0.0; refs: 95845c10ecb841139f085ea47cf0ccfb
- **37.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:752; reward=0.0; refs: 0435a872e703455994062472db275133
- **37.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:752; reward=0.0; refs: 6b35293b5fb9452b8678a2d34524269d
- **37.80s | G6** Action trial completed: 487704fa32724ff6abb4b1c9cb18c3a1; obs=gga-1:blarglike:756; refs: b49b31ecf14743aea65579cbf3bb5f84
- **38.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:756; reason="extraction unavailable or outside expected range"; valid=false; refs: 89b5a19a1ae6409f89dffbef27b84e17
- **38.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:756; reason="extraction unavailable or outside expected range"; valid=false; refs: 62e849608fad4241abfad0e3654d43b6
- **38.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:756; reason="extraction unavailable or outside expected range"; valid=false; refs: 72b22d1d13eb41aa900d70d29af3fd99
- **38.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:756; reward=0.0; refs: aea27ee699504771a6677b4a7b5908ee
- **38.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:756; reward=0.0; refs: 48dc520fef3745d3b9cf2947268d8c43
- **38.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:756; reward=0.0; refs: a5456decedf04a63a822746adfa389eb
- **38.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:760; reason="extraction unavailable or outside expected range"; valid=false; refs: 7b315038e5774f2bb6cceda7a8df683c
- **38.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:760; reason="extraction unavailable or outside expected range"; valid=false; refs: 1ede6416557f4bec9d55b0291758c82b
- **38.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:760; reason="extraction unavailable or outside expected range"; valid=false; refs: eb58914743074f7e8b2899bd6f4e0e26
- **38.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:760; reward=0.0; refs: 5909b45aeed44af187e15e9542871b72
- **38.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:760; reward=0.0; refs: 2fa4ee19ec9946e684b2dc2ddea2e781
- **38.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:760; reward=0.0; refs: b622b36f540c467788c4c7364f7e4ce5
- **38.20s | G6** Action trial completed: 17e4912a229a458c8d08f1dd5272ab85; obs=gga-1:blarglike:764; refs: 7c3bc0df34af4abba8bb830c95e4a0d2
- **38.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:764; reason="extraction unavailable or outside expected range"; valid=false; refs: 0d145fb5e4d04755b56f7c0f8321fb4e
- **38.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:764; reason="extraction unavailable or outside expected range"; valid=false; refs: a587c758c3b542ab832d5fa9ec57e41c
- **38.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:764; reason="extraction unavailable or outside expected range"; valid=false; refs: aa9444e7721a447e86f2a0d9887a52bb
- **38.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:764; reward=0.0; refs: 499eb003c0fd4183a0a141db9eb2a7f8
- **38.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:764; reward=0.0; refs: 9c050b33730f47c3bbe49fca65113cd6
- **38.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:764; reward=0.0; refs: e45beb8b0f424f30bcb3a28af5b7fbbc
- **38.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:768; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 88b3d6e0d53f4997bc0705ca862b148e
- **38.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:768; reason="extraction unavailable or outside expected range"; valid=false; refs: 933407e2356d44e286b0235e769592b4
- **38.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:768; reason="extraction unavailable or outside expected range"; valid=false; refs: 755e5587ece9495e97aa26a217eb7267
- **38.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:768; reason="extraction unavailable or outside expected range"; valid=false; refs: eb8efa509412438aa022e33a24fdd781
- **38.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:768; reward=0.0; refs: 025971af06464a7086c6bfca482cd856
- **38.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:768; reward=0.0; refs: 56556786df4c4a378a660383421c5005
- **38.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:768; reward=0.0; refs: f71963b001d545ecbe4a57277833babc
- **38.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:772; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 9 times through 40.2s; refs: 3ff100ad4d1d4815a99c463bf3b37e7b, 8496e658f1824af3acfac99fd2f5084e
- **38.60s | G6** Action trial completed: 1fc64f4460fd478eb053a7a40b59bc4c; obs=gga-1:blarglike:772; refs: c0e6b7354fd04920badbe5bc0da35b77
- **38.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:772; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 455f1bf9bbe04630b726a4a3bd093214
- **38.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:772; reason="extraction unavailable or outside expected range"; valid=false; refs: 1327024b1762419d846a4f67c6109786
- **38.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:772; reason="extraction unavailable or outside expected range"; valid=false; refs: 1f77a11670db4c9f8d9d887ce3efbb45
- **38.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:772; reason="extraction unavailable or outside expected range"; valid=false; refs: bdcb0090f43049e095db2c0637b139e6
- **38.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:772; reward=0.0; refs: bec7cb52151b4c46bcc0adfb64e49037
- **38.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:772; reward=0.0; refs: 42210851ec4b471ba6ff35881a6f0a87
- **38.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:772; reward=0.0; refs: a85cdbdfe0a949eabdf8f67e5a13b54a
- **39.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:776; reason="extraction unavailable or outside expected range"; valid=false; refs: 76da291faaed4b648b49a0fc034660a7
- **39.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:776; reason="extraction unavailable or outside expected range"; valid=false; refs: 38c26a925feb4ba1b5d753c908ddfcf8
- **39.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:776; reason="extraction unavailable or outside expected range"; valid=false; refs: ac8d6278daab4eefbd0bbc5f92602911
- **39.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:776; reward=0.0; refs: 1eaa70ecfc43441b8ee86e7a8b5d88de
- **39.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:776; reward=0.0; refs: f069c538781d4e16a963f2f86a855acb
- **39.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:776; reward=0.0; refs: b6cb636410d84fbbb14d2af565a1897a
- **39.00s | G6** Action trial completed: 88d7b706c50845e6b844ca90f93d1f74; obs=gga-1:blarglike:780; refs: e4a7a0e799de4b3d840b853776d65d7c
- **39.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:780; reason="extraction unavailable or outside expected range"; valid=false; refs: 4dd2c43b89b44ef2bed09d62d179993c
- **39.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:780; reason="extraction unavailable or outside expected range"; valid=false; refs: d85239c357f54e64945358fd545e39fa
- **39.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:780; reason="extraction unavailable or outside expected range"; valid=false; refs: 42762e3d5d544b3398610685daf5e2a4
- **39.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:780; reward=0.0; refs: 5fcf0cbfd35b4e5da74ec78b9c502084
- **39.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:780; reward=0.0; refs: dadf2ea854fa41d796eaba6cb0670a6c
- **39.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:780; reward=0.0; refs: 841ed2535cbc4c1abc03cdd146994140
- **39.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:784; reason="extraction unavailable or outside expected range"; valid=false; refs: f0d32639fe074614bcfb20b602a5a276
- **39.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:784; reason="extraction unavailable or outside expected range"; valid=false; refs: a3aace0e41ec43a091016db08aaba4c9
- **39.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:784; reason="extraction unavailable or outside expected range"; valid=false; refs: b4643f83b8a84537a02a027b4b73a654
- **39.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:784; reward=0.0; refs: 2ee28cee6c43438897a68491be6acd65
- **39.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:784; reward=0.0; refs: cddbbee137a64061815adf6e9c4571ea
- **39.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:784; reward=0.0; refs: 575b42da54714fa2996c70c3dd806871
- **39.40s | G6** Action trial completed: 822cb9c570674ab8a34254a49d64eb60; obs=gga-1:blarglike:788; refs: ff1609c3fdeb4160a56190bdb07bd04c
- **39.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:788; reason="extraction unavailable or outside expected range"; valid=false; refs: 2b4e27ae1e1c4311ab2b0bd2fdbda09b
- **39.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:788; reason="extraction unavailable or outside expected range"; valid=false; refs: 8159c135a2d14c65b631acce40449085
- **39.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:788; reason="extraction unavailable or outside expected range"; valid=false; refs: 6a73d87b3186434184c7fa3a524932a2
- **39.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:788; reward=0.0; refs: 32ebd6f1c39b42f0a87a4245112d2e84
- **39.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:788; reward=0.0; refs: 096095df04d04d7c92bcacd498945a80
- **39.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:788; reward=0.0; refs: 3f007a2044dc4b48a0d038f75345edae
- **39.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:792; reason="extraction unavailable or outside expected range"; valid=false; refs: 19118745deb34a4a94611566235b7e7b
- **39.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:792; reason="extraction unavailable or outside expected range"; valid=false; refs: cb44e18bc5df4ee1bf66bd9c0a7a07b8
- **39.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:792; reason="extraction unavailable or outside expected range"; valid=false; refs: 87d3b063a9d149ec84f056650409104e
- **39.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:792; reward=0.0; refs: faeec242219d41489fd89f4b43a21ee7
- **39.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:792; reward=0.0; refs: a2f4abdbda0a4ebba2fbf5fdf046edc5
- **39.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:792; reward=0.0; refs: 80c01a8bf87044acad56afa40bd15d7f
- **39.80s | G6** Action trial completed: 2efe3ab86cc54b2d996441b0a689408e; obs=gga-1:blarglike:796; refs: 4fbc68e970444af0a0191bb614d2e0b7
- **40.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:796; reason="extraction unavailable or outside expected range"; valid=false; refs: 0b636dd0fb7c412198363f104b061a2b
- **40.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:796; reason="extraction unavailable or outside expected range"; valid=false; refs: 4ced901bc36e4af69b0fbbb7be13fceb
- **40.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:796; reason="extraction unavailable or outside expected range"; valid=false; refs: 3a05507907fe4f7393fd5f3d00447c96
- **40.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:796; reward=0.0; refs: 9a55370669d342d0ae4772ac74af5546
- **40.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:796; reward=0.0; refs: f5963e61c1b94fa58c84a193c06a8293
- **40.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:796; reward=0.0; refs: d92566d201ee4b289ae164495beb0e4a
- **40.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:800; repeated 2 times through 41.6s; refs: 1c4e586c67144b4397d172b052e4e3b9, a14a8c3c1f8042aba25234a06e0b83b1
- **40.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:800; reason="extraction unavailable or outside expected range"; valid=false; refs: 44f206235d154bbfa4de03c2ab3e8dee
- **40.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:800; reason="extraction unavailable or outside expected range"; valid=false; refs: 7fbfbe96167641db82f01a30baf0674e
- **40.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:800; reason="extraction unavailable or outside expected range"; valid=false; refs: d8cae3fac41d45cf9118e8a242bb7404
- **40.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:800; reward=0.0; refs: 30a1285f5a904138864393f1a0c9d09d
- **40.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:800; reward=0.0; refs: 90549c1c1b934206bcad043192d0686e
- **40.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:800; reward=0.0; refs: 318a8cb862a84c538b6799e91bb3174d
- **40.20s | G6** Action trial ended: f69114a0aa414e719aba9a689811b3f7; obs=gga-1:blarglike:804; refs: 3e9bfcde1df44f9c8a3067b6d6b64a01
- **40.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:804; reason="extraction unavailable or outside expected range"; valid=false; refs: 9de1195f6cee471a990c0b65993aee4e
- **40.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:804; reason="extraction unavailable or outside expected range"; valid=false; refs: cc2db42bd6734104b21c60ba938a14c4
- **40.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:804; reason="extraction unavailable or outside expected range"; valid=false; refs: d3589ca558be4e7d96ec922c06e64c3d
- **40.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:804; reward=0.0; refs: ba0233abbc974313a44d9e633e366c46
- **40.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:804; reward=0.0; refs: 43ce6043dc914d6ca8bee6a6ddea1f5e
- **40.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:804; reward=0.0; refs: 1a071ecc4432401dba70cc2dc2903ea3
- **40.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:808; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: d6cbced88123464ca56f7be88c253962
- **40.40s | G6** Action trial ended: eb4ec1cacbb84fd797e80d71e007b689; obs=gga-1:blarglike:808; refs: 2fca17008186484ba738bdb85652ae94
- **40.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:808; reason="extraction unavailable or outside expected range"; valid=false; refs: 8a4dedcff35d44f79db8fe9fbd3dbb2b
- **40.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:808; reason="extraction unavailable or outside expected range"; valid=false; refs: 64760f8aeccc4d3c911cf6386c329b90
- **40.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:808; reason="extraction unavailable or outside expected range"; valid=false; refs: 587d3cef995740c9bfa46b1ef8051b4f
- **40.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:808; reward=0.0; refs: 924f42472c484c219701530871fe3237
- **40.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:808; reward=0.0; refs: 02c99c0483894d27a3cc8da4e8230920
- **40.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:808; reward=0.0; refs: fcc3415333c741f98db64f2217378856
- **40.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:812; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 168bad9a9d30478dabce2ac5a77a4aa8
- **40.60s | G6** Action trial ended: 3aa88eb4ef5141d58ff0531d42aea76e; obs=gga-1:blarglike:812; refs: a90c671b82174d51b8c1b5af69d499ba
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 832b6947f49845828ea73d42c03977ad
- **40.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:812; reason="extraction unavailable or outside expected range"; valid=false; refs: 9d2c8136a71a4b189b88e2b323956f21
- **40.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:812; reason="extraction unavailable or outside expected range"; valid=false; refs: d3f4b8aebe4b4f15a433845e652c1a6e
- **40.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:812; reason="extraction unavailable or outside expected range"; valid=false; refs: dc1389b3082c489ab27075a3a6c85ef2
- **40.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:812; reward=0.0; refs: 4898c32ba18c420a8cc1279a3a8501cc
- **40.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:812; reward=0.0; refs: 95d7eb0df17542c5814796d04e018eb7
- **40.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:812; reward=0.0; refs: 3efc123b0d3240f09f160c0014a4fe20
- **40.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:816; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 2e0c1d071091406faa5c0c1ba7b89768
- **40.80s | G6** Action trial ended: f7a35a526f444621ad8f62a3cc27c135; obs=gga-1:blarglike:816; refs: b1b4fab1be2f47bfa043c7c178c9dd8e
- **41.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:816; reason="extraction unavailable or outside expected range"; valid=false; refs: 71b3edb3e75e4e5a86218e1bb80231ef
- **41.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:816; reason="extraction unavailable or outside expected range"; valid=false; refs: 8d32626688934593a0616cb7b87094c2
- **41.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:816; reason="extraction unavailable or outside expected range"; valid=false; refs: 9b053e2fb0ec427184782c1a68c56f8f
- **41.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:816; reward=0.0; refs: 759509b9bea44fdba2a575814fe430cd
- **41.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:816; reward=0.0; refs: b90e6fa287d24dee9029ecc48f0841c4
- **41.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:816; reward=0.0; refs: 0f91e5d15f26418d9657ff4a279ac5c1
- **41.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:820; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 5f07335deafe4e91ab507610512fa50d
- **41.00s | G6** Action trial ended: a0618fab57144c3889b286543d18a8e7; obs=gga-1:blarglike:820; refs: d61e1621b1704938b05824909cdcc473
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 486b65adfc224e63a3e273adb8624d96
- **41.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:820; reason="extraction unavailable or outside expected range"; valid=false; refs: 94090d2ce33947abac5740f5ef02a9b9
- **41.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:820; reason="extraction unavailable or outside expected range"; valid=false; refs: 1ed209de7aed48abbe01fa4968cdf789
- **41.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:820; reason="extraction unavailable or outside expected range"; valid=false; refs: 3674015d0e044078aa697bf7b7e8710e
- **41.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:820; reward=0.0; refs: e18ac42a61324c309395e8fff5c48971
- **41.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:820; reward=0.0; refs: 4841f6bdc4fc4ad18b69e86201d20559
- **41.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:820; reward=0.0; refs: bdb1cd210f464f238f33d4eb8df75f3a
- **41.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:824; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: a531f97ca4d0405fbc021b04cbc33862
- **41.20s | G6** Action trial ended: 49f3301b27884a29be0b3dec4b44a2c9; obs=gga-1:blarglike:824; refs: 65cb07d26ffe47ccbbb8b531530e40ad
- **41.30s | G3** Tactical recommendation selected; obs=gga-1:blarglike:628; changed_cpu_decision=false; visual=unclear; repeated 11 times through 45.91339699900709s; refs: 471a655c48fc437b82f0a7262d561889, c8c32051e6934e9e853d377668eb5c4a
- **41.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:824; reason="extraction unavailable or outside expected range"; valid=false; refs: 3f007379edab4dcebd1319bf6f1e44a7
- **41.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:824; reason="extraction unavailable or outside expected range"; valid=false; refs: 66309b39e533487cb04d782b323f48c8
- **41.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:824; reason="extraction unavailable or outside expected range"; valid=false; refs: a8b2822f6e584ffcb97fb72f9f3e622a
- **41.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:824; reward=0.0; refs: 79aadf10f17640a1a92b7668e1468ea0
- **41.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:824; reward=0.0; refs: b13eb30b63b840f99bf2e6fa84d89498
- **41.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:824; reward=0.0; refs: 09b30a0e5b7e4239adc7488ba5691a22
- **41.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:828; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 429f21e70019475db459ed921f2a611a
- **41.40s | G6** Action trial ended: 5062677696d546579c37c4c343daf32f; obs=gga-1:blarglike:828; refs: 802500d1fd814145a1cb59e6f35369d5
- **41.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:828; reason="extraction unavailable or outside expected range"; valid=false; refs: f3ed5980730943bdb46e1278513f3223
- **41.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:828; reason="extraction unavailable or outside expected range"; valid=false; refs: a2fe2f9189aa4989a9678c29c13f8edf
- **41.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:828; reason="extraction unavailable or outside expected range"; valid=false; refs: 2e80545c3b3b42a390af703f4fe8b090
- **41.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:828; reward=0.0; refs: 69a48684a49c498d9898df39e9b183f2
- **41.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:828; reward=0.0; refs: e3cd0e57fce34b548d69e187961bde49
- **41.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:828; reward=0.0; refs: 741266e70e1d41af99eef12985308f79
- **41.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:832; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 64de7b5d72384c26b98b1cdfaf45e035
- **41.60s | G6** Action trial ended: 8310b3d681d147adac9f92eb0e4567c7; obs=gga-1:blarglike:832; refs: c42a002bbf1e404f95f6311cab05a264
- **41.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:832; reason="extraction unavailable or outside expected range"; valid=false; refs: 7a82c0c9952240d199f2c307a976a41e
- **41.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:832; reason="extraction unavailable or outside expected range"; valid=false; refs: f4b0930c36714e9d8a68c87303de7dcd
- **41.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:832; reason="extraction unavailable or outside expected range"; valid=false; refs: 8c7158d8987049c28491494b2af21aab
- **41.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:832; reward=0.0; refs: af213e929b914d35bf0b81cb96e9b017
- **41.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:832; reward=0.0; refs: 4855e8cb47fa4a0db0ea8fe2a2a1d3ba
- **41.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:832; reward=0.0; refs: 8aa40e53c2bf4e46bb431baa19ab8dbd
- **41.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:836; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 817dc286478f4402847834b674d9cc30
- **41.80s | G6** Action trial ended: 39cdfebe5fb042c1a8f2d21f72b44f80; obs=gga-1:blarglike:836; refs: df6b7d48cf4c4fcb80bb17e8ebaee027
- **42.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:836; reason="extraction unavailable or outside expected range"; valid=false; refs: 173b44e9fd3f4c5096f6473e7477eb47
- **42.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:836; reason="extraction unavailable or outside expected range"; valid=false; refs: e4ce536a329b491985c15b7f5c7c4782
- **42.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:836; reason="extraction unavailable or outside expected range"; valid=false; refs: 7fd02b5359574b8db0e3fa4447384923
- **42.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:836; reward=0.0; refs: 13007e16119d44658d43750492852f68
- **42.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:836; reward=0.0; refs: c64fd93d5d5d49c4ae7c5e1efa34b38c
- **42.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:836; reward=0.0; refs: e4511ef6ab7547f2adc00f677ec3dbc5
- **42.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:840; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 9bf42587a94a47c3b7f857b5223ce89f
- **42.00s | G6** Action trial ended: dcbace4031224f32957d79b84f891744; obs=gga-1:blarglike:840; refs: 03027249f31340119655f5aad412fff6
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e6632a347f234048a121c01d7bc9b5b0
- **42.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:840; reason="extraction unavailable or outside expected range"; valid=false; refs: 8edef9991cd744f4a32c928dbaf7122e
- **42.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:840; reason="extraction unavailable or outside expected range"; valid=false; refs: bdf0e520a4e8493a8ec3d3baaa54b30e
- **42.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:840; reason="extraction unavailable or outside expected range"; valid=false; refs: 77f28bdf55c44b6f890fb7c2d2b58b4e
- **42.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:840; reward=0.0; refs: fad3d6e2d7c14607bbdfe6f9bbb90c5f
- **42.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:840; reward=0.0; refs: f41660ee9e654ad586a52aa411f3a908
- **42.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:840; reward=0.0; refs: ec053c9c0411408186742d047735d7e3
- **42.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:844; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: a9d8a51e770a4b1da3d4b596c6a2602f
- **42.20s | G6** Action trial ended: ff94287a35294c328f2ff959f67af340; obs=gga-1:blarglike:844; refs: c9dd9679896e40b9b9c12bd4aa7579a4
- **42.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:844; reason="extraction unavailable or outside expected range"; valid=false; refs: ba8da0c2cb724b0497e96398ec795975
- **42.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:844; reason="extraction unavailable or outside expected range"; valid=false; refs: cbaf3fd16775473686eb24387739af72
- **42.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:844; reason="extraction unavailable or outside expected range"; valid=false; refs: 5addbb52077545b2804280a02c25ab0d
- **42.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:844; reward=0.0; refs: 4ea2bcca3b5a45979f69a89bfffc59c0
- **42.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:844; reward=0.0; refs: a425b8deaeec45d8bc3f11be9758534b
- **42.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:844; reward=0.0; refs: 2d405260d8f041eb8bed73d07ce9615d
- **42.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:848; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 42.6s; refs: eea05944cafb49348bcc3b1a32ce889f, 577d90e7763d4298be215d114bb3727b
- **42.40s | G6** Action trial ended: 991a8da959844275bdea7c6e58b0f26b; obs=gga-1:blarglike:848; refs: 7faf3149f963442e84dfea45918ba7a9
- **42.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:848; reason="extraction unavailable or outside expected range"; valid=false; refs: 2d2d33b0efcb45679d8b2cce70df32bf
- **42.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:848; reason="extraction unavailable or outside expected range"; valid=false; refs: e5d5868230c1473eb4a726ad55a16fa6
- **42.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:848; reason="extraction unavailable or outside expected range"; valid=false; refs: 17a191b3037443d8a5018630541f5865
- **42.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:848; reward=0.0; refs: 495fd95f055241a299b6a6c59947cfd3
- **42.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:848; reward=0.0; refs: 0c79baffb4f141ac820c14a2b21e207d
- **42.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:848; reward=0.0; refs: 8563aca6f7664504af85467853ff4db3
- **42.60s | G6** Action trial ended: d1835db6b7cb418eb16d38b2839c7ad0; obs=gga-1:blarglike:852; refs: d8b363e9e68b4df1bba727707a593b75
- **42.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:852; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 6d6d36213e3c46508a2ce59961c8ab73
- **42.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:852; reason="extraction unavailable or outside expected range"; valid=false; refs: 35a1817145ed4111b75ca756148c6341
- **42.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:852; reason="extraction unavailable or outside expected range"; valid=false; refs: 4272f72dd81b416dad16c983a58fb32b
- **42.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:852; reason="extraction unavailable or outside expected range"; valid=false; refs: 08ae8d5e755b4d8396adc520b70744ca
- **42.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:852; reward=0.0; refs: c35a2d3d882c4cf18ce86e5221685811
- **42.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:852; reward=0.0; refs: f09c6d5906684ae091cce7e75e4f3a6a
- **42.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:852; reward=0.0; refs: 21f0098a5d7b492a9858bb8f75c0501b
- **42.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:856; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 999b7391f00540a485881ab18ab68da0
- **42.80s | G6** Action trial ended: c73a7773da494840a020059b35f598fd; obs=gga-1:blarglike:856; refs: c349c2ca47a644bb87e641a7e673029d
- **43.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:856; reason="extraction unavailable or outside expected range"; valid=false; refs: f2d2f3751d6f40038851282d363740f5
- **43.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:856; reason="extraction unavailable or outside expected range"; valid=false; refs: 070f65ecbf514463b9347e93e228da25
- **43.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:856; reason="extraction unavailable or outside expected range"; valid=false; refs: 14febef0874c4725a39acceb620dae61
- **43.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:856; reward=0.0; refs: e0addb6a82574bf69888eb448281417e
- **43.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:856; reward=0.0; refs: 5d16c5a6dab94ee99077bc29c3d3e8bb
- **43.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:856; reward=0.0; refs: aa7c11f85e9f4973a06c5a5044cb7b74
- **43.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:860; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 93b4090d8fe6410284f489f0841f39c6
- **43.00s | G6** Action trial ended: 3a3db41ed5174fc092cf767e60b8ef52; obs=gga-1:blarglike:860; refs: de5dfcd8f55e49c09ea348dc6e128dda
- **43.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:860; reason="extraction unavailable or outside expected range"; valid=false; refs: ff57f8c2e2d141c48fd1906ca3fd3c01
- **43.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:860; reason="extraction unavailable or outside expected range"; valid=false; refs: 58a74a858e474469875a0c2780d89008
- **43.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:860; reason="extraction unavailable or outside expected range"; valid=false; refs: 36c9521c4df64ba5a72735b8dfd8c775
- **43.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:860; reward=0.0; refs: 9fc1c2afedb14d878dfce5fbc69ba1e1
- **43.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:860; reward=0.0; refs: e0e432b32b0443899d0d9789a5c7389f
- **43.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:860; reward=0.0; refs: 6f84f77c16aa442298cacf66fc31db76
- **43.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:864; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: d06b207d375649e0a7a900d1d7025706
- **43.20s | G6** Action trial ended: 349fc8bd23554b8e8f2d6363c64829a3; obs=gga-1:blarglike:864; refs: 40748a16e9094ab58a7cb5217322f041
- **43.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:864; state="success"; refs: d190c2945e7c4e4d807103c53894eb65
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:864; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 93d9b8691ece4ef097c34e01d7b072ee
- **43.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: cb71c129b5c74bbca4b3e2dc20422144
- **43.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:868; reason="lifecycle_epoch_or_applicability_changed"; refs: d0175a6669eb4b81b3d2b5f0fd48df1d
- **43.40s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:868; reason="lifecycle_epoch_or_applicability_changed"; refs: aeedfdf0ff7746c0be2cd2c65df77208
- **43.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:868; reason="lifecycle_epoch_or_applicability_changed"; refs: 6c4dc49879a240fa92eacaac06cef66a
- **43.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:868; reason="lifecycle_state_not_applicable:success"; refs: 39123ce93b9f42bf9a66c38ab1707f2b
- **43.40s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:868; reason="lifecycle_state_not_applicable:success"; refs: 1b5eec8425c44f0db32e278079c58b5a
- **43.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:868; reason="lifecycle_state_not_applicable:success"; refs: 9888d57feefe4926ae3a7dea1a39746b
- **43.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:868; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 43.6s; refs: e18fcbb3568548f58033454382589746, 53048400b0b345628f493adbd402492e
- **43.40s | G6** Action trial ended: fb4d6d91ac9a4600b0f9773e939eb830; obs=gga-1:blarglike:868; refs: c09aeb6ab22247d793afad8705c97fcc
- **43.40s | G2** Lifecycle success; obs=gga-1:blarglike:868; state="success"; refs: c297810761854c3ab40a90046b50b3fa
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:868; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 44.2s; refs: e8067a12ec6d4e5f804bb20e7d21b600, 8df56802663f46f696e113c310d781cb
- **43.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:868; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4cec15c9c9e64f2d922d91a0e1941378
- **43.60s | G6** Action trial ended: 2d23710656f54f62bfc86455e22184ba; obs=gga-1:blarglike:872; refs: 64d50c857b3f4ac4a5c561868e5555b9
- **43.60s | G2** Lifecycle success; obs=gga-1:blarglike:872; state="success"; refs: a5697a6053e146edb4d6fe40ac72476e
- **43.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:876; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 1dd3c9045533418cb077bddac076bb0e
- **43.80s | G6** Action trial ended: 3be2f6c3ce374a5d8cf66113d56613de; obs=gga-1:blarglike:876; refs: c7328dc4a2214fe4b62d39c503bd50e5
- **43.80s | G2** Lifecycle success; obs=gga-1:blarglike:876; state="success"; repeated 3 times through 44.2s; refs: f62d84bdd3d043d8b2aecef1f77ac6f9, a87f717af3854f29a168cf9581440822
- **44.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:880; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: aa490c2e77b04125993945c2d7931f62
- **44.00s | G6** Action trial ended: 09b638e7064443748ee9481dabdcb1aa; obs=gga-1:blarglike:880; refs: 096d306017c04d7abd26e08b00b65338
- **44.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:884; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 3 times through 44.6s; refs: 92586a5f7a5e4cc69e0a236fe8775c81, 73709c8ee2344818916f220cb2752bba
- **44.20s | G6** Action trial ended: 5744b8f064664a6fa3e57b65de463d56; obs=gga-1:blarglike:884; refs: c01ba9251e4047c7a1cd84525df483c6
- **44.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:888; state="uncertain"; refs: 45788d3316394150978a05ae7ba87121
- **44.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:888; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 49.2s; refs: da7313417aed49639058aea4b9c257c8, b792a50406504a6d83a276114dc1853f
- **44.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 4ea6554691594ce9869d6058b57d7aea
- **44.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:892; reason="lifecycle_state_not_applicable:uncertain"; refs: a6d8d5dd28b9471a9f9ebbda0515936b
- **44.60s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:892; reason="lifecycle_state_not_applicable:uncertain"; refs: 6469cd12b4cc46d7a2f9d683144e0d9c
- **44.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:892; reason="lifecycle_state_not_applicable:uncertain"; refs: f2f4750ec932464eae7502e8a6164825
- **44.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:892; state="uncertain"; refs: b9977a3b32d144d796a72cca1fe41a1e
- **44.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:896; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 45.4s; refs: fe8e7861401a4c1082bf4ec1e63af5b5, f5a5732b738f4d1e95ddc287a042980e
- **44.80s | G6** Action trial completed: fdc8ea8b007b4bce85d349e4b989521d; obs=gga-1:blarglike:896; refs: 82399ca29cb7486aaa0618d68876be80
- **44.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:896; state="uncertain"; refs: d4f83ad305cd48538651b6f8ef1c6ece
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0fc5b43f193a4e99ac5ba57342ed1de2
- **45.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:900; state="uncertain"; refs: ef688226f175447a96c4c0afe57410bc
- **45.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:900; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: be18837dd87a4f198a4502a15dd9d84e
- **45.20s | G6** Action trial completed: e1118cbef95340848346b080a8dcfb95; obs=gga-1:blarglike:904; refs: 8de3587f6e434d1788e112a6c72a75d2
- **45.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:904; state="uncertain"; refs: a20cd967839c4a13ac108ffe93ef6648
- **45.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:904; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 80712cbacf9840569fbf9d9f15e06a3d
- **45.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:908; state="uncertain"; repeated 10 times through 47.2s; refs: 0f8f813c278f45ea95445278f1b85fff, e5a94001080f4365aa378b8af2158c5c
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3dc88ba0bf7043ecacc4bb192b168f86
- **45.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:912; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 6 times through 46.6s; refs: db5112521c7a44f48ed5673a7b435f5f, fd1a0f2fcd454e6a8f9d1a5d383581db
- **45.60s | G6** Action trial completed: d66c057b15c549d2b685570b7d131230; obs=gga-1:blarglike:912; refs: e39539999fc942b18bcf2a27ad0346bd
- **46.00s | G6** Action trial completed: 1b132eabcaf145d3b8d48bf3adc2bba7; obs=gga-1:blarglike:920; refs: a0c26c11569e45379d536b9095eb35d0
- **46.40s | G6** Action trial completed: ced48709aae04028b477a6949e29e4d6; obs=gga-1:blarglike:928; refs: 795baa13c8744ef8854714b2ba7c02f3
- **46.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:936; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 47.0s; refs: 8dcf5ad3f1d24897b0d6bf9d085ac670, ca177960677249f5861089978022e0ee
- **46.80s | G6** Action trial completed: 3a9eeb3701f24f4e963455789ffb3e3c; obs=gga-1:blarglike:936; refs: 222ba53e951443898b6a986a9d20cf4a
- **47.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:944; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 6 times through 48.2s; refs: 266b32dbfc3141c8b2df7a090fdd147c, e2fdee0ace4c49819ad0867aea0ae1a2
- **47.20s | G6** Action trial completed: 9b79113751d24f42a1e9fd843d13532c; obs=gga-1:blarglike:944; refs: 72764e2694ea475483f05eea07342da7
- **47.31s | G3** Tactical recommendation selected; obs=gga-1:blarglike:716; changed_cpu_decision=false; visual=unclear; repeated 21 times through 57.30518958903849s; refs: 73a5a0d44107415a8ea6c6cab1f2718e, 890015432c90401bb7b91fa5e9fd3ead
- **47.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:948; state="active"; refs: c87f798d8ae24b5aa30881aad3e75f45
- **47.60s | G6** Action trial completed: 4341e03d7df0423ebc8e2e6a059d7298; obs=gga-1:blarglike:952; refs: 8cdbef2c806c4c1299477880bc90292a
- **47.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:952; reason="extraction unavailable or outside expected range"; valid=false; refs: 62f2f501a6df43ff9ad2bb1a23a0c783
- **47.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:952; reason="extraction unavailable or outside expected range"; valid=false; refs: 6190278ca52644ffaa7204d45579c4a7
- **47.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:952; reason="extraction unavailable or outside expected range"; valid=false; refs: dd95487e073f4e968a77d75bf66fe5a8
- **47.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:952; reward=0.0; refs: da5a954e610b44c2abdfa0dbea5ee4d5
- **47.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:952; reward=0.0; refs: 399c09dca7de44b78b5dde7a5f5616a4
- **47.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:952; reward=0.0; refs: c57d4542c16f49948fb29ab047e785f5
- **48.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:956; reason="extraction unavailable or outside expected range"; valid=false; refs: 5ccf9ecb7b204ef885eedba0e432688d
- **48.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:956; reason="extraction unavailable or outside expected range"; valid=false; refs: 611a5c96b4fd4621be9ec96135f7dc0f
- **48.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:956; reason="extraction unavailable or outside expected range"; valid=false; refs: b36d7ebcfa4d493e9d792a53e3c2dfe6
- **48.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:956; reward=0.0; refs: 28f58a5062de49839bbe448ceb526feb
- **48.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:956; reward=0.0; refs: c3f1f52c84d4445ea3afe4cc884c7653
- **48.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:956; reward=0.0; refs: 06fd4f01044f402191b8a0aa44a964fc
- **48.00s | G6** Action trial completed: cf1cdda3510b45afab2daa288bda98d4; obs=gga-1:blarglike:960; refs: 699339a2598b4efa9f9e641e91eaf5dd
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: a17647069dce4494a89a4e051105afc9
- **48.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:960; reason="extraction unavailable or outside expected range"; valid=false; refs: 1e20b84318b6416c9c7c14d04bc8f1af
- **48.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:960; reason="extraction unavailable or outside expected range"; valid=false; refs: 98c44a398e0f41b0a7d7f2d98a0561b6
- **48.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:960; reason="extraction unavailable or outside expected range"; valid=false; refs: 906d418c597b4445852d9ba7d1c3c708
- **48.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:960; reward=0.0; refs: 1e6fb0234fa8485bb78d1a1ec2519b90
- **48.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:960; reward=0.0; refs: 8f0d4d80d6ad40dd8e93ef96b1c2d6eb
- **48.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:960; reward=0.0; refs: 3c2feea28f014244b8db6ded6e00bbfd
- **48.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:964; reason="extraction unavailable or outside expected range"; valid=false; refs: f1a3adb012a14028b67d5576ddd6daea
- **48.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:964; reason="extraction unavailable or outside expected range"; valid=false; refs: cc5beef6db3e441c96f89c87c861a191
- **48.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:964; reason="extraction unavailable or outside expected range"; valid=false; refs: c0e3fa3c2f6a43e8803f7747db40c164
- **48.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:964; reward=0.0; refs: 80cd8389c0224b89acb05c174f5b4704
- **48.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:964; reward=0.0; refs: 93fd1e1969ec4cc281ad5b9b708b89bf
- **48.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:964; reward=0.0; refs: 7f6a49fbb9e84111a63998293e6c31f7
- **48.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:968; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 5 times through 49.2s; refs: 94e226d3057c464c8f5cbc688eabdb59, 90ac04eed47e43aa96ca938c1c3243b8
- **48.40s | G6** Action trial completed: b9b0da29e8b94c84aa834001ac5015a2; obs=gga-1:blarglike:968; refs: adcb071c140a4c5a97a8429431d2bda7
- **48.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:968; reason="extraction unavailable or outside expected range"; valid=false; refs: 551eb7b267bf4f2db98b0107d9521233
- **48.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:968; reason="extraction unavailable or outside expected range"; valid=false; refs: 604803cb0a72436dbf5c4a7a190a52fc
- **48.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:968; reason="extraction unavailable or outside expected range"; valid=false; refs: c9180a67b49a437dbd9f571170dea55e
- **48.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:968; reward=0.0; refs: 49f80b5ff8e84695b3a38f7702b5ccb7
- **48.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:968; reward=0.0; refs: afd73c1b81d04966a059572c7a83d6bb
- **48.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:968; reward=0.0; refs: c39dab824ae84f3fa464e80e4f307687
- **48.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:972; reason="extraction unavailable or outside expected range"; valid=false; refs: ec7ce4da70ad42cda95326845c8e9a71
- **48.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:972; reason="extraction unavailable or outside expected range"; valid=false; refs: 395f0c977aa6445aafc97a0eab76d790
- **48.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:972; reason="extraction unavailable or outside expected range"; valid=false; refs: bfe8e9a710ec4927aac17690d6f6b895
- **48.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:972; reward=0.0; refs: c4180d4078b448aaaa68875b9d6bd5e4
- **48.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:972; reward=0.0; refs: 68384ac2f19d45e0a0cbc38c0eefb633
- **48.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:972; reward=0.0; refs: 5200310dde3742dba1c5d6b6d71a3df6
- **48.80s | G6** Action trial completed: ca15bfc6a9c148ad98fae5d1895786cc; obs=gga-1:blarglike:976; refs: 9e4b90061c4c49159005ddaec9fb1e2e
- **49.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:976; reason="extraction unavailable or outside expected range"; valid=false; refs: 766b20190f8c4c9a829c92e07ec819d0
- **49.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:976; reason="extraction unavailable or outside expected range"; valid=false; refs: 4c6778e56155432ab5f19406b967f44c
- **49.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:976; reason="extraction unavailable or outside expected range"; valid=false; refs: f4df820eb69048328edc10ba7fb64102
- **49.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:976; reward=0.0; refs: 86e3bca8c3334d29a72b944a698864ca
- **49.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:976; reward=0.0; refs: 029bdc7b866c47ada953c41fdcf96d5c
- **49.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:976; reward=0.0; refs: 4823136dd5ce4a0cbe502bbabde962b3
- **49.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: 2f662932ed9a4c34983e7e4c2be7b9f5
- **49.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: d31b65aebe464c6ea11deb04e98da320
- **49.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: fee0cebbf7384fe98dad855ce990d209
- **49.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:980; reward=0.0; refs: 839179b31395429e9c4db062744fff0d
- **49.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:980; reward=0.0; refs: 1b96c0c190854dbaac1d2107527e0c47
- **49.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:980; reward=0.0; refs: 13c9383655774420b790089fc8e80efb
- **49.20s | G6** Action trial completed: 8efacd17f67f46a8a767ad2768f9787d; obs=gga-1:blarglike:984; refs: 82f931b22b3f41e2ab1e2996c17ad59c
- **49.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:984; repeated 2 times through 50.8s; refs: 949529da500b4c589bddb7ce22ef98a9, c200c693a90844bc927007982023da60
- **49.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: f58e07d2b0a144f8ae760b6845a86cfd
- **49.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: cf20335feb054fada95fa7fc4ddf2926
- **49.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: 7fe43ede4d374dcead6693d79d6a1589
- **49.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:984; reward=0.0; refs: 2bbd4909878446379d32ad25345aedcc
- **49.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:984; reward=0.0; refs: 700932d1b22e42b8aebd43fca03c76b7
- **49.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:984; reward=0.0; refs: 8ac2292100a8401290164ae2c996ce60
- **49.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:988; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 49.6s; refs: 33a136a91b92405387c66dcff62b959b, aacbebab2ca34ca7bfa2ef66aca531da
- **49.40s | G6** Action trial ended: 1184f979b6f847dba5448beb3d3df6b0; obs=gga-1:blarglike:988; refs: e364ad355a0445188e54399cba8883e2
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:988; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 42 times through 57.6s; refs: c84b097105db410b842173a5279557cb, 756fdeae215c4590b9d67611c72bea75
- **49.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: b0f7115275cf4abb9b778eab9f73e865
- **49.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:988; reason="extraction unavailable or outside expected range"; valid=false; refs: 3c647fd7cb154a028d772db959d444dd
- **49.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:988; reason="extraction unavailable or outside expected range"; valid=false; refs: faf54ae9538f4830a8754d469d7a9a9b
- **49.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:988; reason="extraction unavailable or outside expected range"; valid=false; refs: 136dbcb850c4404dbe3aeb280e5d3dfc
- **49.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:988; reward=0.0; refs: 921947561e074b09b0ee5aa7c2974595
- **49.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:988; reward=0.0; refs: 6a651b8b3a1442e5972dd0bffc6a4cd4
- **49.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:988; reward=0.0; refs: 86e1860a62a049eba4e4e5560d084002
- **49.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:992; reason="extraction unavailable or outside expected range"; valid=false; refs: 1a11a01dce1c4c3b8bcc52650c19d4ca
- **49.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:992; reason="extraction unavailable or outside expected range"; valid=false; refs: 78dedb04001c4db3b4b929afcacecf62
- **49.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:992; reason="extraction unavailable or outside expected range"; valid=false; refs: 51c725259ff649aea60dfc6971ca59c3
- **49.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:992; reward=0.0; refs: 3e28b9b900044ecd9a3eb17c2418d9cf
- **49.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:992; reward=0.0; refs: c71cf7eca94748b28e48836be12ad0bb
- **49.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:992; reward=0.0; refs: 61221546b9194e068385fb63ef836b3f
- **49.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:996; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 50.0s; refs: 034ed9936bad42acb02ef8b90b80ff87, 4a104e876bbf420aa0472e36b2d718be
- **49.80s | G6** Action trial completed: 6d91f526763a4bee9084599ea092fbd0; obs=gga-1:blarglike:996; refs: b53a3991148a4c03bd9ce3ab53a1f7b0
- **50.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:996; reason="extraction unavailable or outside expected range"; valid=false; refs: 932a7a88a97c47a998e0637b296490eb
- **50.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:996; reason="extraction unavailable or outside expected range"; valid=false; refs: 047ae23181794e9d9bb422aafaf46455
- **50.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:996; reason="extraction unavailable or outside expected range"; valid=false; refs: 34b5ce3be9064ea5ab8f2026f70a9eab
- **50.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:996; reward=0.0; refs: 48e6af3e9df145c2aec42ada15aae123
- **50.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:996; reward=0.0; refs: a9cd93eb5c214abc9fb8fc25ae34f02b
- **50.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:996; reward=0.0; refs: 3694cd7a67a94f1fba18d1228fa05819
- **50.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: 61024bb213b040828ee8cf85cc56f42b
- **50.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: c4cc1ddb85954b6f8af7087aeb62e851
- **50.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: 219dead7f2334743a36157610930a31f
- **50.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1000; reward=0.0; refs: b615f51974c3469b9952358e687286c2
- **50.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1000; reward=0.0; refs: 2bc87eec9a8546d88c19b3a5976c2ac0
- **50.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1000; reward=0.0; refs: c5c9bd1f82db4d0e85fc7a5b2502ecfa
- **50.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1004; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 10 times through 52.0s; refs: 58814037123544a68eb76320e584110e, 2ee83aabe3cd46c199bdb7289ab93b44
- **50.20s | G6** Action trial completed: 3460212dcb2b4781a9e748e2ce25f60a; obs=gga-1:blarglike:1004; refs: 9fcef4bf5ecb45698fd9d53a9ae68d92
- **50.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: 0f9fa49064c7451f97289332f762dfb8
- **50.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: e730c093e2234d329ce8c0053a9686d1
- **50.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: 1654f411b6254b83a51a032e80eda74a
- **50.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1004; reward=0.0; refs: 743f6a6488b643778e1c5b8cbd896fc8
- **50.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1004; reward=0.0; refs: b225b230a6a244fa9fd073e1a58016aa
- **50.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1004; reward=0.0; refs: e3cfa7a1509b415f885fb9bcdc14cdc2
- **50.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: a624a879f21d44c3b91d00285d088e2c
- **50.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: 6fcd7e6c479d490b830500828929a70c
- **50.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: 568ba91b584f42e787095e2e321b25df
- **50.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1008; reward=0.0; refs: e6d2cb85e0014c2d92bf17f7f2756e48
- **50.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1008; reward=0.0; refs: 05dc6a75ab41466a9304b6aa638c7ec1
- **50.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1008; reward=0.0; refs: 363f5a6308964755979291203af378cf
- **50.60s | G6** Action trial completed: f09066eb85bb4821ab0261efba0031b7; obs=gga-1:blarglike:1012; refs: a19878186e3e4b268d2007ca7b0c033f
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dbcb6dab752a4d2ea15f0fffdcf1a26b
- **50.65s | G2** Entity state changed: resource appeared; state="appeared"; refs: f8a42d060f164c1280d5bf0244f35882
- **50.65s | G2** Entity state changed: resource appeared; state="appeared"; refs: 13bb46a0fb4748fb89027e4e87db90ac
- **50.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: b102c7c5a0284a9493c41c5a91131779
- **50.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: 90340ba37310498584cec38f4ee708e1
- **50.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: a169a02573d646be887ad905102a42ae
- **50.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1012; reward=0.0; refs: e4c40587d8094c2491a106250f6f4aae
- **50.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1012; reward=0.0; refs: f81c2d8e2bea4a9987d31e8229878ba7
- **50.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1012; reward=0.0; refs: cb19b6223d724796b11f83ab0c7f1783
- **50.92s | G2** Entity state changed: resource moved; state="moved"; refs: 354924e264fb426ca340f35443500875
- **50.92s | G2** Entity state changed: resource moved; state="moved"; refs: 6f38c67c4a8d40aaaf6d3e6fc747de48
- **50.92s | G2** Entity state changed: resource appeared; state="appeared"; refs: ced2c64ab709455c97edb0ca90a32377
- **51.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1016; reason="extraction unavailable or outside expected range"; valid=false; refs: e2600d99de3043bab560ae54a78429ad
- **51.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1016; reason="extraction unavailable or outside expected range"; valid=false; refs: 12060a2192b847d6a5db097fb01222d6
- **51.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1016; reason="extraction unavailable or outside expected range"; valid=false; refs: f48e822fb07d4f10ad16947bc4a29b64
- **51.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1016; reward=0.0; refs: 3d44282a6ddd4c9b8b08ff431a875290
- **51.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1016; reward=0.0; refs: 7f232daa3d3644ffa6cc83380f28325e
- **51.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1016; reward=0.0; refs: 2e56c1c9539f40e18551bce80f6017d8
- **51.00s | G6** Action trial completed: 224d8d0c4bd44bb788a1cf252b799175; obs=gga-1:blarglike:1020; refs: 3f9693c683f142b4b7d267127c5fa7bb
- **51.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1020; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 7a177201e6154a02886e6cd1e3c82875
- **51.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: 9ba724207785432f97f52c405ef6d322
- **51.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: 664ed106feab44efb3411f56c7175bfe
- **51.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: 004609ae0188472d8a77189c4cb057ba
- **51.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1020; reward=0.0; refs: bf12ae3770ab4bcf9e50621b112fd4e8
- **51.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1020; reward=0.0; refs: bdc7a7dfb3b3448e916a746728c079ae
- **51.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1020; reward=0.0; refs: 5cb77abc6c724bdcaa4b53e6fa0d9b85
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6a5b1f029f9b464eacb074ac5d75842c
- **51.20s | G2** Entity state changed: resource moved; state="moved"; refs: b4019d4fdabc4c3b9bb64b05d6041d9d
- **51.20s | G2** Entity state changed: resource moved; state="moved"; refs: 27aa3344092b4f92bceb38a9f55fe3ee
- **51.20s | G2** Entity state changed: resource moved; state="moved"; refs: 24bc9bbb04a6437ebd3cd3f280d9dbe3
- **51.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1024; reason="extraction unavailable or outside expected range"; valid=false; refs: 2cecc1ca1686456ca64c5adf51518818
- **51.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1024; reason="extraction unavailable or outside expected range"; valid=false; refs: 8862c08ba7a14b0a9bb9f43492954ba7
- **51.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1024; reason="extraction unavailable or outside expected range"; valid=false; refs: c9d7a3f849e941c486155a5a8208b8ff
- **51.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1024; reward=0.0; refs: 125dd48f41bf4655b50aa58589ba278f
- **51.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1024; reward=0.0; refs: ce5fdbda4abb4e4a9f899763de005525
- **51.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1024; reward=0.0; refs: 5767ca499f544fe0910bfbe5efdd9e34
- **51.40s | G6** Action trial completed: 3a0a8c1c7b3e4f9fa969e5785268352e; obs=gga-1:blarglike:1028; refs: de5262c176534078a773b704bfdf116e
- **51.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: fc9a0e64321c40b384554754cd4f174a
- **51.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: 418c13946ad849ddadaee2ba2615c117
- **51.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: e196a3b8d303420d849e173066960134
- **51.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1028; reward=0.0; refs: a0c92978bfa54f15bb52c9303f330b1f
- **51.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1028; reward=0.0; refs: 2b0b716d866a47c7b11249e2cb285972
- **51.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1028; reward=0.0; refs: bfc6674732db4254a438e1cc4a1c4522
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: ce8acfaede4b413c830d1482a656a2a2
- **51.75s | G2** Entity state changed: resource moved; state="moved"; refs: 15301ba2414e4369940875b06c5787bf
- **51.75s | G2** Entity state changed: resource moved; state="moved"; refs: 71792330db4f46fe93b3d949f6788ca3
- **51.75s | G2** Entity state changed: resource moved; state="moved"; refs: 2c0955c3baef4c7c8ab5301dab1e059a
- **51.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1032; reason="extraction unavailable or outside expected range"; valid=false; refs: 1c02a1fb88934420bf1810258951ea38
- **51.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1032; reason="extraction unavailable or outside expected range"; valid=false; refs: 79017b711d6a45f081e315a7109f7c6a
- **51.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1032; reason="extraction unavailable or outside expected range"; valid=false; refs: 03ea7921ea4c43fab6f8221b2b0aebde
- **51.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1032; reward=0.0; refs: d6c85e751a374afa9d43d63ac6939135
- **51.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1032; reward=0.0; refs: d37231b7808341ea8901739a11dcb3e7
- **51.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1032; reward=0.0; refs: 02029c3a8a8f4c8fa4b8ec8dd053498f
- **51.80s | G6** Action trial completed: cb2ebc26d6244b5db66d0a8bef071def; obs=gga-1:blarglike:1036; refs: dda6cbe8db80499ba655e3e614708307
- **52.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1036; reason="extraction unavailable or outside expected range"; valid=false; refs: 2e43c649418540ed8ed98853ffcfa8c3
- **52.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1036; reason="extraction unavailable or outside expected range"; valid=false; refs: 6513c893457f478f97c24cd622e9d848
- **52.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1036; reason="extraction unavailable or outside expected range"; valid=false; refs: 40351f76632540c2a3596d6bab8973a2
- **52.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1036; reward=0.0; refs: f5ed01b7e9ab4b88b9d0f83c7f52aa56
- **52.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1036; reward=0.0; refs: 151886aa889d465194f7cf07f62cae44
- **52.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1036; reward=0.0; refs: f033e8f749e5497f8e7bfc17668d98e0
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3f4130266be6466d93cf4d45619b0ac4
- **52.02s | G2** Entity state changed: resource moved; state="moved"; refs: 0814d861d802466ea52f4e9051d7530c
- **52.02s | G2** Entity state changed: resource moved; state="moved"; refs: a27745d807ac429688988eadf1ad11a3
- **52.02s | G2** Entity state changed: resource moved; state="moved"; refs: ca2c035a9d114b30aff108259b719e77
- **52.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1040; reason="extraction unavailable or outside expected range"; valid=false; refs: da3a620c709e4708b9344231f0843e3b
- **52.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1040; reason="extraction unavailable or outside expected range"; valid=false; refs: d4e4dd17a2034fdab0324c6534ffbc86
- **52.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1040; reason="extraction unavailable or outside expected range"; valid=false; refs: 4b18eaf9f02a4b28b0d722b25c2cc664
- **52.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1040; reward=0.0; refs: eb96362e9d394ceab218fdaf6e6c2ac9
- **52.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1040; reward=0.0; refs: b134f66d6ac44e4ba885e950635beba3
- **52.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1040; reward=0.0; refs: e17d13ce1d4c40b38036500a456e5f36
- **52.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1044; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 11 times through 54.2s; refs: ef89888ed66d4f4a8276ba396761e1bb, 8274bd26f3b54c5ab97d8d51f814704a
- **52.20s | G6** Action trial completed: 9ca82364d4994355a043cbc15a93deaa; obs=gga-1:blarglike:1044; refs: bd259fc77a34493b8e6179ce421d4774
- **52.28s | G2** Entity state changed: resource moved; state="moved"; refs: a7e94813f8a94c358bc9dd167fc5cc6b
- **52.28s | G2** Entity state changed: resource moved; state="moved"; refs: b97de32faaad474db1a2ed4afebe0a46
- **52.28s | G2** Entity state changed: resource moved; state="moved"; refs: bbffcad52067464798f567ffd92f73b9
- **52.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1044; reason="extraction unavailable or outside expected range"; valid=false; refs: 6e5e876473594b4490d5a445cc3ac99e
- **52.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1044; reason="extraction unavailable or outside expected range"; valid=false; refs: 02d1ac7a75e04840b467bdcc282bc7e4
- **52.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1044; reason="extraction unavailable or outside expected range"; valid=false; refs: 57fcae1949a5478db8d777cae37562f1
- **52.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1044; reward=0.0; refs: 20d0b103bc724f9a820adafd09aefc5b
- **52.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1044; reward=0.0; refs: 0782f287596e4a5694fa416fbb60a59e
- **52.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1044; reward=0.0; refs: cfc0131e7b564ddd9677fd52ff5bc97b
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 34b94e3a4cb346b0805fb1e71a9a81e8
- **52.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1048; reason="extraction unavailable or outside expected range"; valid=false; refs: fc690d8bf2454f9c9c21ad6ef7ed54eb
- **52.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1048; reason="extraction unavailable or outside expected range"; valid=false; refs: 79ddedd5275540b8a33ec16be4cb4fb6
- **52.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1048; reason="extraction unavailable or outside expected range"; valid=false; refs: cbb07812579b4a17af652f6191964421
- **52.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1048; reward=0.0; refs: be8c21e4bce9495f981976bcaf264047
- **52.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1048; reward=0.0; refs: a11fe4025b8e49508816de9703b7ad8b
- **52.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1048; reward=0.0; refs: 779f50dde79942239f4eda28408fc8ea
- **52.60s | G6** Action trial completed: db6d070e95ae4cd9af68a9a2ae5d7af0; obs=gga-1:blarglike:1052; refs: 0e973660db1b46c4aca1f472f03ae44e
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: bee6b80c1f614ef9a0240c39823889b8
- **52.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1052; reason="extraction unavailable or outside expected range"; valid=false; refs: f3b6e6f81fb9459e83fa0e47a9afbbf7
- **52.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1052; reason="extraction unavailable or outside expected range"; valid=false; refs: 39586099866e48cca77a3273994ffbda
- **52.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1052; reason="extraction unavailable or outside expected range"; valid=false; refs: a2e00ed2a65d4ea792f75d727d1aec66
- **52.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1052; reward=0.0; refs: f015b4bc74d94b6abcbc81f78354490d
- **52.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1052; reward=0.0; refs: 1a82c9f49d094be79dd9ce6193220b32
- **52.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1052; reward=0.0; refs: 12aabb898b2447b78c499a360a438e6d
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e8474dface7f442cabdb0f2f09f78ae9
- **52.83s | G2** Entity state changed: resource moved; state="moved"; refs: 26390a5bfb424cd8ac804560023598c5
- **52.83s | G2** Entity state changed: resource moved; state="moved"; refs: eb70f0fe62cc4e269c563e22ae49bff2
- **52.83s | G2** Entity state changed: resource moved; state="moved"; refs: 65726e78760146e48b44348c0a3108a9
- **53.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1056; reason="extraction unavailable or outside expected range"; valid=false; refs: 1d0c71ca9a71453cbd44a4259b35aaf8
- **53.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1056; reason="extraction unavailable or outside expected range"; valid=false; refs: 81e20868f0404c73a8d00817680ccf08
- **53.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1056; reason="extraction unavailable or outside expected range"; valid=false; refs: 76953e73ed3b4e16943b0a2fb6276027
- **53.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1056; reward=0.0; refs: cbd6c894f5a4496790987c1e188650c1
- **53.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1056; reward=0.0; refs: 931463dcf47e41cda571849b9e0944e8
- **53.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1056; reward=0.0; refs: 2e6ee865315940b9b459054f54642a70
- **53.00s | G6** Action trial completed: 4091fce4ba2f4490bd255261e71489af; obs=gga-1:blarglike:1060; refs: 37def8805492447cb151b7b77b2487da
- **53.10s | G2** Entity state changed: resource moved; state="moved"; refs: f1feed074dbf4adc95075f222cdec7d9
- **53.10s | G2** Entity state changed: resource moved; state="moved"; refs: 223a4bff05ec4208b23e97c92a65bed3
- **53.10s | G2** Entity state changed: resource moved; state="moved"; refs: 01fb5ad63f56420f95a90af27dc7540d
- **53.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1060; reason="extraction unavailable or outside expected range"; valid=false; refs: 8564cb9caf2a4d4d8d712d02f726b185
- **53.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1060; reason="extraction unavailable or outside expected range"; valid=false; refs: ddcad6a2000b4caeb30d0113431a7f9f
- **53.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1060; reason="extraction unavailable or outside expected range"; valid=false; refs: 64defcb8651343cd8fdd81148335d5d1
- **53.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1060; reward=0.0; refs: 13c042e6081e49fbb8b28d11af293ef8
- **53.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1060; reward=0.0; refs: f2201597247941e389f2e3385b206bc9
- **53.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1060; reward=0.0; refs: e8d15db812b344d0af74f93f30c17052
- **53.37s | G2** Entity state changed: resource moved; state="moved"; refs: 5daa8f32932b42209bee5dc98e691551
- **53.37s | G2** Entity state changed: resource moved; state="moved"; refs: 71ffa74b956a412e9964ddcf53f04120
- **53.37s | G2** Entity state changed: resource moved; state="moved"; refs: 716f6bc03fc742ef8cbfe862a5886e16
- **53.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1064; reason="extraction unavailable or outside expected range"; valid=false; refs: 08be75cd06ad4a548836aa8f014468ad
- **53.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1064; reason="extraction unavailable or outside expected range"; valid=false; refs: cde861660eb3403486103a3a4f8ba2a8
- **53.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1064; reason="extraction unavailable or outside expected range"; valid=false; refs: 44f41325889b40348703fcbea59a399b
- **53.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1064; reward=0.0; refs: 7ee1fc3f50b045fbbb9d5a37be0327b9
- **53.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1064; reward=0.0; refs: 90a1668c28ab4114b72499186eefb224
- **53.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1064; reward=0.0; refs: 600e58bc1b3e472380531840785da3d7
- **53.40s | G6** Action trial completed: cec9bdeb95354a8eb37f7a6c39e6494f; obs=gga-1:blarglike:1068; refs: c43c1a0d24dd4edcb27c1d30aea61d9a
- **53.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1068; reason="extraction unavailable or outside expected range"; valid=false; refs: aac7d9bde4ab4f38a87f907306ddd99b
- **53.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1068; reason="extraction unavailable or outside expected range"; valid=false; refs: 90f23c2e10614a67ba4260ab87fbd1d6
- **53.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1068; reason="extraction unavailable or outside expected range"; valid=false; refs: 71d5683b633d4a67ab1843b2f55bb6fb
- **53.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1068; reward=0.0; refs: 8f5266000e8f4e16babfbe46c42366d8
- **53.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1068; reward=0.0; refs: b0ea799931444a3f883cc0f4f93cf2bd
- **53.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1068; reward=0.0; refs: 7b4e99e3fd7a474dabbb9af44fe29ee9
- **53.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1072; reason="extraction unavailable or outside expected range"; valid=false; refs: 9a0342506d154364a414173bf40cd4d2
- **53.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1072; reason="extraction unavailable or outside expected range"; valid=false; refs: 65c2a624f69b470eb76291eb6f55faf9
- **53.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1072; reason="extraction unavailable or outside expected range"; valid=false; refs: f51ab24a8964437f8fb708685838e8f9
- **53.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1072; reward=0.0; refs: be16f5526bf04fe192a7d281c79d0e66
- **53.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1072; reward=0.0; refs: 5901034f3df84d6c942e040460420884
- **53.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1072; reward=0.0; refs: b3dbf39998604364a694f57fa2ea2141
- **53.80s | G6** Action trial completed: 641abed01d0a4bc4969f592772642f2a; obs=gga-1:blarglike:1076; refs: 62cedb29f29b4338a580b13e855be044
- **53.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1076; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 50a4448221d545218423290df685a9f6
- **53.97s | G2** Entity state changed: resource moved; state="moved"; refs: fa033fdf6ee04d9cb2e767d3b8127780
- **53.97s | G2** Entity state changed: resource moved; state="moved"; refs: 356276908602464da450f6db491c86b1
- **53.97s | G2** Entity state changed: resource moved; state="moved"; refs: 6c505cde993a4ee0971e533cf9fe3308
- **54.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1076; reason="extraction unavailable or outside expected range"; valid=false; refs: 110883f9db974c2692810212eb28f775
- **54.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1076; reason="extraction unavailable or outside expected range"; valid=false; refs: 1ca0bf0864b646829d6f9f5e4c72dd68
- **54.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1076; reason="extraction unavailable or outside expected range"; valid=false; refs: 3fec10b2ff274157b3d67d2c7208975e
- **54.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1076; reward=0.0; refs: 3f9637046bc346a081fba366f732920c
- **54.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1076; reward=0.0; refs: 58547323c1984e9d9594a0c0dbe8ee1f
- **54.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1076; reward=0.0; refs: c58161ae711343938b6c6560ae046fe6
- **54.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1080; reason="extraction unavailable or outside expected range"; valid=false; refs: a151fb074b4e4a35a180da0bc08582d7
- **54.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1080; reason="extraction unavailable or outside expected range"; valid=false; refs: 4ab5677fa9b84818a011a6817723deb7
- **54.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1080; reason="extraction unavailable or outside expected range"; valid=false; refs: c599d4be126344baa3de45ace8e520ef
- **54.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1080; reward=0.0; refs: 32f89172d98947109c497a46cf3acead
- **54.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1080; reward=0.0; refs: 021bd27e54c2435a8afb2463bba92d32
- **54.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1080; reward=0.0; refs: 899453a09baf4298a44ee107f11a01e0
- **54.20s | G6** Action trial completed: b27ad17b459740be898099b11e1ddc0a; obs=gga-1:blarglike:1084; refs: 51363bd4030940a09c0bbdafebe2949e
- **54.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1084; repeated 2 times through 56.0s; refs: c9edee6c04e74abab30b3ee072945398, 1af86e6b13ff46908372de9d02fd473b
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: eb579813a80f4eaa9c574f321ac0696b
- **54.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1084; reason="extraction unavailable or outside expected range"; valid=false; refs: 58f6bcfe6ba6402f9bcd081f37e39846
- **54.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1084; reason="extraction unavailable or outside expected range"; valid=false; refs: 06c4fd969a224548b4b7136260f65c07
- **54.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1084; reason="extraction unavailable or outside expected range"; valid=false; refs: abb2e8564e834c84acda511ffcb4eae8
- **54.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1084; reward=0.0; refs: e8ec3440b86d4c5093e82ba75d929938
- **54.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1084; reward=0.0; refs: 4ec5b52d335a4a67b3574d3c349ca6c3
- **54.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1084; reward=0.0; refs: cfad1650171b464fb00416e00fa6ea42
- **54.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1088; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: f5600923cf4c4adfb8833c2077527772
- **54.40s | G6** Action trial ended: fa9210ea2c7d46faae7c109f8111f4c5; obs=gga-1:blarglike:1088; refs: 6da7a7b917f647b7b7a68c4ffabcbadc
- **54.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1088; reason="extraction unavailable or outside expected range"; valid=false; refs: f71214bd54f24682ab3be0d19bf186a7
- **54.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1088; reason="extraction unavailable or outside expected range"; valid=false; refs: c518121d3beb4aa9905c9e82620e47b9
- **54.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1088; reason="extraction unavailable or outside expected range"; valid=false; refs: 313a7d40a9c046c4bd696c66145cb45e
- **54.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1088; reward=0.0; refs: 0f4a072ed80e49d28f7c762461638f07
- **54.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1088; reward=0.0; refs: ae90f54b862242bea0ef889a23795457
- **54.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1088; reward=0.0; refs: 2450249e01dd49a9ab5e0d2c2444d70b
- **54.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1092; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 287d3bb4c499432e94584d5253e34338
- **54.60s | G6** Action trial ended: 3fe95c5e90ea4e5a9eb3562f16b9c904; obs=gga-1:blarglike:1092; refs: b75937c1f49a431bb1ce1c72a861cbb9
- **54.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1092; reason="extraction unavailable or outside expected range"; valid=false; refs: be5b91148ff243d0b16a04643b96d832
- **54.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1092; reason="extraction unavailable or outside expected range"; valid=false; refs: 68240069b12f4bc18184e79f755b7a23
- **54.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1092; reason="extraction unavailable or outside expected range"; valid=false; refs: 452ed0e1d07e4b5581617fbc999f8262
- **54.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1092; reward=0.0; refs: d2c43bbff665463ba9f63f90e384870a
- **54.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1092; reward=0.0; refs: 190564e260004982b5f89d084f14f098
- **54.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1092; reward=0.0; refs: 50ebf35a508841eba037a6cd25aeea40
- **54.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1096; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: b58b78c6987347cca4aaa435ab97cc43
- **54.80s | G6** Action trial ended: 40254482cfa0429a89a7666ee0db3b52; obs=gga-1:blarglike:1096; refs: 57885a85d9b240ec861da8718e131600
- **55.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1096; reason="extraction unavailable or outside expected range"; valid=false; refs: 63d3e2bb0bbe4eb582485106478d7b45
- **55.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1096; reason="extraction unavailable or outside expected range"; valid=false; refs: 27b59176ec0443508ca22046dbbe1c1d
- **55.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1096; reason="extraction unavailable or outside expected range"; valid=false; refs: 67b66bb039d44623b49b461ad89cbd09
- **55.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1096; reward=0.0; refs: ec50ef245f454e4f9a8bc17ac818e6ac
- **55.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1096; reward=0.0; refs: a4b37e7b5b654633864d63a2665c8ffe
- **55.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1096; reward=0.0; refs: 12c1168e882c45dda01d30b939a09575
- **55.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1100; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: fc98be4f936c4c63b5abba195cbcf44e
- **55.00s | G6** Action trial ended: d330380b23ed4d8a86015adbb75f5388; obs=gga-1:blarglike:1100; refs: 16699f1dac93493fa0493dff0e1b5b0d
- **55.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1100; reason="extraction unavailable or outside expected range"; valid=false; refs: 381a62bef07342448a5316a579549b91
- **55.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1100; reason="extraction unavailable or outside expected range"; valid=false; refs: e61f58c906aa490ca4369215a538d742
- **55.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1100; reason="extraction unavailable or outside expected range"; valid=false; refs: af2138114dfc40a49adfb7adc7b0918a
- **55.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1100; reward=0.0; refs: 124cd82c07a7471abf80e77ddbec2b05
- **55.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1100; reward=0.0; refs: d2975a8a0a49414b8e51e97ac473b292
- **55.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1100; reward=0.0; refs: b9690257933d4d23a839896c170e01ba
- **55.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1104; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 508fe5e9b99f4192badd654d58f41a89
- **55.20s | G6** Action trial ended: c0f0cc53e59e429db19373dab9f53cf8; obs=gga-1:blarglike:1104; refs: d49bcfe50ac64047b541ef9f07b2579d
- **55.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1104; reason="extraction unavailable or outside expected range"; valid=false; refs: e07d5912852949688b0e3d2b4bf73a4a
- **55.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1104; reason="extraction unavailable or outside expected range"; valid=false; refs: 823c4354d6e944a4ad1eec94e4a66abc
- **55.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1104; reason="extraction unavailable or outside expected range"; valid=false; refs: 237d8dce02fc40ee84b23b24dbf9f75a
- **55.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1104; reward=0.0; refs: e344d4d8cc954b4f9a5951a321423e24
- **55.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1104; reward=0.0; refs: 8933f49243ae44a79544e9492f5929c3
- **55.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1104; reward=0.0; refs: f89d7623490f462ab5bfd4baedf14a98
- **55.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1108; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 07e1105870e647e69d7a2e43c482789e
- **55.40s | G6** Action trial ended: 0cd047ee10044eb1a61853aaac1b6073; obs=gga-1:blarglike:1108; refs: d43c0004f8524e9196ec25ce5e2b6971
- **55.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1108; reason="extraction unavailable or outside expected range"; valid=false; refs: e32669aa7de74904bbec44ad96eef4f8
- **55.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1108; reason="extraction unavailable or outside expected range"; valid=false; refs: 869cd8e5c3b14832b06d4c532cbe5dc6
- **55.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1108; reason="extraction unavailable or outside expected range"; valid=false; refs: 02ef28e816a74ba98e41515e91ed78dd
- **55.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1108; reward=0.0; refs: 21260536a75549639c7c6277b28daa35
- **55.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1108; reward=0.0; refs: 7467d59e0a654c32b3787f308f9f685a
- **55.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1108; reward=0.0; refs: 19616e5ab5e346149a7f2c4b7a57039a
- **55.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1112; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 737cca06969e43fcbdb220e2a56b0591
- **55.60s | G6** Action trial ended: ea910ee011cd42a790781c8c5898abf3; obs=gga-1:blarglike:1112; refs: 23486e9658304de3bfdcd05e33682169
- **55.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1112; reason="extraction unavailable or outside expected range"; valid=false; refs: d4a7622b0b45419896b0cbb708845e16
- **55.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1112; reason="extraction unavailable or outside expected range"; valid=false; refs: 99384fbd26cf4d20bc2f4aa38d0817bf
- **55.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1112; reward=0.0; refs: befe798f722544988b7b0ce74cc068f6
- **55.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1112; reward=0.0; refs: 1c137c30a8cf4bf0923d0d92bc19e343
- **55.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1116; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 2648de4eee9946fc9bbbb93391369a16
- **55.80s | G6** Action trial ended: 5e859cac848a4ee1b9186197ec156988; obs=gga-1:blarglike:1116; refs: 8e1355f6604a43de92238b9f6b627407
- **56.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1112; reason="extraction unavailable or outside expected range"; valid=false; refs: 92b2941860334db1ad20b1bdaa87f18b
- **56.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1116; reason="extraction unavailable or outside expected range"; valid=false; refs: 6fd0f66b21054be99a3fc42236ea9768
- **56.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1116; reason="extraction unavailable or outside expected range"; valid=false; refs: 1dc2b29970f54e1cb055dfdba93de917
- **56.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1112; reward=0.0; refs: ea8652086c2243768f5fd679290af3fc
- **56.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1116; reward=0.0; refs: 1d7ac4dfe47f4ed9b6d81994337efc85
- **56.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1116; reward=0.0; refs: 95158fede2034fb6947ee19fea5afc01
- **56.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1120; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 8eb2bdb177f6482eae39e7dc46eda33d
- **56.00s | G6** Action trial ended: a36ff52a2dce4230bd1983a584773f4e; obs=gga-1:blarglike:1120; refs: 4d1cc9eaa615405dabae77451d54f2fc
- **56.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1120; reason="extraction unavailable or outside expected range"; valid=false; refs: e47ca6cf53a34acf8674ea91b2c492a8
- **56.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1120; reason="extraction unavailable or outside expected range"; valid=false; refs: d9c4cd35fcfd4903af7d1a51f71e7de8
- **56.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1120; reason="extraction unavailable or outside expected range"; valid=false; refs: c7759f76381c4807b0b02efc283e4c71
- **56.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1120; reward=0.0; refs: bcfd84b30f3749e59501888cca32d0b7
- **56.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1120; reward=0.0; refs: 8bc7ac5001f74b43a0669be7d2119c93
- **56.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1120; reward=0.0; refs: b6c68e8e8ce1454ebb6ea061a0180144
- **56.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1124; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 8ddf7b6c071f44418e5046ea783d7d08
- **56.20s | G6** Action trial ended: e152be1ad4874bf3b8e7735e3e09e708; obs=gga-1:blarglike:1124; refs: 5f364cf497cb4a78a802e90f75b2ba8d
- **56.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1124; reason="extraction unavailable or outside expected range"; valid=false; refs: 74d66b630a7a4b94b7ad3c7a0461506c
- **56.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1124; reason="extraction unavailable or outside expected range"; valid=false; refs: 9f37f236ee2b49afbf4c3051c85f8ae2
- **56.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1124; reason="extraction unavailable or outside expected range"; valid=false; refs: bd1297d7a9b348eb9bc6845b43bcc322
- **56.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1124; reward=0.0; refs: c0081ac814c342fc912a7794079ea3ae
- **56.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1124; reward=0.0; refs: 8a7fdcca7db742fa9cbe4cfc2e9d1b00
- **56.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1124; reward=0.0; refs: a6985aa7031440849451af5553a1d1e0
- **56.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1128; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 7860260879234ac491351cc71c697732
- **56.40s | G6** Action trial ended: b48c0fd17f874822885944448a9849bf; obs=gga-1:blarglike:1128; refs: a47b304577a04acc81f1415a087da28c
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0ce7c6d3e7a04a1f97a474206cffa4f1
- **56.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1128; reason="extraction unavailable or outside expected range"; valid=false; refs: c152d2198f7c41198c340ff8fd8bf3c3
- **56.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1128; reason="extraction unavailable or outside expected range"; valid=false; refs: 401c820b77fc4db7886072a37e3b60a6
- **56.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1128; reason="extraction unavailable or outside expected range"; valid=false; refs: f6991804ceea41a2bc06dc091146d654
- **56.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1128; reward=0.0; refs: 1f2eef4f2bf24e7fa9586f9eda244f92
- **56.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1128; reward=0.0; refs: 30b38ccd3a2e47cab580a05229503ec3
- **56.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1128; reward=0.0; refs: 4f326fabde704b9e8881621caf4227ee
- **56.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1132; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 512ff231d8d549d28407ea833703381f
- **56.60s | G6** Action trial ended: 19087d1cc1c841dea6fa64874ad2a665; obs=gga-1:blarglike:1132; refs: 0cd082ffa55149fcb07221b5ea4317af
- **56.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1132; reason="extraction unavailable or outside expected range"; valid=false; refs: 5cdc93c66ecc439fa87f54ca4d4fe09b
- **56.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1132; reason="extraction unavailable or outside expected range"; valid=false; refs: 382d0ab2dae14b0faa52e90b86f1f94e
- **56.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1132; reason="extraction unavailable or outside expected range"; valid=false; refs: 76044642c81347a3b61c12a0526cddd2
- **56.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1132; reward=0.0; refs: a0394a6e3c694f519c7f4def3b79a7e9
- **56.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1132; reward=0.0; refs: 92ab0080d0ec4430953f9d673bd1a1f4
- **56.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1132; reward=0.0; refs: b19fa82aa9444a8ebdce7b7c8fe5497e
- **56.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1136; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 57.0s; refs: 6e4bcfc48971458793b4b3f6f24ad1b7, edf223754ea74fd2956a2aeb86daff50
- **56.80s | G6** Action trial ended: f146509e27b54fddb10d477f8fda03f6; obs=gga-1:blarglike:1136; refs: 7b9c54016e354b7797ddbb168280a21f
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 50cc2bd4513c4cd19e1370e6bef3e275
- **57.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1136; reason="extraction unavailable or outside expected range"; valid=false; refs: 3b1da07db1a04fcbb23cde68a039d708
- **57.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1136; reason="extraction unavailable or outside expected range"; valid=false; refs: 102da391b703403799b1dde351c53b5b
- **57.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1136; reason="extraction unavailable or outside expected range"; valid=false; refs: 6adb9a0f23954e4586611139669b3cb3
- **57.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1136; reward=0.0; refs: 94674abed3f5450eae9e9d08e64f8809
- **57.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1136; reward=0.0; refs: f7d775bad1244ee580e3e753d8448f50
- **57.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1136; reward=0.0; refs: f8b1c18f30ef4965b2f81cd04339f992
- **57.00s | G6** Action trial ended: 0fb1c3b1459b4bca9d2a8f8b3f27879c; obs=gga-1:blarglike:1140; refs: f44e0051366d41269f15e75541e0a83a
- **57.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1140; reason="extraction unavailable or outside expected range"; valid=false; refs: 86cc7f82c3314611b4fe5823138608bc
- **57.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1140; reason="extraction unavailable or outside expected range"; valid=false; refs: e7601266eaee4c1888e306d6cb091c18
- **57.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1140; reason="extraction unavailable or outside expected range"; valid=false; refs: de1fe9ab5be6465e9384999a468b625d
- **57.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1140; reward=0.0; refs: 0e51d162a4fb44fdbfbea905e2cc9ac7
- **57.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1140; reward=0.0; refs: 32155d3cbff448d2a0fbf8dc75146eb5
- **57.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1140; reward=0.0; refs: 86116e3f1d0f444489ad17e844028cd8
- **57.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1144; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 14bc3faffc944cedbfbd4fe775ee887d
- **57.20s | G6** Action trial ended: 1ac3207cf84944bab8195c31e729119b; obs=gga-1:blarglike:1144; refs: 9842ebe165454653841c17950dc05ab9
- **57.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: 56131ed162af4d1cb95cfab1b8bfb1d8
- **57.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: 5440aae149d843bb9cd30b0a957762fd
- **57.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: 8b086fdd15be4c118fa3d32033b7ad92
- **57.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1144; reward=0.0; refs: d526e6dc99a24b4a9234972bb6ec3ad3
- **57.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1144; reward=0.0; refs: bd074be93d714062b863cfdcdfa88b3f
- **57.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1144; reward=0.0; refs: f4ec4ca8eb494ada8a7425f73a84fb80
- **57.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1148; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: eee6886739b44c90a8992e44604e69b6
- **57.40s | G6** Action trial ended: 8e7316ac4a4646648ece6324a4c9ef52; obs=gga-1:blarglike:1148; refs: 0b2fd75975c54f01b3f54ea3d2c7eb13
- **57.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: ce0f28761b5b4911b10fbf3744eff8bd
- **57.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: 545d58e799574838a506a2068abd5637
- **57.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: b52988d1be504a41bbc745ec38e2b5b5
- **57.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1148; reward=0.0; refs: e85468c06e034b52b90c371a6fdfbef7
- **57.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1148; reward=0.0; refs: 3b3934e2ceda45d1972aa5b48bec4086
- **57.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1148; reward=0.0; refs: 3ed2e80116d642caadd92a2647cfcc93
- **57.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1152; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 57e46e8d6b554ffbb62e2ad982ba6120
- **57.60s | G6** Action trial ended: 4d2f830e279c4426a593011d4ad2a1b5; obs=gga-1:blarglike:1152; refs: 474e439049c948bab6554cd52e7b664f
- **57.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: f427ccae8f3643ba818781381a3da312
- **57.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: ce8692c85e2f4f418be678b315f9ed8b
- **57.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: dfe644a790fb4b3983c2a7a0fdee1218
- **57.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1152; reward=0.0; refs: fc77c40283b3494b8cd9a615f8615790
- **57.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1152; reward=0.0; refs: c6070791fb254e9389dbdd4b1f999eb4
- **57.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1152; reward=0.0; refs: ab294b32b533410a9ddb262a2c8cd662
- **57.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1156; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: e665d401e2574a3b948c239d3509cfef
- **57.80s | G6** Action trial ended: e5536774e18f42af8a2ed9666775174f; obs=gga-1:blarglike:1156; refs: c1cc63e838ea49e18272b8d719f92da3
- **57.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:1156; state="success"; refs: 70c204c78e8d49a6abe91fa80d1c669c
- **57.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1156; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: c5f3f81da64d4a8897be24d2467e72c3
- **58.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 63ac515bf57b4f5d8b04b87430ae5ac9
- **58.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1160; reason="lifecycle_epoch_or_applicability_changed"; refs: 86aaab7a1b65452e9709c2a056e5f816
- **58.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1160; reason="lifecycle_epoch_or_applicability_changed"; refs: cb770ecca103420a8cf98f97818a1af5
- **58.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1160; reason="lifecycle_epoch_or_applicability_changed"; refs: b703e7f051ad4d0fb8b585979fd45ade
- **58.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1160; reason="lifecycle_state_not_applicable:success"; refs: 2dec5cc3e3204d9eaf5b9ab2eb7e8495
- **58.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1160; reason="lifecycle_state_not_applicable:success"; refs: b90856734d9f46dfb640e23705494102
- **58.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1160; reason="lifecycle_state_not_applicable:success"; refs: ac6210223af54e9fb40e01564bc79048
- **58.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1160; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 23dac8a651ed47bf89e81e41aacf3875
- **58.00s | G6** Action trial ended: 42a19fa2c9764fd49f328cfc3ef7bdfd; obs=gga-1:blarglike:1160; refs: 660e5c9802064a2197373bcedaf15a49
- **58.00s | G2** Lifecycle success; obs=gga-1:blarglike:1160; state="success"; refs: ea8658bb9b1d4c4aa35c94466b4e43e8
- **58.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1160; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 58.8s; refs: b7335a0147ba4d22b2e6b5d191e4ed5f, 577857a6d749489ab13bb13cdff0e6fe
- **58.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2a35bfea88b94b60a87ed7721c648248
- **58.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1164; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 3aae72300d5c403893853febf1712d14
- **58.20s | G6** Action trial ended: d6e00231f7ca46089d9d0942e058e855; obs=gga-1:blarglike:1164; refs: 6f49d132e0ed45628beac9418d2e9c90
- **58.20s | G2** Lifecycle success; obs=gga-1:blarglike:1164; state="success"; repeated 4 times through 58.8s; refs: 8cc61f99cd2f40d0b90d4e9af309f469, c38b5ab88ee8447587f46e9bf9e3ce01
- **58.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1168; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 5 times through 59.2s; refs: 6ed09fdbad424b8c9e0cf8c79762c340, 828947be4fe34f4f9a6d7ef72a609d63
- **58.40s | G6** Action trial ended: 8dd19f75af804b34af06c4979eebe349; obs=gga-1:blarglike:1168; refs: b6bccf327312441e9cf5f08a5ce9cf73
- **59.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1180; state="uncertain"; refs: 6a259485938c4086be4031ef28bd5160
- **59.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1180; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 59.8s; refs: 288135ac9a204240811b4d5b45e9e792, fa9e770f3402467ca5910de3504a141e
- **59.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 92339605041a42c4a52395aa835aa014
- **59.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1184; reason="lifecycle_state_not_applicable:uncertain"; refs: 5f28a9ef50b4404bad1911875c2a98cb
- **59.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1184; reason="lifecycle_state_not_applicable:uncertain"; refs: 16a727b1c2c94245bd186b1a58d74470
- **59.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1184; reason="lifecycle_state_not_applicable:uncertain"; refs: 92b496b37dc9430cb30b18869e00e363
- **59.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1184; state="uncertain"; refs: 0dc19e27a7fb43f695b2ef61946351da
- **59.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1188; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 59.6s; refs: 2077daafde074ca59061fd2c548c08ed, 66c0fe61d93241dc9463c0aa0548c863
- **59.40s | G6** Action trial completed: 1eb4abfad749434eb7895d7595b2d96f; obs=gga-1:blarglike:1188; refs: 3ce136c3693149d38c96de9e242dbf3a
- **59.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1188; state="uncertain"; refs: b64fba11f158410a9bf1b865dbd1d7c9
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7bc5cb6ac6f84336ba70d2f254bbeba4
- **59.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1192; state="uncertain"; refs: 1f5581b76f7e4c8e99cfe381c42cfeba
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 0e3b6576b2db4d93bf298482630c6cc2
- **59.63s | G3** Tactical recommendation selected; obs=gga-1:blarglike:896; changed_cpu_decision=false; visual=unclear; repeated 13 times through 65.1604162590811s; refs: ff08f670f499483e913aeade6c11466d, 926c400bf07c46168c97754e5c37e4a7
- **59.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1196; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: f62daf91f8114f4788eb0c9297df1b66
- **59.80s | G6** Action trial completed: 05a44c3e2477470cafe3762550c27f6c; obs=gga-1:blarglike:1196; refs: d5cbb4140659499d8135838a476e5c90
- **59.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1196; state="uncertain"; refs: deec5e8ec78447c1abd34d57af9c7c05
- **63.55s | G2** Entity state changed: resource appeared; state="appeared"; refs: 077fff6af5b242e99417e7956959c450
- **63.55s | G2** Entity state changed: resource moved; state="moved"; refs: 27f4cd3ad70a448a9ff1cd02e82d2876
- **63.55s | G2** Entity state changed: resource moved; state="moved"; refs: acf58c4d7a8942b9976bbabf704342b1
- **63.55s | G2** Entity state changed: resource missing; state="missing"; refs: 8d070d9e97584e37a6cedb37c51e192b
- **63.81s | G2** Entity state changed: resource moved; state="moved"; refs: b0bc944af9634100823767bc368a3472
- **63.81s | G2** Entity state changed: resource moved; state="moved"; refs: b92bb9d3df9a481b8a71298bd2017afa
- **64.37s | G2** Entity state changed: resource moved; state="moved"; refs: 53d800851554451db48fb786b79dd9a3
- **64.37s | G2** Entity state changed: resource moved; state="moved"; refs: 83e9785a24ee4e0d9787b61f61d7108e
- **64.37s | G2** Entity state changed: resource moved; state="moved"; refs: 93023d93c19c4555962753fb2e808f0a
- **64.63s | G2** Entity state changed: resource moved; state="moved"; refs: 86eb540f0efe4158a598bdf66e6d9e25
- **64.89s | G2** Entity state changed: resource moved; state="moved"; refs: 13b042669ca840909a6661bad9d7aefa
- **64.89s | G2** Entity state changed: resource moved; state="moved"; refs: b94eb51849584c4cae04d67ad0f1fdc1
- **64.89s | G2** Entity state changed: resource moved; state="moved"; refs: 17c13c23e4ca47b2bee08db7e42d1ce4
- **65.17s | G2** Entity state changed: resource moved; state="moved"; refs: 4d9a9bbbc91048ad940607aa4b710705
- **65.17s | G2** Entity state changed: resource moved; state="moved"; refs: 8d15151d2f94442eab4c113e7d77fc13
- **65.17s | G2** Entity state changed: resource moved; state="moved"; refs: 78f417548ba4492692e478a98285a5d2
- **65.73s | G2** Entity state changed: resource moved; state="moved"; refs: 5f539208fa3145f2b90c5de6259fb7c6
- **65.73s | G2** Entity state changed: resource moved; state="moved"; refs: a7a277b915e04dad8812a7e8b4226884
- **65.73s | G2** Entity state changed: resource moved; state="moved"; refs: 5ed3f6c560804cce96a55feff86e65d1
- **66.00s | G2** Entity state changed: resource moved; state="moved"; refs: 90d305e03c86443c848fdcfe2e3d0f66
- **66.00s | G2** Entity state changed: resource moved; state="moved"; refs: 697ac5ec48a84702bfe18c569297d8d2
- **66.54s | G2** Entity state changed: resource moved; state="moved"; refs: f3107be76507443682f23434b1156d14
- **66.54s | G2** Entity state changed: resource moved; state="moved"; refs: b7ef1249e8694f699bd89a158b248963
- **66.54s | G2** Entity state changed: resource moved; state="moved"; refs: a1f657ce1f83489cb636c0b55fe84c24
- **66.81s | G3** Tactical recommendation selected; obs=gga-1:blarglike:1004; changed_cpu_decision=false; visual=unclear; repeated 20 times through 76.76294951408636s; refs: 33d8641f90574f2e9ebd7034de5b7b68, 6bd1fc294b594f24b32389956872b7f1
- **66.82s | G2** Entity state changed: resource moved; state="moved"; refs: 637ba6b229a947dbb8673726cd02fa44
- **66.82s | G2** Entity state changed: resource appeared; state="appeared"; refs: 07220e4918c243c0898e2d802b7e9389
- **66.82s | G2** Entity state changed: resource moved; state="moved"; refs: c7ce23584d064fcd95861e0836139e6c
- **66.82s | G2** Entity state changed: resource missing; state="missing"; refs: 64db778d118541c681929d9ff1f4b44f
- **67.68s | G2** Entity state changed: resource moved; state="moved"; refs: e7d705a9ed7047e9bcd68fd9f28fc68a
- **68.25s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 64afb55f42d24217a560f39719aab24a
- **68.25s | G2** Entity state changed: resource moved; state="moved"; refs: 25a65ba7d24d4e908254205237bf7309
- **68.25s | G2** Entity state changed: resource missing; state="missing"; refs: 65dfd4577d314e1680ca2bf3f97849ac
- **68.54s | G2** Entity state changed: resource moved; state="moved"; refs: ac35af36cb7c400dac630bbab8fea080
- **69.08s | G2** Entity state changed: resource moved; state="moved"; refs: 04a00c2dd94f4696a5f0222babd0a756
- **69.08s | G2** Entity state changed: resource moved; state="moved"; refs: 617c18e628ab42fe9f24a23b36a781e5
- **69.08s | G2** Entity state changed: resource moved; state="moved"; refs: 7579396c5020413fa7b3751362c0d1da
- **69.66s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0d6d592c088447bf83730de0c8dcde78
- **69.66s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 2ed8e7c924e748078f7a993d281c4ec4
- **69.66s | G2** Entity state changed: resource moved; state="moved"; refs: e4d2038cac9240d69431aa986a32186d
- **69.66s | G2** Entity state changed: resource missing; state="missing"; refs: b292da2eaa4943498dbae552b625ba9a
- **69.66s | G2** Entity state changed: resource missing; state="missing"; refs: 0027712c78a246309fd35e767011b699
- **69.93s | G2** Entity state changed: resource moved; state="moved"; refs: a732c8f8d10e4b10ac570dd1db414ce9
- **69.93s | G2** Entity state changed: resource missing; state="missing"; refs: 91aec3842f584114a89dffb92aece378
- **70.20s | G2** Entity state changed: resource moved; state="moved"; refs: 75e32cb323ee4007adfbfe16e754d796
- **70.20s | G2** Entity state changed: resource moved; state="moved"; refs: ade83b37b7f24b17a2a97c06b5661a9b
- **70.20s | G2** Entity state changed: resource appeared; state="appeared"; refs: 97cff9096f544df1b0cb724ba1176fe2
- **70.77s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 66410061383e424d89cf691ddf1612d0
- **70.77s | G2** Entity state changed: resource moved; state="moved"; refs: 06577e6a14e34b97ac5e13e6114d71b0
- **70.77s | G2** Entity state changed: resource missing; state="missing"; refs: fa50d080804b4800b378d54545fc530c
- **71.29s | G2** Entity state changed: resource moved; state="moved"; refs: eb3fd3d1d6034962ac570bdcee3fad2d
- **71.29s | G2** Entity state changed: resource moved; state="moved"; refs: b4e30888166e4fd5abd338297eb5404c
- **71.29s | G2** Entity state changed: resource moved; state="moved"; refs: 20ca3045bd3d420883efe698b70f180e
- **71.87s | G2** Entity state changed: resource moved; state="moved"; refs: e59916b8d8794a48bf88c7b2066526b4
- **71.87s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 01598e80020f4a95b85cd190451708d7
- **71.87s | G2** Entity state changed: resource moved; state="moved"; refs: 1db7f03d45ed43b983143f6e463853db
- **71.87s | G2** Entity state changed: resource missing; state="missing"; refs: b02008a10fc340f6b82f246304e752d5
- **72.15s | G2** Entity state changed: resource moved; state="moved"; refs: 27f63aaf10cb4deb90d47c30bb6ed3b0
- **72.15s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: be6c88829ed64b5c822d5094cc86359c
- **72.15s | G2** Entity state changed: resource missing; state="missing"; refs: b4f8e88e15b84e27ad0b9c71e01ad341
- **72.72s | G2** Entity state changed: resource moved; state="moved"; refs: 53222c46811c406fa86df56a86e9d518
- **72.72s | G2** Entity state changed: resource moved; state="moved"; refs: bb2380d990cc4b88a90dd242f5b0d44d
- **72.72s | G2** Entity state changed: resource moved; state="moved"; refs: 4dd2d7e4f28c470f905e36b93cf3ff91
- **72.98s | G2** Entity state changed: resource moved; state="moved"; refs: aa030901a2ad4bb3b26a1683e9757797
- **72.98s | G2** Entity state changed: resource moved; state="moved"; refs: cbc5eb60d2b444689ff861221cbd5258
- **73.53s | G2** Entity state changed: resource moved; state="moved"; refs: 2a75f07656b742938a5e32cbc08242db
- **73.53s | G2** Entity state changed: resource moved; state="moved"; refs: eba5a3a1d5974be5b1152808d5c113e7
- **73.53s | G2** Entity state changed: resource moved; state="moved"; refs: d2ea2da456d940489a45508f245157f7
- **73.80s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 794059463cdc4c409eb3a7e5fdec9976
- **73.80s | G2** Entity state changed: resource missing; state="missing"; refs: 7f59e2f3558745789c25f84810ab7797
- **80.55s | G4** Inputs released during interruption; refs: 179d3945abd0411db1c9078393f57406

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
| B-06 | Historical comparison compatibility | Missing evidence | B-04 | INSUFFICIENT_EVIDENCE |

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 2, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `retained_stale`; classification duration: `64.611s`; investigation duration this resume: `537.469s`; cumulative investigation duration: `537.468s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1248.643s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-01 | incomplete | incomplete | 185.759 | 200.0 |  |
| V887-01 | complete | complete | 158.894 | 200.0 |  |
| V887-04 | incomplete | incomplete | 77.133 | 200.0 |  |
| V889-05 | incomplete | incomplete | 115.682 | 200.0 |  |
| V10-02 | deferred | None | N/A | N/A |  |
| V10-03 | deferred | None | N/A | N/A |  |

Codex reported 6 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited



## Analysis quality and limits

Deterministic G1-G6 findings were refreshed after the completed Codex investigation; classification and issue results are retained for continuity but require a targeted refresh.
V887-01 was revalidated after the validator began accepting the exact 32-character trace event IDs already present in its evidence. Classification remains retained-stale because G1-G6 deterministic finding logic changed after Stage 2.
