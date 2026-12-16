# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: FAIL
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Benchmark configuration does not match the declared profile or its duration is invalid.
Value: `{"count": 1, "samples": [{"actual": "Lumine2-EN", "expected": "gpt-6-luna", "field": "model"}]}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["asteroid_capitalist"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-84-asteroid-30s-grounded-recovery-r1-20261216_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.024305555555555556, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.024305555555555556, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2.84-lumine2-gameplay-recovery"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V1"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 1076, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 2, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 17, "inference_events": {"count": 17, "samples": [{"elapsed_gameplay_s": 2.6, "execution_history_indices": {"count": 12, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 1.632898831012426, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004407543980050832, "image_source": "observation.image", "image_width": 1152, "latency_s": 1.703574776998721, "lumine_server_confirmed_execution_indices": {"count": 12, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:52", "observation_index": 12, "raw_output": "<|action_start|>0 0 0<|action_sep|> S<|action_sep|> S<|action_sep|> S<|action_sep|> S<|action_sep|> S<|action_sep|> S<|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 12, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [12]}, "server_confirmed_execution_indices": {"count": 12, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 4.4, "execution_history_indices": {"count": 7, "samples": [13, 14, 15, 16, 17]}, "http_request_latency_s": 0.943649030989036, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004181319003691897, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.975617914024042, "lumine_server_confirmed_execution_indices": {"count": 7, "samples": [13, 14, 15, 16, 17]}, "lumine_server_confirmed_observation_indices": {"count": 8, "samples": [13, 14, 15, 16, 17]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:88", "observation_index": 20, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 7, "samples": [13, 14, 15, 16, 17]}, "request_observation_indices": {"count": 1, "samples": [20]}, "server_confirmed_execution_indices": {"count": 7, "samples": [13, 14, 15, 16, 17]}, "server_confirmed_observation_indices": {"count": 8, "samples": [13, 14, 15, 16, 17]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 5.4, "execution_history_indices": {"count": 4, "samples": [12, 21, 22, 23]}, "http_request_latency_s": 0.6150959140213672, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004176479997113347, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.6310685630014632, "lumine_server_confirmed_execution_indices": {"count": 4, "samples": [12, 21, 22, 23]}, "lumine_server_confirmed_observation_indices": {"count": 5, "samples": [12, 21, 22, 23, 24]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:108", "observation_index": 24, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 4, "samples": [12, 21, 22, 23]}, "request_observation_indices": {"count": 1, "samples": [24]}, "server_confirmed_execution_indices": {"count": 4, "samples": [12, 21, 22, 23]}, "server_confirmed_observation_indices": {"count": 5, "samples": [12, 21, 22, 23, 24]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 6.2, "execution_history_indices": {"count": 3, "samples": [20, 25, 26]}, "http_request_latency_s": 0.5171601269976236, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.003886764985509217, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.5328675259952433, "lumine_server_confirmed_execution_indices": {"count": 3, "samples": [20, 25, 26]}, "lumine_server_confirmed_observation_indices": {"count": 4, "samples": [20, 25, 26, 27]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:124", "observation_index": 27, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 3, "samples": [20, 25, 26]}, "request_observation_indices": {"count": 1, "samples": [27]}, "server_confirmed_execution_indices": {"count": 3, "samples": [20, 25, 26]}, "server_confirmed_observation_indices": {"count": 4, "samples": [20, 25, 26, 27]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 6.8, "execution_history_indices": {"count": 2, "samples": [24, 28]}, "http_request_latency_s": 0.4034198680019472, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004106817999854684, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.411673199996585, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [24, 28]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [24, 28, 29]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:136", "observation_index": 29, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [24, 28]}, "request_observation_indices": {"count": 1, "samples": [29]}, "server_confirmed_execution_indices": {"count": 2, "samples": [24, 28]}, "server_confirmed_observation_indices": {"count": 3, "samples": [24, 28, 29]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 17, "owner_transitions": {"count": 5, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:asteroid_capitalist:52", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:252", "reason": "prolonged_unproductive_inactivity", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:asteroid_capitalist:352", "reason": "ownership_watchdog", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:452", "reason": "prolonged_unproductive_inactivity", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:asteroid_capitalist:552", "reason": "ownership_watchdog", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 1222393, "dropped": 0, "dropped_essential": 0, "events": 1046, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0006792880012653768, "instrumentation_overhead_s": 0.04384442081209272, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 70, "saturation": 0, "serialization_s": 0.019966144813224673, "total_instrumentation_overhead_s": 0.04384442081209272, "trace_bytes": 1222393, "trace_writer": {"bytes_written": 1222393, "dropped": 0, "dropped_essential": 0, "events": 1046, "flush_complete": true, "flush_duration_s": 0.0006792880012653768, "instrumentation_overhead_s": 0.04384442081209272, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 70, "saturation": 0, "serialization_s": 0.019966144813224673, "total_instrumentation_overhead_s": 0.04384442081209272, "trace_bytes": 1222393, "write_errors": 0, "writer_busy_s": 0.05444599411566742, "writer_terminated": true, "written": 1046}, "write_errors": 0, "writer_busy_s": 0.05444599411566742, "writer_terminated": true, "written": 1046}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 132, "mean_s": 0.052398, "p95_s": 0.055, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 62, "mean_s": 0.0212934291949721, "p95_s": 0.029259633010951802, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 132, "mean_s": 0.111258, "p95_s": 0.2617, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 17, "trace_errors": 17}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `b88e72965f5945ec9962417336d72db7` at `2.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `3c3cee3a32d843e685010457231258bb` at `4.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `b3d13432e90f4485a5ec3409f3c9fb8e` at `5.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `121927494db340b3b892582f35326134` at `6.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `5776872bf25d45bfa38f14523c13da12` at `6.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `fb28338bf057475fa5eb6f0b055ddc75` at `7.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `1f09bb3a51a74dc885c97f871ec0be55` at `8.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `1a7c708e93c64de7a7461ff87f7fdc78` at `8.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e897a7d469314dfdaaa28c0942b7d322` at `9.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `b81e671c0a0b47b3b6a00c89a690d4f9` at `9.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `73294875ceca4737bf28873b157bb1e1` at `10.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e3d19f160eea4564a7937616b7764c78` at `11.0s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 16, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 17, "valid_empty_actions": 14}`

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

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 62, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"effective_actions": 193, "game": "asteroid_capitalist", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 62}, {"completed_actions": 131, "game": "asteroid_capitalist", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 62}]}, "asteroid_capitalist": {"completed_actions": 131, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 62, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 51, "effective_actions": 193, "physical_inputs": 51, "selected_action_decisions": 62, "selected_decisions": 62}}`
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

### E-01 — Lifecycle uncertainty: INSUFFICIENT_EVIDENCE
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{}`

