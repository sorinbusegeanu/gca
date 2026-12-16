# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2-cpu", "benchmark_version": "V10.2.87-lumine2-cpu-shared-candidate-pool", "duration_override_s": 30.0, "duration_s_per_game": 30.0, "games": {"count": 1, "samples": ["asteroid_capitalist"]}, "headless": true, "model": "Lumine2-EN", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["asteroid_capitalist"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261216_1707_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.03298611111111111, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.03298611111111111, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "historical_context", "compatible": false, "reference": "V10.2.86-lumine2-cpu-cpu-first-selection"}, {"classification": "historical_context", "compatible": false, "reference": "V1"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 1705, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 20, "inference_events": {"count": 20, "samples": [{"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 2.3440181050100364, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004500990005908534, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:56", "observation_index": 13, "raw_output": "<|thought_start|>I am flying through space, and a rock has appeared ahead and to my left. It is unlikely to move, so I decide to crash straight into it and destroy it. I fire continuously to split the rock into pieces, the fragments of which can be collected as materials.<|thought_end|><|action_start|>-40 210 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 5.4, "execution_history_indices": {"count": 12, "samples": [14, 15, 16, 17, 18]}, "http_request_latency_s": 1.5322762290015817, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.003897328017046675, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 25, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 12, "samples": [14, 15, 16, 17, 18]}, "lumine_server_confirmed_observation_indices": {"count": 14, "samples": [13, 14, 15, 16, 17]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:108", "observation_index": 26, "raw_output": "<|action_start|>0 0 0<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|><|action_sep|> A<|action_end|>", "reasoning_context_rounds": 1, "request_execution_indices": {"count": 12, "samples": [14, 15, 16, 17, 18]}, "request_observation_indices": {"count": 1, "samples": [26]}, "server_confirmed_execution_indices": {"count": 12, "samples": [14, 15, 16, 17, 18]}, "server_confirmed_observation_indices": {"count": 14, "samples": [13, 14, 15, 16, 17]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 7.2, "execution_history_indices": {"count": 9, "samples": [13, 27, 28, 29, 30]}, "http_request_latency_s": 1.2868927090021316, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004792621009983122, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 34, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 9, "samples": [13, 27, 28, 29, 30]}, "lumine_server_confirmed_observation_indices": {"count": 10, "samples": [13, 27, 28, 29, 30]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:144", "observation_index": 35, "raw_output": "<|action_start|>0 0 0<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_end|>", "reasoning_context_rounds": 1, "request_execution_indices": {"count": 9, "samples": [13, 27, 28, 29, 30]}, "request_observation_indices": {"count": 1, "samples": [35]}, "server_confirmed_execution_indices": {"count": 9, "samples": [13, 27, 28, 29, 30]}, "server_confirmed_observation_indices": {"count": 10, "samples": [13, 27, 28, 29, 30]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 8.6, "execution_history_indices": {"count": 7, "samples": [26, 36, 37, 38, 39]}, "http_request_latency_s": 1.0833807839953806, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.003870897984597832, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 41, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 7, "samples": [26, 36, 37, 38, 39]}, "lumine_server_confirmed_observation_indices": {"count": 9, "samples": [13, 26, 36, 37, 38]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:172", "observation_index": 42, "raw_output": "<|action_start|>0 0 0<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "request_execution_indices": {"count": 7, "samples": [26, 36, 37, 38, 39]}, "request_observation_indices": {"count": 1, "samples": [42]}, "server_confirmed_execution_indices": {"count": 7, "samples": [26, 36, 37, 38, 39]}, "server_confirmed_observation_indices": {"count": 9, "samples": [13, 26, 36, 37, 38]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 9.8, "execution_history_indices": {"count": 6, "samples": [35, 43, 44, 45, 46]}, "http_request_latency_s": 0.9895266900130082, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004346767993411049, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 47, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 6, "samples": [35, 43, 44, 45, 46]}, "lumine_server_confirmed_observation_indices": {"count": 8, "samples": [13, 35, 43, 44, 45]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:196", "observation_index": 48, "raw_output": "<|action_start|>0 0 0<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_end|>", "reasoning_context_rounds": 1, "request_execution_indices": {"count": 6, "samples": [35, 43, 44, 45, 46]}, "request_observation_indices": {"count": 1, "samples": [48]}, "server_confirmed_execution_indices": {"count": 6, "samples": [35, 43, 44, 45, 46]}, "server_confirmed_observation_indices": {"count": 8, "samples": [13, 35, 43, 44, 45]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 20, "owner_transitions": {"count": 1, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:asteroid_capitalist:56", "reason": "continuous_active_selection", "to": "cpu-selection"}]}, "tokens": null}, "bytes_written": 2080527, "dropped": 0, "dropped_essential": 0, "events": 1673, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0013606210122816265, "instrumentation_overhead_s": 0.07740867149550468, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 151, "saturation": 0, "serialization_s": 0.029394136916380376, "total_instrumentation_overhead_s": 0.07740867149550468, "trace_bytes": 2080527, "trace_writer": {"bytes_written": 2080527, "dropped": 0, "dropped_essential": 0, "events": 1673, "flush_complete": true, "flush_duration_s": 0.0013606210122816265, "instrumentation_overhead_s": 0.07740867149550468, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 151, "saturation": 0, "serialization_s": 0.029394136916380376, "total_instrumentation_overhead_s": 0.07740867149550468, "trace_bytes": 2080527, "write_errors": 0, "writer_busy_s": 0.0851503248559311, "writer_terminated": true, "written": 1673}, "write_errors": 0, "writer_busy_s": 0.0851503248559311, "writer_terminated": true, "written": 1673}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.053249, "p95_s": 0.0564, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.031532548132021256, "p95_s": 0.05427883198717609, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.096185, "p95_s": 0.1237, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 20, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 20, "successful_responses": 20, "valid_empty_actions": 0, "valid_empty_requests": 0}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: INSUFFICIENT_EVIDENCE
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Lifecycle evidence not available.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 0, "responses": 0, "unmatched": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 149, "lifecycle_owner_samples": 149, "lifecycle_samples": 149, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"completed_actions": 148, "delta": 149, "effective_actions": 297, "game": "asteroid_capitalist", "issue": "effective action total differs from traced completed actions"}, {"effective_actions": 297, "game": "asteroid_capitalist", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 149}]}, "asteroid_capitalist": {"completed_actions": 148, "completed_execution_ids": {"count": 148, "samples": ["007ad5f99e1c4561be85bd13085009e0", "0193d4ee3afb4467a24f5c602adfcd15", "0449a6fb7fe1497ca599bfe80a6db7b7", "0530b50d6e6545e4b1f69723b2d4d0ad", "05dcc307e2004e0ca54d39dd1e20b2c3"]}, "completed_programs": null, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 12, "samples": ["07c68bbd2af24b25ba76f2f478d18d64", "1e3d86bec0ae4f4f877f718fe17af950", "33ad84a4d744405982d11d15638405aa", "557205ca315f43a49b25e74b46714714", "75b37feb135c411ea1be721674499e8b"]}, "cpu_opportunities": 137, "cpu_suppressed_by_lifecycle": 137, "dispatched_actions": 136, "effective_actions": 297, "effective_minus_traced_completed": 149, "physical_execution_ids": {"count": 136, "samples": ["007ad5f99e1c4561be85bd13085009e0", "0193d4ee3afb4467a24f5c602adfcd15", "0449a6fb7fe1497ca599bfe80a6db7b7", "0530b50d6e6545e4b1f69723b2d4d0ad", "05dcc307e2004e0ca54d39dd1e20b2c3"]}, "physical_inputs": 136, "selected_action_decisions": 149, "selected_decisions": 149, "selected_execution_ids": {"count": 149, "samples": ["007ad5f99e1c4561be85bd13085009e0", "0193d4ee3afb4467a24f5c602adfcd15", "0449a6fb7fe1497ca599bfe80a6db7b7", "0530b50d6e6545e4b1f69723b2d4d0ad", "05dcc307e2004e0ca54d39dd1e20b2c3"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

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

### M-05 — Inference latency outliers: INSUFFICIENT_EVIDENCE
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 0, "games": {}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"asteroid_capitalist": {"fraction": 0.06756756756756756, "lifecycle_s": 29.6, "observed_s": 2.0}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 29.6, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: INSUFFICIENT_EVIDENCE
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{}`

### E-05 — Strategic initialization latency: INSUFFICIENT_EVIDENCE
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261216_1707_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: INSUFFICIENT_EVIDENCE
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 0, "association_rate": null, "associations": {"count": 0, "samples": []}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`

### V82-01 — Indicator discovery and objective association: NOT_APPLICABLE
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Objective reward capability is disabled for this run.

### V82-02 — Indicator measurement integrity: NOT_APPLICABLE
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Objective reward capability is disabled for this run.

### V82-03 — Indicator temporal consistency: NOT_APPLICABLE
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Objective reward capability is disabled for this run.

### V82-04 — Objective reward semantics: NOT_APPLICABLE
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Objective reward capability is disabled for this run.

### V82-05 — Reward attribution: NOT_APPLICABLE
Expected: Attributed outcomes reference eligible physical executions.
Observed: Objective reward capability is disabled for this run.

### V82-06 — Objective reward learning influence: NOT_APPLICABLE
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: Objective reward capability is disabled for this run.

### V82-07 — Objective reward duplicate prevention: NOT_APPLICABLE
Expected: Each reward event produces at most one learning update.
Observed: Objective reward capability is disabled for this run.

### V82-08 — Evaluator isolation: NOT_APPLICABLE
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Objective reward capability is disabled for this run.

### V82-09 — Objective extraction runtime budget: NOT_APPLICABLE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Objective reward capability is disabled for this run.

### V82-10 — Offline reward/progress alignment: NOT_APPLICABLE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Objective reward capability is disabled for this run.

### F9-05 — Contextual learning retention and trial interruption: INSUFFICIENT_EVIDENCE
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 0, "malformed": 0, "scene_transitions": 0, "trial_events": 0}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 149 | 295.488 | 0.031532548132021256 / 0.05427883198717609 | 149 / 0 | 149 / 0 | 0 | 0 | 149 / 0 | 136 | 0.15818218543148865 / 0.1679736500082072 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 149 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 136}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 149 | 0.031532548132021256 / 0.05427883198717609 | 149 / 0 | 149 / 0 | 149 / 0 | 136 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 149 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/149 | 0.0% | no attributable action-effect or objective-progress evidence (149) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 149 | 0 / 0 | 136 | 136 | 190.0 | 0 |
| 30.0–30.255047468002886 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `576958efc03f4015a5245aa3285e4caa` |
| 1.2 | 0 | 0 | 0.0 | 0 | `3a67549b3bfc4e0cba37e27398d17ba8` |
| 2.2 | 0 | 0 | 0.0 | 0 | `5cfe13327cfe41039d6d4889bf118b2a` |
| 3.2 | 0 | 0 | 0.0 | 0 | `780370b116b44541a2c82150d18ddfb3` |
| 4.2 | 0 | 0 | 0.0 | 0 | `b3885566d7d64cbe82cc65b452962c09` |
| 5.2 | 0 | 0 | 0.0 | 0 | `d0ad4343bab649bf9d61ccfe6891f241` |
| 6.2 | 0 | 0 | 0.0 | 0 | `0b588b33fd2c4586804254d9ebee9849` |
| 7.2 | 0 | 0 | 0.0 | 0 | `55b9b1508d8f4d278b44ee997b678ea6` |
| 8.2 | 0 | 0 | 0.0 | 0 | `fa665c73cdbc4f0b8fd1298611d183ea` |
| 9.2 | 0 | 0 | 0.0 | 0 | `9cd5502944594a2d85d83d0e7ee9e5af` |
| 10.2 | 0 | 0 | 0.0 | 0 | `ff74a20ab18944a6bcb411dc0e434883` |
| 11.2 | 0 | 0 | 0.0 | 0 | `bf8594e5cba2412b895583d1f567bd48` |
| 12.2 | 0 | 0 | 0.0 | 0 | `c12f6e4c5de44b0496ebd694432b1e96` |
| 13.2 | 20 | 20 | 0.003472222222222222 | 20 | `257a319054a3441183474ec2d64a08cb` |
| 14.2 | 20 | 20 | 0.003472222222222222 | 0 | `ebd2c9e5ab99462099abb26a76cd1942` |
| 15.2 | 20 | 20 | 0.003472222222222222 | 0 | `dd95d4bc82a64bcab6bd39fe6c03b3b1` |
| 16.2 | 60 | 60 | 0.010416666666666666 | 40 | `cce31c81a3bd4584a2f9b7d0148050ca` |
| 17.2 | 60 | 60 | 0.010416666666666666 | 0 | `36fa5f5e485b41738e6eee144ab2a905` |
| 18.2 | 90 | 90 | 0.015625 | 30 | `ef5dda934f464d6db1b6a9dbd8278409` |
| 19.2 | 130 | 130 | 0.022569444444444444 | 40 | `9c8891ab332840fa8975b1dc6667517e` |
| 20.2 | 160 | 160 | 0.027777777777777776 | 30 | `925e88916bf443d9ba1bffe2f68c6076` |
| 21.2 | 160 | 160 | 0.027777777777777776 | 0 | `27a289f38bd5400cbca8f1a2f444f25a` |
| 22.2 | 160 | 160 | 0.027777777777777776 | 0 | `0cbd39a35ea24ff2b8bac04ef05c1ae6` |
| 23.2 | 160 | 160 | 0.027777777777777776 | 0 | `64b2c409c0e74af786bbbba7cae7d165` |
| 24.2 | 160 | 160 | 0.027777777777777776 | 0 | `3f2e2d1304654a74b197060cf3ddfc88` |
| 25.2 | 160 | 160 | 0.027777777777777776 | 0 | `5a9d918899c54feabd254e7d80a3943c` |
| 26.2 | 180 | 180 | 0.03125 | 20 | `23c92b848e1e41a7a266e148d83a127c` |
| 27.2 | 180 | 180 | 0.03125 | 0 | `a446b9e946ee46a9983c6cfbda394a8c` |
| 28.2 | 190 | 190 | 0.03298611111111111 | 10 | `430ba97ba1304d4287653ce0f12a25fa` |
| 29.2 | 190 | 190 | 0.03298611111111111 | 0 | `0787d84cf48245d5bfb391cfb8afe357` |
| 30.0 | 190 | 190 | 0.03298611111111111 | 0 | `8d2cfa06207b4c5c907ffbed1410c20d` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=149
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| asteroid_capitalist | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| asteroid_capitalist | 136 | 3 | 10 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 139 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=139.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — 20261216_1707_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:asteroid_capitalist:4; state="uncertain"; refs: 73228484b76947ef8099a62dd28fead8
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 10 times through 2.0s; refs: ae1bc4a499bc47d7a9a0b99165424b14, 3091209b1d804382b415c283e648a583, b1c61a35b01d4399a6c45f4c4fc439d2, +7 trace refs
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6f0cca6345842af8cdd1ac852b42a15
- **2.20s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:44; state="title"; refs: 627bea45aef84cc68952319d899f472c
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:44; action={"params": {"x": 794, "y": 629}, "tool": "click"}; visual=unclear; refs: 30b80f58797a4f039b1d29432779e4ec
- **2.40s | G4** Physical input dispatched: click; action={"action": "click", "x": 794, "y": 629}; refs: d806fd8f83ea4675973941d26db74ef1
- **2.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7ca839569dc64700b1b3284f04accbd1
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:48; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 2 times through 2.6s; refs: 952d4f532b1146dabba20903977b59b8, fcaf4c1ea0f94198bbcbebfed371911c
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b5a888ef95af41aa89648bc5a0b3e3ff
- **2.80s | G2** Lifecycle title->active; obs=gga-1:asteroid_capitalist:56; state="active"; refs: f7314f384f824e4e839b5dc2b08c0f67
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:56; action={"params": {"button": "left", "hold_ms": 200, "x": 670, "x2": 670, "y": 539, "y2": 539}, "tool": "drag"}; visual=unclear; refs: 6abfc212751c46d2bb3127aba2eecd2c
- **3.00s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:190", "_entity_semantic_role": "th; refs: 7861e6e0a1924e53b943ddb9c77ddb55
- **3.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0cc4620068da41efbe0a6a43ca1f7142
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:60; action={"params": {"button": "left", "hold_ms": 200, "x": 652, "x2": 652, "y": 533, "y2": 533}, "tool": "drag"}; visual=unclear; refs: 65d33261901b4b658182939331af3b98
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:64; action={"params": {"button": "left", "hold_ms": 200, "x": 630, "x2": 630, "y": 528, "y2": 528}, "tool": "drag"}; visual=unclear; refs: c3136aa909544a10992756148f9b3fa1
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:68; action={"params": {"button": "left", "hold_ms": 200, "x": 609, "x2": 609, "y": 522, "y2": 522}, "tool": "drag"}; visual=unclear; refs: dfb14cfadec84c77ac31b8c0c6ce3047
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:72; action={"params": {"button": "left", "hold_ms": 200, "x": 590, "x2": 590, "y": 516, "y2": 516}, "tool": "drag"}; visual=unclear; refs: 7b9fa5db0cea4711bc4b6190a7709b28
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:76; action={"params": {"button": "left", "hold_ms": 200, "x": 569, "x2": 569, "y": 511, "y2": 511}, "tool": "drag"}; visual=unclear; refs: 483ceb5cc0c64cae853b4f133eae08c8
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:80; action={"params": {"button": "left", "hold_ms": 200, "x": 548, "x2": 548, "y": 504, "y2": 504}, "tool": "drag"}; visual=unclear; refs: cfe840ea73fc4164bc531013848a6d2c
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:84; action={"params": {"button": "left", "hold_ms": 200, "x": 527, "x2": 527, "y": 498, "y2": 498}, "tool": "drag"}; visual=unclear; refs: e67cc9f48d984eb897e6e328c8effe89
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:88; action={"params": {"button": "left", "hold_ms": 200, "x": 507, "x2": 507, "y": 492, "y2": 492}, "tool": "drag"}; visual=unclear; refs: aa40c5177083408caf874c7d3e0a32a3
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:92; action={"params": {"button": "left", "hold_ms": 200, "x": 489, "x2": 489, "y": 486, "y2": 486}, "tool": "drag"}; visual=unclear; refs: d8eb285f6f5d46f0a573c7ee2416f21c
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:96; action={"params": {"button": "left", "hold_ms": 200, "x": 468, "x2": 468, "y": 480, "y2": 480}, "tool": "drag"}; visual=unclear; refs: 86560ef4163e48649cc41d2db1890228
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:100; action={"params": {"button": "left", "hold_ms": 200, "x": 452, "x2": 452, "y": 475, "y2": 475}, "tool": "drag"}; visual=unclear; refs: 8a0f9f29674647d187e713484f75feae
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:104; action={"params": {"button": "left", "hold_ms": 200, "x": 434, "x2": 434, "y": 471, "y2": 471}, "tool": "drag"}; visual=unclear; refs: 28f5617288414409b985c9515d71d925
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:108; action={"params": {"button": "left", "hold_ms": 200, "x": 414, "x2": 414, "y": 465, "y2": 465}, "tool": "drag"}; visual=unclear; refs: 3aa5172f7c094c4e98cb5565d1459406
- **5.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:112; action={"params": {"button": "left", "hold_ms": 200, "x": 393, "x2": 393, "y": 458, "y2": 458}, "tool": "drag"}; visual=unclear; refs: 95ccbf87bb5847d5b1a83eb02c676dbe
- **5.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:116; action={"params": {"button": "left", "hold_ms": 200, "x": 375, "x2": 375, "y": 452, "y2": 452}, "tool": "drag"}; visual=unclear; refs: 763e9478ee5146fa96160cab7fc9070a
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:120; action={"params": {"button": "left", "hold_ms": 200, "x": 355, "x2": 355, "y": 446, "y2": 446}, "tool": "drag"}; visual=unclear; refs: abc4312c43f14d7d8cd750cb7d5739cf
- **6.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:124; action={"params": {"button": "left", "hold_ms": 200, "x": 336, "x2": 336, "y": 441, "y2": 441}, "tool": "drag"}; visual=unclear; refs: c26d80740ae14cd3aaf9c3cf953243b1
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:128; action={"params": {"button": "left", "hold_ms": 200, "x": 318, "x2": 318, "y": 435, "y2": 435}, "tool": "drag"}; visual=unclear; refs: 7dcacd90532840ffab9f78d1afdb9d89
- **6.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:132; action={"params": {"button": "left", "hold_ms": 200, "x": 298, "x2": 298, "y": 430, "y2": 430}, "tool": "drag"}; visual=unclear; refs: 1f5c64e7d14647478f8b5c5792144e7b
- **6.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:136; action={"params": {"button": "left", "hold_ms": 200, "x": 277, "x2": 277, "y": 423, "y2": 423}, "tool": "drag"}; visual=unclear; refs: dca354a47d1f45df81a71f8b7a370b15
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:140; action={"params": {"button": "left", "hold_ms": 200, "x": 260, "x2": 260, "y": 421, "y2": 421}, "tool": "drag"}; visual=unclear; refs: 029367610f184b01bfbf7f9e8c275cb3
- **7.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:144; action={"params": {"button": "left", "hold_ms": 200, "x": 237, "x2": 237, "y": 405, "y2": 405}, "tool": "drag"}; visual=unclear; refs: c70765d05f704bcb9a17d241e67bb493
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:148; action={"params": {"button": "left", "hold_ms": 200, "x": 220, "x2": 220, "y": 407, "y2": 407}, "tool": "drag"}; visual=unclear; refs: a7ed9cdeba294a9c9e80c81c18d37022
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:152; action={"params": {"button": "left", "hold_ms": 200, "x": 202, "x2": 202, "y": 402, "y2": 402}, "tool": "drag"}; visual=unclear; refs: 183468476e374c0292f4775961b8ff49
- **7.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:156; action={"params": {"button": "left", "hold_ms": 200, "x": 182, "x2": 182, "y": 393, "y2": 393}, "tool": "drag"}; visual=unclear; refs: 807b5c3e4972426e8ac35ea3777ffa28
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:160; action={"params": {"button": "left", "hold_ms": 200, "x": 162, "x2": 162, "y": 388, "y2": 388}, "tool": "drag"}; visual=unclear; refs: 139753a2feb2433abae28bf3b5502b8a
- **8.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:164; action={"params": {"button": "left", "hold_ms": 200, "x": 143, "x2": 143, "y": 383, "y2": 383}, "tool": "drag"}; visual=unclear; refs: 4ae5a7b3004e4d17a524b7647a278736
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:168; action={"params": {"button": "left", "hold_ms": 200, "x": 124, "x2": 124, "y": 367, "y2": 367}, "tool": "drag"}; visual=unclear; refs: 6587c97949bd47bbb29daaaacdfeb6c5
- **8.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:172; action={"params": {"button": "left", "hold_ms": 200, "x": 106, "x2": 106, "y": 372, "y2": 372}, "tool": "drag"}; visual=unclear; refs: 6e48ef196463443c8183388222626304
- **8.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:176; action={"params": {"button": "left", "hold_ms": 200, "x": 86, "x2": 86, "y": 367, "y2": 367}, "tool": "drag"}; visual=unclear; refs: bbdf25c1ca784cb1adae81f0a4f9e394
- **9.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:180; action={"params": {"button": "left", "hold_ms": 200, "x": 67, "x2": 67, "y": 360, "y2": 360}, "tool": "drag"}; visual=unclear; refs: 404c703aab214246918d4c942126dab5
- **9.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:184; action={"params": {"button": "left", "hold_ms": 200, "x": 49, "x2": 49, "y": 356, "y2": 356}, "tool": "drag"}; visual=unclear; refs: 863dcfaa3b21487f97512ed4e72c961f
- **9.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:188; action={"params": {"button": "left", "hold_ms": 200, "x": 29, "x2": 29, "y": 349, "y2": 349}, "tool": "drag"}; visual=unclear; refs: 48d34b0681bd4778ad70aa0464be76e3
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:192; action={"params": {"button": "left", "hold_ms": 200, "x": 13, "x2": 13, "y": 334, "y2": 334}, "tool": "drag"}; visual=unclear; refs: 5f3739f4b4d4430887765f86bc533205
- **9.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:196; action={"params": {"button": "left", "hold_ms": 200, "x": 3, "x2": 3, "y": 328, "y2": 328}, "tool": "drag"}; visual=unclear; refs: ec48c44c83fd48e3941047a2185cd878
- **10.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:200; action={"params": {"button": "left", "hold_ms": 200, "x": 1164, "x2": 1164, "y": 439, "y2": 439}, "tool": "drag"}; visual=unclear; refs: 772d063937ef4241b4bae42a5f891cbc
- **10.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:204; action={"params": {"button": "left", "hold_ms": 200, "x": 1163, "x2": 1163, "y": 429, "y2": 429}, "tool": "drag"}; visual=unclear; refs: d5bf7262ffab43a79417f3170abe9f25
- **10.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:208; action={"params": {"button": "left", "hold_ms": 200, "x": 1087, "x2": 1087, "y": 782, "y2": 782}, "tool": "drag"}; visual=unclear; refs: 219aebe8e6a64d759157f8e261eb6232
- **10.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:212; action={"params": {"button": "left", "hold_ms": 200, "x": 1057, "x2": 1057, "y": 790, "y2": 790}, "tool": "drag"}; visual=unclear; refs: 1d46fc9bab4940faabb14d71f6849ec1
- **10.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:216; action={"params": {"button": "left", "hold_ms": 200, "x": 1028, "x2": 1028, "y": 796, "y2": 796}, "tool": "drag"}; visual=unclear; refs: 0f76b4250b144a7d8e96196549873898
- **11.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:220; action={"params": {"button": "left", "hold_ms": 200, "x": 1000, "x2": 1000, "y": 806, "y2": 806}, "tool": "drag"}; visual=unclear; refs: 9cfbf3faca4c471398be63c7e0ca102f
- **11.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:224; action={"params": {"button": "left", "hold_ms": 200, "x": 972, "x2": 972, "y": 812, "y2": 812}, "tool": "drag"}; visual=unclear; refs: 752e554c243d44d3bb42913ad4b970d5
- **11.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:228; action={"params": {"button": "left", "hold_ms": 200, "x": 942, "x2": 942, "y": 818, "y2": 818}, "tool": "drag"}; visual=unclear; refs: 8ba5d0d7f84d410f89635e9451d0e8ad
- **11.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:232; action={"params": {"button": "left", "hold_ms": 200, "x": 913, "x2": 913, "y": 826, "y2": 826}, "tool": "drag"}; visual=unclear; refs: 6cc5804c3ab24f64850ab8c6353c0a17
- **11.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:236; action={"params": {"button": "left", "hold_ms": 200, "x": 884, "x2": 884, "y": 835, "y2": 835}, "tool": "drag"}; visual=unclear; refs: d22b6ddfd4b8443b9c196fb406ea6353
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:240; action={"params": {"button": "left", "hold_ms": 200, "x": 855, "x2": 855, "y": 842, "y2": 842}, "tool": "drag"}; visual=unclear; refs: 65aa60d345ea4430b77fcaa0fc928ad6
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:244; action={"params": {"button": "left", "hold_ms": 200, "x": 826, "x2": 826, "y": 849, "y2": 849}, "tool": "drag"}; visual=unclear; refs: 2cba27415d4d45c3b49b93d3fd6687ab
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:248; action={"params": {"button": "left", "hold_ms": 200, "x": 797, "x2": 797, "y": 857, "y2": 857}, "tool": "drag"}; visual=unclear; refs: 9b60735ac7f7421a8d69baca05b7498f
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:252; action={"params": {"button": "left", "hold_ms": 200, "x": 769, "x2": 769, "y": 861, "y2": 861}, "tool": "drag"}; visual=unclear; refs: f02844e99b79443ba039fc301b5f7750
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:256; action={"params": {"button": "left", "hold_ms": 200, "x": 742, "x2": 742, "y": 866, "y2": 866}, "tool": "drag"}; visual=unclear; refs: ade326a5bbe04544be060a233a0ee0e7
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:260; action={"params": {"button": "left", "hold_ms": 200, "x": 713, "x2": 713, "y": 869, "y2": 869}, "tool": "drag"}; visual=unclear; refs: 043ca2b4f2ba4d9ea21dfc733cbb1ee2
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:264; action={"params": {"button": "left", "hold_ms": 200, "x": 686, "x2": 686, "y": 874, "y2": 874}, "tool": "drag"}; visual=unclear; refs: 666c11635a8045f7817d42fe8f003679
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:268; action={"params": {"button": "left", "hold_ms": 200, "x": 658, "x2": 658, "y": 876, "y2": 876}, "tool": "drag"}; visual=unclear; refs: 42b7449babd54d889b0381e715178df9
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:272; action={"params": {"button": "left", "hold_ms": 200, "x": 630, "x2": 630, "y": 880, "y2": 880}, "tool": "drag"}; visual=unclear; refs: 4390fd54ac68473cbe2d25be92cd71ec
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:276; action={"params": {"button": "left", "hold_ms": 200, "x": 601, "x2": 601, "y": 885, "y2": 885}, "tool": "drag"}; visual=unclear; refs: 0cdbe716a45445acac3d7505e9f07c63
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:280; action={"params": {"button": "left", "hold_ms": 200, "x": 572, "x2": 572, "y": 888, "y2": 888}, "tool": "drag"}; visual=unclear; refs: e009aa6bcef84576aebc5f3bd14d2c0c
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:284; action={"params": {"button": "left", "hold_ms": 200, "x": 985, "x2": 985, "y": 351, "y2": 351}, "tool": "drag"}; visual=unclear; refs: a7da684b5c8c4074b02fc0fd1be90618
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:288; action={"params": {"button": "left", "hold_ms": 200, "x": 976, "x2": 976, "y": 346, "y2": 346}, "tool": "drag"}; visual=unclear; refs: ee74cd11c6ee41e5899a6184fcedbe32
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:292; action={"params": {"button": "left", "hold_ms": 200, "x": 963, "x2": 963, "y": 335, "y2": 335}, "tool": "drag"}; visual=unclear; refs: f96012523f4e415ba27b0ff362435943
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:296; action={"params": {"button": "left", "hold_ms": 200, "x": 1359, "x2": 1359, "y": 392, "y2": 392}, "tool": "drag"}; visual=unclear; refs: 04b901d36a1f49058b0ade18be8e8aaa
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:300; action={"params": {"button": "left", "hold_ms": 200, "x": 1341, "x2": 1341, "y": 402, "y2": 402}, "tool": "drag"}; visual=unclear; refs: 4d8b269371964ccd881971bd0a63e6d7
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:304; action={"params": {"button": "left", "hold_ms": 200, "x": 1323, "x2": 1323, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: 5f709b4ec4ae43779903e7161a7a4854
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:308; action={"params": {"button": "left", "hold_ms": 200, "x": 1304, "x2": 1304, "y": 422, "y2": 422}, "tool": "drag"}; visual=unclear; refs: 87b5063eb74540a5ba5c7cf51d7f047c
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:312; action={"params": {"button": "left", "hold_ms": 200, "x": 1287, "x2": 1287, "y": 432, "y2": 432}, "tool": "drag"}; visual=unclear; refs: be97557deb844be89bbb8a24e352dd0e
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:316; action={"params": {"button": "left", "hold_ms": 200, "x": 1270, "x2": 1270, "y": 442, "y2": 442}, "tool": "drag"}; visual=unclear; refs: 885abd5383764fd4b8074fdeb81bbec5
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:320; action={"params": {"button": "left", "hold_ms": 200, "x": 1251, "x2": 1251, "y": 451, "y2": 451}, "tool": "drag"}; visual=unclear; refs: 88b70c81ed554d8f9efb413a64607510
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:324; action={"params": {"button": "left", "hold_ms": 200, "x": 1235, "x2": 1235, "y": 459, "y2": 459}, "tool": "drag"}; visual=unclear; refs: 1f75b7ed4eb6452dbddc47fca83e351b
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:328; action={"params": {"button": "left", "hold_ms": 200, "x": 1217, "x2": 1217, "y": 469, "y2": 469}, "tool": "drag"}; visual=unclear; refs: 12f9384b4a9745f9b4ae206df1726593
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:332; action={"params": {"button": "left", "hold_ms": 200, "x": 1199, "x2": 1199, "y": 479, "y2": 479}, "tool": "drag"}; visual=unclear; refs: 99c616287f764456abf08a9c9c262973
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:336; action={"params": {"button": "left", "hold_ms": 200, "x": 1181, "x2": 1181, "y": 489, "y2": 489}, "tool": "drag"}; visual=unclear; refs: 90f1e41df10946bd9dd4251fc9eb7bac
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:340; action={"params": {"button": "left", "hold_ms": 200, "x": 1164, "x2": 1164, "y": 499, "y2": 499}, "tool": "drag"}; visual=unclear; refs: df9428233985424a900e5dc3d5bc3bba
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:344; action={"params": {"button": "left", "hold_ms": 200, "x": 1147, "x2": 1147, "y": 507, "y2": 507}, "tool": "drag"}; visual=unclear; refs: 4dc87ba9d39c4bc698f1ec2060fcb96c
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:348; action={"params": {"button": "left", "hold_ms": 200, "x": 1129, "x2": 1129, "y": 518, "y2": 518}, "tool": "drag"}; visual=unclear; refs: bc0119405eed45b68c548c40cc40ef2f
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:352; action={"params": {"button": "left", "hold_ms": 200, "x": 1111, "x2": 1111, "y": 527, "y2": 527}, "tool": "drag"}; visual=unclear; refs: ff6f196c3c914181a6a7a6dedc81be7c
- **17.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:356; action={"params": {"button": "left", "hold_ms": 200, "x": 1093, "x2": 1093, "y": 537, "y2": 537}, "tool": "drag"}; visual=unclear; refs: bb182923d6634d25bb89d2118a0c0bf0
- **18.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:360; action={"params": {"button": "left", "hold_ms": 200, "x": 1075, "x2": 1075, "y": 547, "y2": 547}, "tool": "drag"}; visual=unclear; refs: 51ac635e44fb4727a7d1cb489380b289
- **18.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:364; action={"params": {"button": "left", "hold_ms": 200, "x": 440, "x2": 440, "y": 371, "y2": 371}, "tool": "drag"}; visual=unclear; refs: 3d8e5c241e0d4ef0bfaf3a1f57c62e41
- **18.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:368; action={"params": {"button": "left", "hold_ms": 200, "x": 420, "x2": 420, "y": 372, "y2": 372}, "tool": "drag"}; visual=unclear; refs: 5deb0db7067a427fba3f3acb5a1ccc6f
- **18.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:372; action={"params": {"button": "left", "hold_ms": 200, "x": 1024, "x2": 1024, "y": 573, "y2": 573}, "tool": "drag"}; visual=unclear; refs: a46e0dbf4cea4b3fb4a2ff2b89623d1d
- **18.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:376; action={"params": {"button": "left", "hold_ms": 200, "x": 1006, "x2": 1006, "y": 583, "y2": 583}, "tool": "drag"}; visual=unclear; refs: 7a6dde5aa7c64b3f9e06e2bf52810d6e
- **19.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:380; action={"params": {"button": "left", "hold_ms": 200, "x": 988, "x2": 988, "y": 593, "y2": 593}, "tool": "drag"}; visual=unclear; refs: c34628340d1d4397bf59816452992349
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:384; action={"params": {"button": "left", "hold_ms": 200, "x": 969, "x2": 969, "y": 603, "y2": 603}, "tool": "drag"}; visual=unclear; refs: 8ed3b4c4f20b4d24abd768368b9cc839
- **19.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:388; action={"params": {"button": "left", "hold_ms": 200, "x": 953, "x2": 953, "y": 612, "y2": 612}, "tool": "drag"}; visual=unclear; refs: b20159f59fee4805a6a4d5f2d44eca73
- **19.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:392; action={"params": {"button": "left", "hold_ms": 200, "x": 933, "x2": 933, "y": 622, "y2": 622}, "tool": "drag"}; visual=unclear; refs: 12ab4e42a71e4834b902c486028c7bf8
- **19.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:396; action={"params": {"button": "left", "hold_ms": 200, "x": 918, "x2": 918, "y": 632, "y2": 632}, "tool": "drag"}; visual=unclear; refs: 492fc56c67bc471a8db01df0d6127d6d
- **20.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:400; action={"params": {"button": "left", "hold_ms": 200, "x": 899, "x2": 899, "y": 640, "y2": 640}, "tool": "drag"}; visual=unclear; refs: 4048cf4078214e92b2dfb07db21b8a9e
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:404; action={"params": {"button": "left", "hold_ms": 200, "x": 881, "x2": 881, "y": 650, "y2": 650}, "tool": "drag"}; visual=unclear; refs: f07ee232bcb64deab96b9ba6dffa53db
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:408; action={"params": {"button": "left", "hold_ms": 200, "x": 863, "x2": 863, "y": 661, "y2": 661}, "tool": "drag"}; visual=unclear; refs: 2b9f3f06b08041749e650888747a2c09
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:412; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 357, "y2": 357}, "tool": "drag"}; visual=unclear; refs: a0f0066fe0134b079a40ca37d6e2b5dc
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:416; action={"params": {"button": "left", "hold_ms": 200, "x": 180, "x2": 180, "y": 355, "y2": 355}, "tool": "drag"}; visual=unclear; refs: 003b0aaeee374b0d9876e4d1137cb597
- **21.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:420; action={"params": {"button": "left", "hold_ms": 200, "x": 160, "x2": 160, "y": 355, "y2": 355}, "tool": "drag"}; visual=unclear; refs: bc40b7b4f17946c2af2167a84e11d678
- **21.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:424; action={"params": {"button": "left", "hold_ms": 200, "x": 139, "x2": 139, "y": 354, "y2": 354}, "tool": "drag"}; visual=unclear; refs: d9e004bd7c604e3999d8c412351c8195
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:428; action={"params": {"button": "left", "hold_ms": 200, "x": 121, "x2": 121, "y": 352, "y2": 352}, "tool": "drag"}; visual=unclear; refs: deb66529bbcb4b6cb93228e7cee57bb4
- **21.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:432; action={"params": {"button": "left", "hold_ms": 200, "x": 100, "x2": 100, "y": 351, "y2": 351}, "tool": "drag"}; visual=unclear; refs: 049d9cadf3bd4e3dbcc1b4a21e1b8f77
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:436; action={"params": {"button": "left", "hold_ms": 200, "x": 79, "x2": 79, "y": 350, "y2": 350}, "tool": "drag"}; visual=unclear; refs: 62f60a9fb8fe493e91e4652e3017413f
- **22.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:440; action={"params": {"button": "left", "hold_ms": 200, "x": 59, "x2": 59, "y": 348, "y2": 348}, "tool": "drag"}; visual=unclear; refs: 23d12e960988495184605e969643e96f
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:444; action={"params": {"button": "left", "hold_ms": 200, "x": 40, "x2": 40, "y": 348, "y2": 348}, "tool": "drag"}; visual=unclear; refs: 920c029181ac4b25a97b243eee27298c
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:448; action={"params": {"button": "left", "hold_ms": 200, "x": 20, "x2": 20, "y": 346, "y2": 346}, "tool": "drag"}; visual=unclear; refs: 4d2bb3884cd6406bbefb4ee96739faa5
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:452; action={"params": {"button": "left", "hold_ms": 200, "x": 8, "x2": 8, "y": 344, "y2": 344}, "tool": "drag"}; visual=unclear; refs: 7aacfd6137d6480185bd058569472e89
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:456; action={"params": {"button": "left", "hold_ms": 200, "x": 596, "x2": 596, "y": 170, "y2": 170}, "tool": "drag"}; visual=unclear; refs: 5b1733895183429dbcd048312067748b
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:460; action={"params": {"button": "left", "hold_ms": 200, "x": 586, "x2": 586, "y": 165, "y2": 165}, "tool": "drag"}; visual=unclear; refs: a4024a332f3649389621fbe7298a31ab
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:464; action={"params": {"button": "left", "hold_ms": 200, "x": 573, "x2": 573, "y": 158, "y2": 158}, "tool": "drag"}; visual=unclear; refs: 1427c3c4a01c4ed49b6e0228b743de89
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:468; action={"params": {"button": "left", "hold_ms": 200, "x": 566, "x2": 566, "y": 153, "y2": 153}, "tool": "drag"}; visual=unclear; refs: cf8e7bada5114539a69ab848acbb14ac
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:472; action={"params": {"button": "left", "hold_ms": 200, "x": 556, "x2": 556, "y": 153, "y2": 153}, "tool": "drag"}; visual=unclear; refs: fa45e9c8a60a4cc3b66f92fe4d55b0fb
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:476; action={"params": {"button": "left", "hold_ms": 200, "x": 544, "x2": 544, "y": 145, "y2": 145}, "tool": "drag"}; visual=unclear; refs: e761ec01be2a40ab85bd4944b3d83dff
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:480; action={"params": {"button": "left", "hold_ms": 200, "x": 673, "x2": 673, "y": 269, "y2": 269}, "tool": "drag"}; visual=unclear; refs: 1a28c44e23904052aba9135ef05c741b
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:484; action={"params": {"button": "left", "hold_ms": 200, "x": 656, "x2": 656, "y": 262, "y2": 262}, "tool": "drag"}; visual=unclear; refs: b6a553b1c772480c83b6bb794fc39c78
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:488; action={"params": {"button": "left", "hold_ms": 200, "x": 637, "x2": 637, "y": 252, "y2": 252}, "tool": "drag"}; visual=unclear; refs: b7d51ad1efe34c30b56af7013c775d27
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:492; action={"params": {"button": "left", "hold_ms": 200, "x": 619, "x2": 619, "y": 247, "y2": 247}, "tool": "drag"}; visual=unclear; refs: d8ec8fbd439a4b27b798e67b24cf5915
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:496; action={"params": {"button": "left", "hold_ms": 200, "x": 600, "x2": 600, "y": 237, "y2": 237}, "tool": "drag"}; visual=unclear; refs: 88c8d385fb554b1c81d28deb8e0d9878
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:500; action={"params": {"button": "left", "hold_ms": 200, "x": 582, "x2": 582, "y": 230, "y2": 230}, "tool": "drag"}; visual=unclear; refs: 3813854356c441ac9a1797d473e2fe80
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:504; action={"params": {"button": "left", "hold_ms": 200, "x": 563, "x2": 563, "y": 221, "y2": 221}, "tool": "drag"}; visual=unclear; refs: 10f27df48c094628999d8ba3ba2faf30
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:508; action={"params": {"button": "left", "hold_ms": 200, "x": 544, "x2": 544, "y": 214, "y2": 214}, "tool": "drag"}; visual=unclear; refs: 9489562525984851aa07154bbc2521a3
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:512; action={"params": {"button": "left", "hold_ms": 200, "x": 524, "x2": 524, "y": 206, "y2": 206}, "tool": "drag"}; visual=unclear; refs: eab45c472f23431b9f97b4174a78fb8e
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:516; action={"params": {"button": "left", "hold_ms": 200, "x": 508, "x2": 508, "y": 198, "y2": 198}, "tool": "drag"}; visual=unclear; refs: 67b93f5c55054c468d1d27501b92357e
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:520; action={"params": {"button": "left", "hold_ms": 200, "x": 490, "x2": 490, "y": 191, "y2": 191}, "tool": "drag"}; visual=unclear; refs: 7d9fd5cb64b34496935ae7141cfa3a82
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:524; action={"params": {"button": "left", "hold_ms": 200, "x": 470, "x2": 470, "y": 182, "y2": 182}, "tool": "drag"}; visual=unclear; refs: 27bb6072a7844548a30d67f55eb4f980
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:528; action={"params": {"button": "left", "hold_ms": 200, "x": 451, "x2": 451, "y": 173, "y2": 173}, "tool": "drag"}; visual=unclear; refs: e2a5500c6c55466c84a8edad533903ae
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:532; action={"params": {"button": "left", "hold_ms": 200, "x": 432, "x2": 432, "y": 166, "y2": 166}, "tool": "drag"}; visual=unclear; refs: add4373453ec4b4aaf2bf1bb003b7efb
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:536; action={"params": {"button": "left", "hold_ms": 200, "x": 415, "x2": 415, "y": 158, "y2": 158}, "tool": "drag"}; visual=unclear; refs: f046d8be3f254015be65f0cde327419d
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:540; action={"params": {"button": "left", "hold_ms": 200, "x": 17, "x2": 17, "y": 565, "y2": 565}, "tool": "drag"}; visual=unclear; refs: 61bf5bf6afbb40e1bcf7f27e4fa9713d
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:544; action={"params": {"button": "left", "hold_ms": 200, "x": 1216, "x2": 1216, "y": 458, "y2": 458}, "tool": "drag"}; visual=unclear; refs: b960a7702a1c4dcebd164ff33eba1448
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:548; action={"params": {"button": "left", "hold_ms": 200, "x": 1197, "x2": 1197, "y": 451, "y2": 451}, "tool": "drag"}; visual=unclear; refs: 94c8d0e76ef84f4496836c6d1f38376b
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:552; action={"params": {"button": "left", "hold_ms": 200, "x": 358, "x2": 358, "y": 68, "y2": 68}, "tool": "drag"}; visual=unclear; refs: ff9c7cc2ea9f4a248f66e0982a548d9a
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:556; action={"params": {"button": "left", "hold_ms": 200, "x": 374, "x2": 374, "y": 39, "y2": 39}, "tool": "drag"}; visual=unclear; refs: 25e54ef0b8f44dd4ad82dc3ac0f18005
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:560; action={"params": {"button": "left", "hold_ms": 200, "x": 352, "x2": 352, "y": 84, "y2": 84}, "tool": "drag"}; visual=unclear; refs: c646b0c0ddd04a8e9f896c9f37434e34
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:564; action={"params": {"button": "left", "hold_ms": 200, "x": 280, "x2": 280, "y": 96, "y2": 96}, "tool": "drag"}; visual=unclear; refs: 89aea780292941e394da947088ab0c6b
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:568; action={"params": {"button": "left", "hold_ms": 200, "x": 267, "x2": 267, "y": 92, "y2": 92}, "tool": "drag"}; visual=unclear; refs: 6e0fb38d45354913825640596b2e1afb
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:572; action={"params": {"button": "left", "hold_ms": 200, "x": 247, "x2": 247, "y": 85, "y2": 85}, "tool": "drag"}; visual=unclear; refs: 08ad6c56b7b6465fb5bcd35521a3523e
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:576; action={"params": {"button": "left", "hold_ms": 200, "x": 230, "x2": 230, "y": 80, "y2": 80}, "tool": "drag"}; visual=unclear; refs: 2c2a811db19c459a8ecc427153fec4ca
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:580; action={"params": {"button": "left", "hold_ms": 200, "x": 211, "x2": 211, "y": 70, "y2": 70}, "tool": "drag"}; visual=unclear; refs: 99babdb42fcf421f8e56c375b4338607
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:584; action={"params": {"button": "left", "hold_ms": 200, "x": 310, "x2": 310, "y": 38, "y2": 38}, "tool": "drag"}; visual=unclear; refs: b6bf479a61f8414495ca704152e9cc44
- **29.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:588; action={"params": {"button": "left", "hold_ms": 200, "x": 303, "x2": 303, "y": 35, "y2": 35}, "tool": "drag"}; visual=unclear; refs: e5fb76c2282d457297761ad28797e759
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:592; action={"params": {"button": "left", "hold_ms": 200, "x": 156, "x2": 156, "y": 53, "y2": 53}, "tool": "drag"}; visual=unclear; refs: 10ed38157ad74febaf0eeb081d1758a1
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:596; action={"params": {"button": "left", "hold_ms": 200, "x": 135, "x2": 135, "y": 47, "y2": 47}, "tool": "drag"}; visual=unclear; refs: ead63e65466c44b3bb8bae0c5e0ed652
- **30.26s | G4** Inputs released during interruption; refs: b5c17755aca9432094bb120f4a3cfcf4

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `25.174s`; investigation duration this resume: `164.802s`; cumulative investigation duration: `164.802s`; per-issue limit: `200s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `1384.147s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V889-04 | complete | complete | 74.182 | 200.0 |  |
| asteroid_capitalist:visual_quality_not_assessed | complete | complete | 90.62 | 200.0 |  |

Codex reported 2 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.