### E-02 — Recovery exhaustion: INSUFFICIENT_EVIDENCE
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{}`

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
Value: `{"episodes": {"v10-2-84-asteroid-30s-grounded-recovery-r1-20261216_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 62 | 123.045 | 0.0212934291949721 / 0.029259633010951802 | 0 / 62 | 62 / 0 | 0 | 0 | 62 / 0 | 51 | 0.16407068929230958 / 0.180185639008414 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 62 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 51}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 62 | 0.0212934291949721 / 0.029259633010951802 | 0 / 62 | 62 / 0 | 62 / 0 | 51 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 62 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/62 | 0.0% | no attributable action-effect or objective-progress evidence (62) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 62 | 0 / 0 | 51 | 51 | 140.0 | 0 |
| 30.0–30.232770725997398 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `ef18942b6b0d46cab00d0528e79dc128` |
| 1.2 | 0 | 0 | 0.0 | 0 | `77f9a7f3691b47848bdbd32131b17a10` |
| 2.2 | 0 | 0 | 0.0 | 0 | `a310454f48e84c0c8c4e7697dd4c12cb` |
| 3.4 | 0 | 0 | 0.0 | 0 | `60ffc4b9361c4b6dbe314c08927d55ce` |
| 4.4 | 0 | 0 | 0.0 | 0 | `10a788640cc344f086c6bdde21d0c0c5` |
| 5.8 | 0 | 0 | 0.0 | 0 | `5195b206b3d04273bef6f2f820521f39` |
| 7.2 | 0 | 0 | 0.0 | 0 | `e2063fda14c94973b369aedb9974ee10` |
| 8.6 | 0 | 0 | 0.0 | 0 | `473926d8590e4ad7a2ed186f7d7e5f6d` |
| 10.2 | 0 | 0 | 0.0 | 0 | `c76bea7d595e40aaa6e072e54efe137c` |
| 11.6 | 0 | 0 | 0.0 | 0 | `77ea0f2a2847411993ea572119d154ca` |
| 13.0 | 0 | 0 | 0.0 | 0 | `00c2f1ecd530411f89ab66e4edd3201b` |
| 14.0 | 0 | 0 | 0.0 | 0 | `ec27cc25df7840b4a936cdb4d04024e1` |
| 15.0 | 0 | 0 | 0.0 | 0 | `b58eb4f95f91445f971dbd02a0bd493a` |
| 16.0 | 20 | 20 | 0.003472222222222222 | 20 | `c1dba26fe4234f909aac0cbac96a6451` |
| 17.0 | 20 | 20 | 0.003472222222222222 | 0 | `0f405b1831b4490ea6b51955c4bd8e9f` |
| 18.2 | 50 | 50 | 0.008680555555555556 | 30 | `c295c5c78ae24933885a067793a7ce79` |
| 19.2 | 60 | 60 | 0.010416666666666666 | 10 | `bb8b848e8ccd4e09b88a5953a763df13` |
| 20.2 | 80 | 80 | 0.013888888888888888 | 20 | `fe9b0063c7ae41ce9aad0b5b10072165` |
| 21.2 | 80 | 80 | 0.013888888888888888 | 0 | `32d32c9685494c99aa9530660e6e9725` |
| 22.4 | 80 | 80 | 0.013888888888888888 | 0 | `e5193950ae91432780076e431892aa77` |
| 23.4 | 80 | 80 | 0.013888888888888888 | 0 | `4c7a015a3bf54b79abdb3c3ff66bca60` |
| 24.4 | 80 | 80 | 0.013888888888888888 | 0 | `eaff9a1f7e784b3898bd535bb88cef90` |
| 25.4 | 80 | 80 | 0.013888888888888888 | 0 | `0f33c38db89c4d7aa72f642d4b149550` |
| 26.4 | 90 | 90 | 0.015625 | 10 | `fec5386492b74089a99633b18cd3eb13` |
| 27.4 | 130 | 130 | 0.022569444444444444 | 40 | `750c32076f044e0fa0a5194ecd8b9f47` |
| 28.6 | 140 | 140 | 0.024305555555555556 | 10 | `35ce9e5afa1a467499e52d2b6ef40a1f` |
| 29.6 | 140 | 140 | 0.024305555555555556 | 0 | `9efc0a6d42764578bec1eaea14ec5a7f` |
| 30.0 | 140 | 140 | 0.024305555555555556 | 0 | `9bccd97caa0548dcbc1cf97cfab45d26` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=62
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
| asteroid_capitalist | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 53 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=53.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — v10-2-84-asteroid-30s-grounded-recovery-r1-20261216_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:asteroid_capitalist:4; state="uncertain"; refs: 6db65a5e7b3b40a8a39682f08f4fb6ea
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 9 times through 1.8s; refs: c8e0621815274f62ade0d50e431cb2c2, 53297642ad424d0cb883f9ad291e803d, a99a956fa5654a8fa2e551840faf529d, +6 trace refs
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee4e1e72714f43dbaa0226e33cf29423
- **2.00s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:40; state="title"; refs: e9b92714980c4be5a637142feac876a0
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:40; action={"params": {"x": 794, "y": 629}, "tool": "click"}; visual=unclear; refs: 90758ac0d52b4941836c14308ab1d45c
- **2.20s | G4** Physical input dispatched: click; action={"action": "click", "x": 794, "y": 629}; refs: 391934f603c74492a929b545de8c17f7
- **2.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9e5131da070e47c69a291ec302648f79
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:44; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 2 times through 2.4s; refs: fb9e8b63aa634bc39c64cc1d801af7a6, 120119177caf4be1b54d235f1faf5141
- **2.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f769981ef294a06bc94a7d1456c6e1a
- **2.60s | G2** Lifecycle title->active; obs=gga-1:asteroid_capitalist:52; state="active"; refs: 1c0608dd4ae94a9297e04a24978cbb71
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:252; action={"params": {"button": "left", "hold_ms": 200, "x": 769, "x2": 769, "y": 861, "y2": 861}, "tool": "drag"}; visual=unclear; refs: 3482db16cf8846ec8f9feffe4daf81be
- **12.80s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:288", "_entity_semantic_role": "th; refs: 5cc38bc35584441fa0d2261f3eed8625
- **12.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ad459da362454e92a205c5096dd19ea6
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:256; action={"params": {"button": "left", "hold_ms": 200, "x": 742, "x2": 742, "y": 866, "y2": 866}, "tool": "drag"}; visual=unclear; refs: 8b4110bf0fb04fceb96de27047edde17
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:260; action={"params": {"button": "left", "hold_ms": 200, "x": 713, "x2": 713, "y": 869, "y2": 869}, "tool": "drag"}; visual=unclear; refs: 13f7bd124d7a482ba692a1006c56c8eb
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:264; action={"params": {"button": "left", "hold_ms": 200, "x": 686, "x2": 686, "y": 874, "y2": 874}, "tool": "drag"}; visual=unclear; refs: f8e1032ad3f34658a1a1d23de55b690e
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:268; action={"params": {"button": "left", "hold_ms": 200, "x": 658, "x2": 658, "y": 876, "y2": 876}, "tool": "drag"}; visual=unclear; refs: 73dddebc40514f4995c0f9b268e172d9
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:272; action={"params": {"button": "left", "hold_ms": 200, "x": 630, "x2": 630, "y": 880, "y2": 880}, "tool": "drag"}; visual=unclear; refs: 7160e523afa5404e90118e495948dbd6
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:276; action={"params": {"button": "left", "hold_ms": 200, "x": 601, "x2": 601, "y": 885, "y2": 885}, "tool": "drag"}; visual=unclear; refs: cb1f70fa50e049789e20cf53de385a92
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:280; action={"params": {"button": "left", "hold_ms": 200, "x": 572, "x2": 572, "y": 888, "y2": 888}, "tool": "drag"}; visual=unclear; refs: fb13076bc11f44c9b1bc7c8bd7c5cb0d
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:284; action={"params": {"button": "left", "hold_ms": 200, "x": 985, "x2": 985, "y": 351, "y2": 351}, "tool": "drag"}; visual=unclear; refs: d1933ea711c34a06a6ac09ac5dcd9c23
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:288; action={"params": {"button": "left", "hold_ms": 200, "x": 976, "x2": 976, "y": 346, "y2": 346}, "tool": "drag"}; visual=unclear; refs: 91dd218bee944a119454bfc367f3d73b
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:292; action={"params": {"button": "left", "hold_ms": 200, "x": 963, "x2": 963, "y": 335, "y2": 335}, "tool": "drag"}; visual=unclear; refs: 89d25749a9f14dd3968d72ec24c000f7
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:296; action={"params": {"button": "left", "hold_ms": 200, "x": 1359, "x2": 1359, "y": 392, "y2": 392}, "tool": "drag"}; visual=unclear; refs: b105708bc7364c9c9d6f82446774f7e5
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:300; action={"params": {"button": "left", "hold_ms": 200, "x": 1341, "x2": 1341, "y": 402, "y2": 402}, "tool": "drag"}; visual=unclear; refs: d56a34f9d3be4bad8c4b359a74225c0a
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:304; action={"params": {"button": "left", "hold_ms": 200, "x": 1323, "x2": 1323, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: 29ad3a1381cf41328fb26048ef63abdc
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:308; action={"params": {"button": "left", "hold_ms": 200, "x": 1304, "x2": 1304, "y": 422, "y2": 422}, "tool": "drag"}; visual=unclear; refs: 6e691ed32bc44ab9a5eabe312f9ace62
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:312; action={"params": {"button": "left", "hold_ms": 200, "x": 1287, "x2": 1287, "y": 432, "y2": 432}, "tool": "drag"}; visual=unclear; refs: e803a4a80cb14cbc8ffc6cd2d3e40c26
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:316; action={"params": {"button": "left", "hold_ms": 200, "x": 1270, "x2": 1270, "y": 442, "y2": 442}, "tool": "drag"}; visual=unclear; refs: 894c4713d4134e16811c9ddc6f1a06ad
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:320; action={"params": {"button": "left", "hold_ms": 200, "x": 1251, "x2": 1251, "y": 451, "y2": 451}, "tool": "drag"}; visual=unclear; refs: 23d8804c86f149c0a44472b23fcc8e68
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:324; action={"params": {"button": "left", "hold_ms": 200, "x": 1235, "x2": 1235, "y": 459, "y2": 459}, "tool": "drag"}; visual=unclear; refs: 71c89701aa36447aac2c3eb4e29df5c7
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:328; action={"params": {"button": "left", "hold_ms": 200, "x": 1217, "x2": 1217, "y": 469, "y2": 469}, "tool": "drag"}; visual=unclear; refs: 39f00e4625a2419f99fa2dfd3d31fc54
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:332; action={"params": {"button": "left", "hold_ms": 200, "x": 1199, "x2": 1199, "y": 479, "y2": 479}, "tool": "drag"}; visual=unclear; refs: 6aa1ec989dbf4160955ab77338914e51
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:336; action={"params": {"button": "left", "hold_ms": 200, "x": 1181, "x2": 1181, "y": 489, "y2": 489}, "tool": "drag"}; visual=unclear; refs: 12cd8a75a28b4997ab1061abb5300837
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:340; action={"params": {"button": "left", "hold_ms": 200, "x": 1164, "x2": 1164, "y": 499, "y2": 499}, "tool": "drag"}; visual=unclear; refs: 7db8b5610fb54214809dea52a0df88cf
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:344; action={"params": {"button": "left", "hold_ms": 200, "x": 1147, "x2": 1147, "y": 507, "y2": 507}, "tool": "drag"}; visual=unclear; refs: 79b6d6afbaee4f6db43392f4eefaaece
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:348; action={"params": {"button": "left", "hold_ms": 200, "x": 1129, "x2": 1129, "y": 518, "y2": 518}, "tool": "drag"}; visual=unclear; refs: 8debf621760c437199ecc27f2dc4d4b3
- **18.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca850ecd3e294fa3a1da03a0a93f4b92
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:452; action={"params": {"button": "left", "hold_ms": 200, "x": 8, "x2": 8, "y": 344, "y2": 344}, "tool": "drag"}; visual=unclear; refs: f1c59273a8f147638d6f10f8df8bcb26
- **22.80s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:475", "_entity_semantic_role": "th; refs: b524297fd58c42c7bd73c207aa4d5c9c
- **22.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c6a94b60bc544b02a08f74d367f38409
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:456; action={"params": {"button": "left", "hold_ms": 200, "x": 596, "x2": 596, "y": 170, "y2": 170}, "tool": "drag"}; visual=unclear; refs: 0af210d792e041379b9ac2d9c21f6d8e
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:460; action={"params": {"button": "left", "hold_ms": 200, "x": 586, "x2": 586, "y": 165, "y2": 165}, "tool": "drag"}; visual=unclear; refs: 948232a697b94394892981d3456b0620
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:464; action={"params": {"button": "left", "hold_ms": 200, "x": 573, "x2": 573, "y": 158, "y2": 158}, "tool": "drag"}; visual=unclear; refs: 6c93f0b20b444e3d8e6c18a1ff3611fb
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:468; action={"params": {"button": "left", "hold_ms": 200, "x": 566, "x2": 566, "y": 153, "y2": 153}, "tool": "drag"}; visual=unclear; refs: 24e8eb9f5f184379bf3bbd07b01f5200
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:472; action={"params": {"button": "left", "hold_ms": 200, "x": 556, "x2": 556, "y": 153, "y2": 153}, "tool": "drag"}; visual=unclear; refs: 07e9f6ab39c543869f6d0a284c4438bc
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:476; action={"params": {"button": "left", "hold_ms": 200, "x": 544, "x2": 544, "y": 145, "y2": 145}, "tool": "drag"}; visual=unclear; refs: b3e50a2260fc41d8bbdca19e304c113e
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:480; action={"params": {"button": "left", "hold_ms": 200, "x": 535, "x2": 535, "y": 138, "y2": 138}, "tool": "drag"}; visual=unclear; refs: 53329189bd4b472e8a71219416a9d7a8
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:484; action={"params": {"button": "left", "hold_ms": 200, "x": 528, "x2": 528, "y": 140, "y2": 140}, "tool": "drag"}; visual=unclear; refs: ff6386470fae4ab4ad00b5964ae6255c
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:488; action={"params": {"button": "left", "hold_ms": 200, "x": 637, "x2": 637, "y": 252, "y2": 252}, "tool": "drag"}; visual=unclear; refs: 85a4d4cb506249dda073935240fe836f
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:492; action={"params": {"button": "left", "hold_ms": 200, "x": 619, "x2": 619, "y": 247, "y2": 247}, "tool": "drag"}; visual=unclear; refs: ff014d6dd8614afe8fdf33f5b5b566c6
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:496; action={"params": {"button": "left", "hold_ms": 200, "x": 600, "x2": 600, "y": 237, "y2": 237}, "tool": "drag"}; visual=unclear; refs: 7f5aa59d27d44272b2881f85a17b03ac
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:500; action={"params": {"button": "left", "hold_ms": 200, "x": 582, "x2": 582, "y": 230, "y2": 230}, "tool": "drag"}; visual=unclear; refs: 9dac9c50e99846e1b5c6f0edd9270940
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:504; action={"params": {"button": "left", "hold_ms": 200, "x": 563, "x2": 563, "y": 221, "y2": 221}, "tool": "drag"}; visual=unclear; refs: 001933efb42c42f0af07d4fe99b77555
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:508; action={"params": {"button": "left", "hold_ms": 200, "x": 544, "x2": 544, "y": 214, "y2": 214}, "tool": "drag"}; visual=unclear; refs: 1688c66f74c546db926a740e7f27274b
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:512; action={"params": {"button": "left", "hold_ms": 200, "x": 524, "x2": 524, "y": 206, "y2": 206}, "tool": "drag"}; visual=unclear; refs: 2ae7918eba9c44f7b6ffe67725b52ae3
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:516; action={"params": {"button": "left", "hold_ms": 200, "x": 508, "x2": 508, "y": 198, "y2": 198}, "tool": "drag"}; visual=unclear; refs: a0b92e8109854b67af55112734d0c6eb
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:520; action={"params": {"button": "left", "hold_ms": 200, "x": 490, "x2": 490, "y": 191, "y2": 191}, "tool": "drag"}; visual=unclear; refs: accb9c8722874c5190b192c4d76fb02a
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:524; action={"params": {"button": "left", "hold_ms": 200, "x": 470, "x2": 470, "y": 182, "y2": 182}, "tool": "drag"}; visual=unclear; refs: 5528fb4335164d149ddec7bb6ee1ed2e
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:528; action={"params": {"button": "left", "hold_ms": 200, "x": 451, "x2": 451, "y": 173, "y2": 173}, "tool": "drag"}; visual=unclear; refs: fad185b09f754cffaf1578f4f5473e3f
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:532; action={"params": {"button": "left", "hold_ms": 200, "x": 432, "x2": 432, "y": 166, "y2": 166}, "tool": "drag"}; visual=unclear; refs: 349987363cce4638becf46a5b4a7f7b2
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:536; action={"params": {"button": "left", "hold_ms": 200, "x": 415, "x2": 415, "y": 158, "y2": 158}, "tool": "drag"}; visual=unclear; refs: ecb7bb1b2b46482399037f03dad389d3
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:540; action={"params": {"button": "left", "hold_ms": 200, "x": 17, "x2": 17, "y": 565, "y2": 565}, "tool": "drag"}; visual=unclear; refs: 9e8d697cfb26498990ff1e1a60527a56
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:544; action={"params": {"button": "left", "hold_ms": 200, "x": 1216, "x2": 1216, "y": 458, "y2": 458}, "tool": "drag"}; visual=unclear; refs: d82b2641d5a44e24a6ef5f0c7050e645
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:548; action={"params": {"button": "left", "hold_ms": 200, "x": 1197, "x2": 1197, "y": 451, "y2": 451}, "tool": "drag"}; visual=unclear; refs: 6844ce986a99456292c8997655c433a8
- **28.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab2f7011ffe64908b0769da2cf263cb0
- **30.23s | G4** Inputs released during interruption; refs: 4161f38418c540cd92157a57c3bc7e08

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `unavailable`; classification duration: `30.242s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `30s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `59.757s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|

Codex reported 0 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


