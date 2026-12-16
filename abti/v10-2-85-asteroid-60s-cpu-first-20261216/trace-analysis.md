# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: FAIL
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Benchmark configuration does not match the declared profile or its duration is invalid.
Value: `{"count": 2, "samples": [{"actual": "Lumine2", "expected": "gpt-6-luna", "field": "model"}, {"actual": 60.0, "duration_override_s": null, "expected": "positive 300/600-second protocol or matching explicit duration_override_s", "field": "duration_s_per_game"}]}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["asteroid_capitalist"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-85-asteroid-60s-cpu-first-20261216_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.07291666666666667, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.07291666666666667, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2.82-lumine2-lifecycle-ownership"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 3659, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 5, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 14, "inference_events": {"count": 14, "samples": [{"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 1.7820713219989557, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004556661995593458, "image_source": "observation.image", "image_width": 1152, "latency_s": 1.8619903379876632, "lumine_server_confirmed_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:56", "observation_index": 13, "raw_output": "<|action_start|>35 -10 0<|action_sep|> S<|action_sep|> S<|action_sep|> S<|action_sep|> S<|action_sep|> S<|action_sep|> S<|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 4.8, "execution_history_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "http_request_latency_s": 1.0924516579834744, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005169865995412692, "image_source": "observation.image", "image_width": 1152, "latency_s": 1.1356054280186072, "lumine_server_confirmed_execution_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "lumine_server_confirmed_observation_indices": {"count": 9, "samples": [14, 15, 16, 17, 18]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:96", "observation_index": 22, "raw_output": "<|action_start|>0 0 0<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "request_observation_indices": {"count": 1, "samples": [22]}, "server_confirmed_execution_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "server_confirmed_observation_indices": {"count": 9, "samples": [14, 15, 16, 17, 18]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 6.2, "execution_history_indices": {"count": 7, "samples": [13, 23, 24, 25, 26]}, "http_request_latency_s": 1.0238275789888576, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004882970999460667, "image_source": "observation.image", "image_width": 1152, "latency_s": 1.05447272802121, "lumine_server_confirmed_execution_indices": {"count": 7, "samples": [13, 23, 24, 25, 26]}, "lumine_server_confirmed_observation_indices": {"count": 8, "samples": [13, 23, 24, 25, 26]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:124", "observation_index": 29, "raw_output": "<|action_start|>0 0 0<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 7, "samples": [13, 23, 24, 25, 26]}, "request_observation_indices": {"count": 1, "samples": [29]}, "server_confirmed_execution_indices": {"count": 7, "samples": [13, 23, 24, 25, 26]}, "server_confirmed_observation_indices": {"count": 8, "samples": [13, 23, 24, 25, 26]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 7.6, "execution_history_indices": {"count": 7, "samples": [22, 30, 31, 32, 33]}, "http_request_latency_s": 1.0394214690022636, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00413812100305222, "image_source": "observation.image", "image_width": 1152, "latency_s": 1.0663319809827954, "lumine_server_confirmed_execution_indices": {"count": 7, "samples": [22, 30, 31, 32, 33]}, "lumine_server_confirmed_observation_indices": {"count": 8, "samples": [22, 30, 31, 32, 33]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:152", "observation_index": 36, "raw_output": "<|action_start|>0 0 0<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 7, "samples": [22, 30, 31, 32, 33]}, "request_observation_indices": {"count": 1, "samples": [36]}, "server_confirmed_execution_indices": {"count": 7, "samples": [22, 30, 31, 32, 33]}, "server_confirmed_observation_indices": {"count": 8, "samples": [22, 30, 31, 32, 33]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 14.0, "execution_history_indices": {"count": 32, "samples": [29, 37, 38, 39, 40]}, "http_request_latency_s": 4.02011316397693, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005251329013844952, "image_source": "observation.image", "image_width": 1152, "latency_s": 4.161554498976329, "lumine_server_confirmed_execution_indices": {"count": 32, "samples": [29, 37, 38, 39, 40]}, "lumine_server_confirmed_observation_indices": {"count": 33, "samples": [29, 37, 38, 39, 40]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:280", "observation_index": 68, "raw_output": "<|action_start|>0 0 0<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 32, "samples": [29, 37, 38, 39, 40]}, "request_observation_indices": {"count": 1, "samples": [68]}, "server_confirmed_execution_indices": {"count": 32, "samples": [29, 37, 38, 39, 40]}, "server_confirmed_observation_indices": {"count": 33, "samples": [29, 37, 38, 39, 40]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 14, "owner_transitions": {"count": 64, "samples": [{"from": "cpu-arbitration", "observation_id": "gga-1:asteroid_capitalist:1092", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:1092", "reason": "continuous_cpu_gameplay", "to": "cpu-proposer"}, {"from": "cpu-proposer", "observation_id": "gga-1:asteroid_capitalist:1092", "reason": "continuous_cpu_proposal", "to": "cpu-arbitration"}, {"from": "cpu-arbitration", "observation_id": "gga-1:asteroid_capitalist:1096", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:1096", "reason": "continuous_cpu_gameplay", "to": "cpu-proposer"}]}, "tokens": null}, "bytes_written": 4323211, "dropped": 0, "dropped_essential": 0, "events": 3599, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0022879409953020513, "instrumentation_overhead_s": 0.14298869908088818, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 290, "saturation": 0, "serialization_s": 0.05727154482156038, "total_instrumentation_overhead_s": 0.14298869908088818, "trace_bytes": 4323211, "trace_writer": {"bytes_written": 4323211, "dropped": 0, "dropped_essential": 0, "events": 3599, "flush_complete": true, "flush_duration_s": 0.0022879409953020513, "instrumentation_overhead_s": 0.14298869908088818, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 290, "saturation": 0, "serialization_s": 0.05727154482156038, "total_instrumentation_overhead_s": 0.14298869908088818, "trace_bytes": 4323211, "write_errors": 0, "writer_busy_s": 0.1714418102055788, "writer_terminated": true, "written": 3599}, "write_errors": 0, "writer_busy_s": 0.1714418102055788, "writer_terminated": true, "written": 3599}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 288, "mean_s": 0.053518, "p95_s": 0.0685, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 288, "mean_s": 0.030359233367865574, "p95_s": 0.03328709400375374, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 288, "mean_s": 0.095071, "p95_s": 0.1137, "threshold_s": 2.0}`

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
Value: `{"completed_requests": 0, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 14, "valid_empty_actions": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 288, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 1, "samples": [{"effective_actions": 531, "game": "asteroid_capitalist", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 276}]}, "asteroid_capitalist": {"completed_actions": 271, "completed_programs": 12, "completed_without_physical_dispatch": 0, "cpu_opportunities": 288, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 263, "effective_actions": 531, "physical_inputs": 368, "selected_action_decisions": 276, "selected_decisions": 288}}`
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 12, "interrupted": 4, "started": 16}, "terminal_executions": 12}`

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
Value: `{"episodes": {"v10-2-85-asteroid-60s-cpu-first-20261216_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 288 | 286.597 | 0.030359233367865574 / 0.03328709400375374 | 0 / 285 | 285 / 0 | 0 | 0 | 285 / 0 | 248 | 0.16783332428329356 / 0.18444723298307508 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 285 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 247, "lumine2": 3, "lumine2-cpu-arbitration": 1}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 288 | 0.030359233367865574 / 0.03328709400375374 | 0 / 285 | 285 / 0 | 285 / 0 | 248 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 285 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/285 | 0.0% | no attributable action-effect or objective-progress evidence (285) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 144 | 0 / 0 | 236 | 128 | 240.0 | 0 |
| 30.0–60.0 | 144 | 0 / 0 | 132 | 119 | 180.0 | 0 |
| 60.0–60.29366445200867 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `dd79406c41614f98a0b39daa59163349` |
| 1.2 | 0 | 0 | 0.0 | 0 | `a6f7181f4a0b490eb8aef0462e5527c6` |
| 2.2 | 0 | 0 | 0.0 | 0 | `a3363796ae22404cb0d19731bd2642a1` |
| 3.4 | 0 | 0 | 0.0 | 0 | `a73c5fa5a6f242d4a096de4c25655ccd` |
| 4.4 | 0 | 0 | 0.0 | 0 | `516b5d18e3e54e798c60588c45c9d4cd` |
| 5.4 | 0 | 0 | 0.0 | 0 | `5111f47253fd42d790f0ac847ca9ac6f` |
| 6.4 | 0 | 0 | 0.0 | 0 | `e7ace72614834932ad6f2946ba33fffc` |
| 7.4 | 0 | 0 | 0.0 | 0 | `dc9db7fdc24c450cb5025800d66cada9` |
| 8.4 | 0 | 0 | 0.0 | 0 | `e40008f04a504cf2aa38bf26a4d6a3e4` |
| 9.4 | 0 | 0 | 0.0 | 0 | `ff046904bd5b4c0a8d0fa0dcf78da8d7` |
| 10.4 | 0 | 0 | 0.0 | 0 | `38dc106eff404a5485f05ac1171cd492` |
| 11.4 | 0 | 0 | 0.0 | 0 | `5dc3fee28f234185b4d51cc07f6bcacb` |
| 12.4 | 20 | 20 | 0.003472222222222222 | 20 | `744228a7dbea44bab0bb67e2969b2b98` |
| 13.4 | 40 | 40 | 0.006944444444444444 | 20 | `4d3194214728467f894b6ddec433d1a9` |
| 14.6 | 40 | 40 | 0.006944444444444444 | 0 | `cbd3bbae3b264738b5978bb32934c6b2` |
| 15.6 | 60 | 60 | 0.010416666666666666 | 20 | `8799df32298c476981883cd9b96bcc54` |
| 16.6 | 80 | 80 | 0.013888888888888888 | 20 | `72e5271260524226906596ece696796d` |
| 17.6 | 80 | 80 | 0.013888888888888888 | 0 | `963bb255fd764d31921a3d66dc4a5f96` |
| 18.8 | 110 | 110 | 0.019097222222222224 | 30 | `2af2113aeeb24ee588ddddb76ac6fd95` |
| 19.8 | 150 | 150 | 0.026041666666666668 | 40 | `bd6c0fba306242ac874962492f3ddc63` |
| 20.8 | 150 | 150 | 0.026041666666666668 | 0 | `1ee051646f5b4531b359cd94e6a4196c` |
| 21.8 | 180 | 180 | 0.03125 | 30 | `2dd3fb1ad52344329cc7dd6061c1f22b` |
| 22.8 | 180 | 180 | 0.03125 | 0 | `76454d3b010d4a3896cb472c9c1f4c87` |
| 23.8 | 210 | 210 | 0.036458333333333336 | 30 | `2696b6d3d7c344d697e97528c4f9d4ef` |
| 25.0 | 210 | 210 | 0.036458333333333336 | 0 | `1a2ef1f45e384c72bc27c6526fa620fe` |
| 26.0 | 230 | 230 | 0.03993055555555555 | 20 | `ed00c28d093444ca972cf2e406d9238b` |
| 27.0 | 230 | 230 | 0.03993055555555555 | 0 | `754d1de56c4341d2b325c0231a4000d2` |
| 28.2 | 240 | 240 | 0.041666666666666664 | 10 | `cb8fc26cabe64e6b975626ea88aeda75` |
| 29.2 | 240 | 240 | 0.041666666666666664 | 0 | `48080fa7014d4027b2f00bc9d382e0bc` |
| 30.2 | 240 | 240 | 0.041666666666666664 | 0 | `f57b6ddd9aee403ab9191364600c9a69` |
| 31.2 | 240 | 240 | 0.041666666666666664 | 0 | `8c58c62d591a4cbea71fb818db293e90` |
| 32.2 | 240 | 240 | 0.041666666666666664 | 0 | `9d9f2e98290b49fc8e17cb2be2224b8e` |
| 33.2 | 240 | 240 | 0.041666666666666664 | 0 | `9404f7f3996d476ebeadc6b8ffaee10e` |
| 34.4 | 240 | 240 | 0.041666666666666664 | 0 | `9f803a324268408c969952da523e6356` |
| 35.4 | 240 | 240 | 0.041666666666666664 | 0 | `b010b5472ffb4e8db944b5dbb5f8abf3` |
| 36.4 | 260 | 260 | 0.04513888888888889 | 20 | `4f05d392797b4be88a9a9606c64cca03` |
| 37.4 | 270 | 270 | 0.046875 | 10 | `c8bead6901664b609b20680994ad21ff` |
| 38.6 | 270 | 270 | 0.046875 | 0 | `6dfdac4bc88649ab967bd0de5339abb2` |
| 39.6 | 270 | 270 | 0.046875 | 0 | `fd04bf6cf8db4687beaa8ce74f34246e` |
| 40.6 | 270 | 270 | 0.046875 | 0 | `481e6050191f427581ade94f9617a4bf` |
| 41.6 | 280 | 280 | 0.04861111111111111 | 10 | `42667f3c11a0413b9af22777a13cba41` |
| 42.6 | 280 | 280 | 0.04861111111111111 | 0 | `6b01e0c36552403796538b4edb1eaa07` |
| 43.6 | 290 | 290 | 0.050347222222222224 | 10 | `304df8eab5d6477a99e42cd80b7af150` |
| 44.8 | 290 | 290 | 0.050347222222222224 | 0 | `9367cfe695a04f668f53604e29c1e101` |
| 45.8 | 290 | 290 | 0.050347222222222224 | 0 | `c491fa7029e84d5cb6a80b37b71adadd` |
| 46.8 | 290 | 290 | 0.050347222222222224 | 0 | `ef9e6665b54c43ec81a6cd7ad0abf3f0` |
| 47.8 | 290 | 290 | 0.050347222222222224 | 0 | `92a86e7709604208a037d2976acb626f` |
| 49.0 | 300 | 300 | 0.052083333333333336 | 10 | `123fc5cab3c74e76897e69d19e9abce9` |
| 50.0 | 310 | 310 | 0.05381944444444445 | 10 | `8eee506d55c34c64b9a2b90ea779f802` |
| 51.0 | 310 | 310 | 0.05381944444444445 | 0 | `50ec48fe12c344c5ae057793e761768c` |
| 52.0 | 320 | 320 | 0.05555555555555555 | 10 | `0ccaddd2e6f34803a237e003f6b789bf` |
| 53.0 | 350 | 350 | 0.06076388888888889 | 30 | `e6a3ba89ddfd4c20b9ae24e495ae3d58` |
| 54.0 | 360 | 360 | 0.0625 | 10 | `05158ee2dfdb486f8758c1ab35814e0f` |
| 55.2 | 380 | 380 | 0.06597222222222222 | 20 | `d96e42bc3d2746e3a4db854524ce664f` |
| 56.2 | 420 | 420 | 0.07291666666666667 | 40 | `f17e283cb5464b10b5d419ce5ed56e28` |
| 57.2 | 420 | 420 | 0.07291666666666667 | 0 | `a7a466b1b82d43d5a16066f678abb2fe` |
| 58.4 | 420 | 420 | 0.07291666666666667 | 0 | `115ad41df364438ca21b99e3cdd94d2e` |
| 59.4 | 420 | 420 | 0.07291666666666667 | 0 | `9e12ce1f3e074a44955ae60ac909e6b0` |
| 60.0 | 420 | 420 | 0.07291666666666667 | 0 | `548dce3403d94fc9b6e654240c6a849d` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=285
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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 278 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=278.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — v10-2-85-asteroid-60s-cpu-first-20261216_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:asteroid_capitalist:4; state="uncertain"; refs: ea6a628314844988bba51d551ee5dbf3
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 10 times through 2.0s; refs: 0abe49dcd66744c4a1697b8367482a71, bd47ce4e09c94f688eeec6f452c74f80, 8f07f1d6196f48d493341683f46d988e, +7 trace refs
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c33920affaf4caab2c8633f58b9f164
- **2.20s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:44; state="title"; refs: f5839612bf6d4f27ba8eb1453f477559
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:44; action={"params": {"x": 794, "y": 629}, "tool": "click"}; visual=unclear; refs: 09af8ec27b3d433089b4102e15db95cf
- **2.40s | G4** Physical input dispatched: click; action={"action": "click", "x": 794, "y": 629}; refs: c03c8659184e421f9f0f4942b97ee7ec
- **2.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0fe511fd6be04faa85ecca7b96c43d5b
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:48; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 2 times through 2.6s; refs: e338b81cbe1c4ac0a1e86be53c1e3a4e, a61d52fcbf3b4f429ad0c336348f5f06
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97b202bad37d484dbc1c461d710b3f9e
- **2.80s | G2** Lifecycle title->active; obs=gga-1:asteroid_capitalist:56; state="active"; refs: 85881463af424041812c5a2d700c8440
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:56; action={"params": {"button": "left", "hold_ms": 200, "x": 670, "x2": 670, "y": 539, "y2": 539}, "tool": "drag"}; visual=unclear; refs: 461bff8091284dfa828ff9b67fb43957
- **3.20s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:190", "_entity_semantic_role": "th; refs: 5fe9b5fbce4c4f5cb28eff76fd36f89a
- **3.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6644d61d2a5f4af884d33899786e6ac5
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:64; action={"params": {"button": "left", "hold_ms": 200, "x": 633, "x2": 633, "y": 528, "y2": 528}, "tool": "drag"}; visual=unclear; refs: 9d43c16824fe41e0a8b9f11240212d89
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:68; action={"params": {"button": "left", "hold_ms": 200, "x": 612, "x2": 612, "y": 522, "y2": 522}, "tool": "drag"}; visual=unclear; refs: b04d89b781c941d68c2589ba530a86fc
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:72; action={"params": {"button": "left", "hold_ms": 200, "x": 591, "x2": 591, "y": 517, "y2": 517}, "tool": "drag"}; visual=unclear; refs: a72d4055a96e49f79f1528e2e7b9cb30
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:76; action={"params": {"button": "left", "hold_ms": 200, "x": 570, "x2": 570, "y": 511, "y2": 511}, "tool": "drag"}; visual=unclear; refs: e72f27975f4247249f9e2e1f8f6c8506
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:80; action={"params": {"button": "left", "hold_ms": 200, "x": 549, "x2": 549, "y": 504, "y2": 504}, "tool": "drag"}; visual=unclear; refs: 13410705c81b43feb6648d1bcbab6487
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:84; action={"params": {"button": "left", "hold_ms": 200, "x": 528, "x2": 528, "y": 498, "y2": 498}, "tool": "drag"}; visual=unclear; refs: 86cc82e2058c4cc29ae56bdcc831bc41
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:88; action={"params": {"button": "left", "hold_ms": 200, "x": 508, "x2": 508, "y": 493, "y2": 493}, "tool": "drag"}; visual=unclear; refs: ad273bab2c8741dbbc4bae0332f2c8a6
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:92; action={"params": {"button": "left", "hold_ms": 200, "x": 488, "x2": 488, "y": 486, "y2": 486}, "tool": "drag"}; visual=unclear; refs: 21b7d80425ec4fc28e31d4f3b26bf5fa
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:96; action={"params": {"button": "left", "hold_ms": 200, "x": 471, "x2": 471, "y": 482, "y2": 482}, "tool": "drag"}; visual=unclear; refs: 6b89a753e1164129a43e5b9fad921b50
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:100; action={"params": {"button": "left", "hold_ms": 200, "x": 453, "x2": 453, "y": 477, "y2": 477}, "tool": "drag"}; visual=unclear; refs: d6e37985899e44ce8db27189728cc3b8
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:104; action={"params": {"button": "left", "hold_ms": 200, "x": 432, "x2": 432, "y": 471, "y2": 471}, "tool": "drag"}; visual=unclear; refs: 0d37b7db54b24b3b9dd1c1981d852cfc
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:108; action={"params": {"button": "left", "hold_ms": 200, "x": 412, "x2": 412, "y": 464, "y2": 464}, "tool": "drag"}; visual=unclear; refs: d1dcec8b5f494b48add2fdbc5d98792b
- **5.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:112; action={"params": {"button": "left", "hold_ms": 200, "x": 392, "x2": 392, "y": 456, "y2": 456}, "tool": "drag"}; visual=unclear; refs: f8ce55bace504d8289116c5fa6b82b44
- **5.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:116; action={"params": {"button": "left", "hold_ms": 200, "x": 374, "x2": 374, "y": 452, "y2": 452}, "tool": "drag"}; visual=unclear; refs: d2a3495d694e476cb368cbee4e688f86
- **6.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:120; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 508, "y": 493}, {"buttons": ["left"], "d; visual=unclear; refs: 851d8e50a1314e36931f3863fdb3d365
- **6.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [508, 493], "release_at_end": false, "star; refs: ad0f7138328542fd8653901182d9d5e8
- **6.20s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: ecd8e40dd8364529b9bfbe42009b6e2e
- **6.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:124; action={"params": {"button": "left", "hold_ms": 200, "x": 337, "x2": 337, "y": 442, "y2": 442}, "tool": "drag"}; visual=unclear; refs: 589277b58efc4b5da7aac1b060ef8d6e
- **6.40s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:190", "_entity_semantic_role": "th; refs: 433e8f0f12164d2181ed473670692cce
- **6.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0c4da09f42914274ade3f2563338329a
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:128; action={"params": {"button": "left", "hold_ms": 200, "x": 321, "x2": 321, "y": 437, "y2": 437}, "tool": "drag"}; visual=unclear; refs: a99fa3ea079644508f3f14a4148b3a4f
- **6.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:132; action={"params": {"button": "left", "hold_ms": 200, "x": 298, "x2": 298, "y": 429, "y2": 429}, "tool": "drag"}; visual=unclear; refs: 9d811003dcf541f5bcdef4c7c27f2863
- **6.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:136; action={"params": {"button": "left", "hold_ms": 200, "x": 276, "x2": 276, "y": 419, "y2": 419}, "tool": "drag"}; visual=unclear; refs: 3f6edbf5c54846e39be7a9ebcd88d7d3
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:140; action={"params": {"button": "left", "hold_ms": 200, "x": 260, "x2": 260, "y": 421, "y2": 421}, "tool": "drag"}; visual=unclear; refs: 933c4b50f40947b0b37293f898be9161
- **7.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:144; action={"params": {"button": "left", "hold_ms": 200, "x": 240, "x2": 240, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: 1e37705eb565417f84b45f2374d693f4
- **7.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:148; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 508, "y": 493}, {"buttons": ["left"], "d; visual=unclear; refs: d39a54a2ea1243739047bb1625bc3930
- **7.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [508, 493], "release_at_end": false, "star; refs: b5620c3849394a3b9e90af916622d687
- **7.60s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: b206eb7d212948b09697557bbc6ca16f
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:152; action={"params": {"button": "left", "hold_ms": 200, "x": 202, "x2": 202, "y": 401, "y2": 401}, "tool": "drag"}; visual=unclear; refs: 33d251c33cfb4bbea5e8d6c02ba26800
- **7.80s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:190", "_entity_semantic_role": "th; refs: 94b59f613af2431e86e267b0359b1815
- **7.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b55af029ca9a4015b75d460e6e76401b
- **7.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:156; action={"params": {"button": "left", "hold_ms": 200, "x": 184, "x2": 184, "y": 397, "y2": 397}, "tool": "drag"}; visual=unclear; refs: c693203caa0d43ca91bb7b217e92d541
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:160; action={"params": {"button": "left", "hold_ms": 200, "x": 161, "x2": 161, "y": 381, "y2": 381}, "tool": "drag"}; visual=unclear; refs: 08f31e02149e428e9743b1fbca029654
- **8.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:164; action={"params": {"button": "left", "hold_ms": 200, "x": 143, "x2": 143, "y": 383, "y2": 383}, "tool": "drag"}; visual=unclear; refs: 066bb92a814e48f18de3be15ca374b1c
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:168; action={"params": {"button": "left", "hold_ms": 200, "x": 126, "x2": 126, "y": 378, "y2": 378}, "tool": "drag"}; visual=unclear; refs: c0c5cd339f624e9d8a6c29044d11af8b
- **8.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:172; action={"params": {"button": "left", "hold_ms": 200, "x": 106, "x2": 106, "y": 372, "y2": 372}, "tool": "drag"}; visual=unclear; refs: 133e7745019346289f636e9e74d112bd
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:176; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 508, "y": 493}, {"buttons": ["left"], "d; visual=unclear; refs: 9b394a14ccdf4288ae8f96d0f23b7e29
- **9.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [508, 493], "release_at_end": false, "star; refs: 0912eb316079424899a8ac4ea0d91adf
- **9.00s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 21c0bbfc1d6b4c4c8bdad145b0e5b47f
- **9.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:180; action={"params": {"button": "left", "hold_ms": 200, "x": 68, "x2": 68, "y": 362, "y2": 362}, "tool": "drag"}; visual=unclear; refs: 9e395ce54ae84f36807cf4d7a41d6b7f
- **9.20s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:190", "_entity_semantic_role": "th; refs: a3d1bce837934788aee6a509fe7aa701
- **9.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 696dcabb5c4d476ab5a7f3480f165224
- **9.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:184; action={"params": {"button": "left", "hold_ms": 200, "x": 48, "x2": 48, "y": 355, "y2": 355}, "tool": "drag"}; visual=unclear; refs: b8f1f31dae5f46069a8e2bc2ae9ebaa7
- **9.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:188; action={"params": {"button": "left", "hold_ms": 200, "x": 29, "x2": 29, "y": 349, "y2": 349}, "tool": "drag"}; visual=unclear; refs: 5ab617c2bb074ca48f1257d2d7dcf749
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:192; action={"params": {"button": "left", "hold_ms": 200, "x": 13, "x2": 13, "y": 342, "y2": 342}, "tool": "drag"}; visual=unclear; refs: 17a1bb02b6034770b0371defb802d955
- **9.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:196; action={"params": {"button": "left", "hold_ms": 200, "x": 3, "x2": 3, "y": 328, "y2": 328}, "tool": "drag"}; visual=unclear; refs: f6d5797c28114b2eba2abe3782630571
- **10.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:200; action={"params": {"button": "left", "hold_ms": 200, "x": 1164, "x2": 1164, "y": 439, "y2": 439}, "tool": "drag"}; visual=unclear; refs: e70d918c8033402498395b3d6ad1927f
- **10.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:204; action={"params": {"button": "left", "hold_ms": 200, "x": 1163, "x2": 1163, "y": 429, "y2": 429}, "tool": "drag"}; visual=unclear; refs: 7cc66111b06143c399b353acf610286d
- **10.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:208; action={"params": {"button": "left", "hold_ms": 200, "x": 1087, "x2": 1087, "y": 782, "y2": 782}, "tool": "drag"}; visual=unclear; refs: 84b0fef0c6014da7ad6571983b97a2c6
- **10.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:212; action={"params": {"button": "left", "hold_ms": 200, "x": 1057, "x2": 1057, "y": 790, "y2": 790}, "tool": "drag"}; visual=unclear; refs: 6b3ddd60b5e7486cadedadd812abaecb
- **10.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:216; action={"params": {"button": "left", "hold_ms": 200, "x": 1028, "x2": 1028, "y": 796, "y2": 796}, "tool": "drag"}; visual=unclear; refs: e0c5860339dc46c2aa548dce7467959d
- **11.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:220; action={"params": {"button": "left", "hold_ms": 200, "x": 1000, "x2": 1000, "y": 806, "y2": 806}, "tool": "drag"}; visual=unclear; refs: 99fce31113e44bc4aae54e126054f631
- **11.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:224; action={"params": {"button": "left", "hold_ms": 200, "x": 972, "x2": 972, "y": 812, "y2": 812}, "tool": "drag"}; visual=unclear; refs: 301c257f98eb4f638dc2b8edbdfe4ac7
- **11.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:228; action={"params": {"button": "left", "hold_ms": 200, "x": 942, "x2": 942, "y": 818, "y2": 818}, "tool": "drag"}; visual=unclear; refs: def1609049214de4a1d68b5cbf23f627
- **11.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:232; action={"params": {"button": "left", "hold_ms": 200, "x": 913, "x2": 913, "y": 826, "y2": 826}, "tool": "drag"}; visual=unclear; refs: 8b7e99dc40d94b969ff0b1dd3900406f
- **11.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:236; action={"params": {"button": "left", "hold_ms": 200, "x": 884, "x2": 884, "y": 835, "y2": 835}, "tool": "drag"}; visual=unclear; refs: 62e05f4426f646e7a6cde2b1009bf33b
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:240; action={"params": {"button": "left", "hold_ms": 200, "x": 855, "x2": 855, "y": 842, "y2": 842}, "tool": "drag"}; visual=unclear; refs: a3554f1790d94864aa13e14bfdf3f3eb
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:244; action={"params": {"button": "left", "hold_ms": 200, "x": 826, "x2": 826, "y": 849, "y2": 849}, "tool": "drag"}; visual=unclear; refs: a1a21871c681457a9eb90ba406d29622
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:248; action={"params": {"button": "left", "hold_ms": 200, "x": 797, "x2": 797, "y": 857, "y2": 857}, "tool": "drag"}; visual=unclear; refs: 6a9372b9eb7540b1a289183f88a71719
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:252; action={"params": {"button": "left", "hold_ms": 200, "x": 769, "x2": 769, "y": 861, "y2": 861}, "tool": "drag"}; visual=unclear; refs: d3feb2ac1d944a4db06c894f9a53b324
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:256; action={"params": {"button": "left", "hold_ms": 200, "x": 742, "x2": 742, "y": 866, "y2": 866}, "tool": "drag"}; visual=unclear; refs: 09eca7fbac894e2da219b9d0412c2d21
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:260; action={"params": {"button": "left", "hold_ms": 200, "x": 713, "x2": 713, "y": 869, "y2": 869}, "tool": "drag"}; visual=unclear; refs: 9edec65e09454e6980c223fb097163c3
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:264; action={"params": {"button": "left", "hold_ms": 200, "x": 686, "x2": 686, "y": 874, "y2": 874}, "tool": "drag"}; visual=unclear; refs: 1edc7d44606c4d0bbf9b266801a1c858
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:268; action={"params": {"button": "left", "hold_ms": 200, "x": 658, "x2": 658, "y": 876, "y2": 876}, "tool": "drag"}; visual=unclear; refs: baaa63622e8d4bf89f37df2fa956c912
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:272; action={"params": {"button": "left", "hold_ms": 200, "x": 630, "x2": 630, "y": 880, "y2": 880}, "tool": "drag"}; visual=unclear; refs: c878eceaa5e84f16b2b855bc7c398391
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:276; action={"params": {"button": "left", "hold_ms": 200, "x": 601, "x2": 601, "y": 885, "y2": 885}, "tool": "drag"}; visual=unclear; refs: eafd89debf814a0faaa81a9e07cbed4d
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:280; action={"params": {"button": "left", "hold_ms": 200, "x": 572, "x2": 572, "y": 888, "y2": 888}, "tool": "drag"}; visual=unclear; refs: d7eac65b27a6432984f23062f0528c55
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:288; action={"params": {"button": "left", "hold_ms": 200, "x": 976, "x2": 976, "y": 346, "y2": 346}, "tool": "drag"}; visual=unclear; refs: 2049902b7c5b42cd8d0d7f54f5522d59
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:292; action={"params": {"button": "left", "hold_ms": 200, "x": 967, "x2": 967, "y": 344, "y2": 344}, "tool": "drag"}; visual=unclear; refs: 45d4023deea346b6900ce88d1867f96a
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:296; action={"params": {"button": "left", "hold_ms": 200, "x": 954, "x2": 954, "y": 333, "y2": 333}, "tool": "drag"}; visual=unclear; refs: a847200e32d840cf877050b17d791e1e
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:300; action={"params": {"button": "left", "hold_ms": 200, "x": 1341, "x2": 1341, "y": 402, "y2": 402}, "tool": "drag"}; visual=unclear; refs: 249343b228e945be9115258fcb136cbc
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:304; action={"params": {"button": "left", "hold_ms": 200, "x": 1323, "x2": 1323, "y": 412, "y2": 412}, "tool": "drag"}; visual=unclear; refs: 94879acab41c46e483a4853e3f09415b
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:308; action={"params": {"button": "left", "hold_ms": 200, "x": 1304, "x2": 1304, "y": 422, "y2": 422}, "tool": "drag"}; visual=unclear; refs: 005fb006ff9b4af39c50ce6b753e75f7
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:312; action={"params": {"button": "left", "hold_ms": 200, "x": 1287, "x2": 1287, "y": 432, "y2": 432}, "tool": "drag"}; visual=unclear; refs: 423da2aa255947e4b57eb7994edd6f80
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:316; action={"params": {"button": "left", "hold_ms": 200, "x": 1270, "x2": 1270, "y": 442, "y2": 442}, "tool": "drag"}; visual=unclear; refs: a6a622e6c01a4d4da843b4c7f8fec377
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:320; action={"params": {"button": "left", "hold_ms": 200, "x": 1251, "x2": 1251, "y": 451, "y2": 451}, "tool": "drag"}; visual=unclear; refs: f1882b3a77154518b2fba0123603b757
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:324; action={"params": {"button": "left", "hold_ms": 200, "x": 1235, "x2": 1235, "y": 459, "y2": 459}, "tool": "drag"}; visual=unclear; refs: a165268c8c054cddb1a0632eb78b513a
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:328; action={"params": {"button": "left", "hold_ms": 200, "x": 1217, "x2": 1217, "y": 469, "y2": 469}, "tool": "drag"}; visual=unclear; refs: 831b1da4b1d649afb812b21b26338c10
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:332; action={"params": {"button": "left", "hold_ms": 200, "x": 1199, "x2": 1199, "y": 479, "y2": 479}, "tool": "drag"}; visual=unclear; refs: 8ed9989c2716443dac7d3348788f99fb
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:336; action={"params": {"button": "left", "hold_ms": 200, "x": 1181, "x2": 1181, "y": 489, "y2": 489}, "tool": "drag"}; visual=unclear; refs: 1434aab7eda54ef0b96ad668d46148ff
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:340; action={"params": {"button": "left", "hold_ms": 200, "x": 1164, "x2": 1164, "y": 499, "y2": 499}, "tool": "drag"}; visual=unclear; refs: bb353474ed79490b8650cba3e55b32f1
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:344; action={"params": {"button": "left", "hold_ms": 200, "x": 1147, "x2": 1147, "y": 507, "y2": 507}, "tool": "drag"}; visual=unclear; refs: 5ba11e0c88ae4bd0931741a1bf793063
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:348; action={"params": {"button": "left", "hold_ms": 200, "x": 1129, "x2": 1129, "y": 518, "y2": 518}, "tool": "drag"}; visual=unclear; refs: 5ac303cd3f314bb78421abc234f7d951
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:352; action={"params": {"button": "left", "hold_ms": 200, "x": 1111, "x2": 1111, "y": 527, "y2": 527}, "tool": "drag"}; visual=unclear; refs: 3b47829837704e959e924eef317a1769
- **17.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:356; action={"params": {"button": "left", "hold_ms": 200, "x": 1093, "x2": 1093, "y": 537, "y2": 537}, "tool": "drag"}; visual=unclear; refs: b3c587807db6414597792595acaa4780
- **18.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:360; action={"params": {"button": "left", "hold_ms": 200, "x": 1075, "x2": 1075, "y": 547, "y2": 547}, "tool": "drag"}; visual=unclear; refs: cd2ac8243e2a437a90ca31e90f986795
- **18.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:364; action={"params": {"button": "left", "hold_ms": 200, "x": 804, "x2": 804, "y": 267, "y2": 267}, "tool": "drag"}; visual=unclear; refs: a7bc45fdc3ce4ae6b7b6b70216e4caee
- **18.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:372; action={"params": {"button": "left", "hold_ms": 200, "x": 1262, "x2": 1262, "y": 379, "y2": 379}, "tool": "drag"}; visual=unclear; refs: b354e82e24cf4c6a9ecfe593176d8384
- **18.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:376; action={"params": {"button": "left", "hold_ms": 200, "x": 1006, "x2": 1006, "y": 583, "y2": 583}, "tool": "drag"}; visual=unclear; refs: 345ea6da5aa446e283c5bf23367764b7
- **19.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:380; action={"params": {"button": "left", "hold_ms": 200, "x": 989, "x2": 989, "y": 592, "y2": 592}, "tool": "drag"}; visual=unclear; refs: f6aa851b8d6745a28308131fb2ec0cf2
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:384; action={"params": {"button": "left", "hold_ms": 200, "x": 969, "x2": 969, "y": 603, "y2": 603}, "tool": "drag"}; visual=unclear; refs: cca1839cd5804cfca5c3057945105d90
- **19.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:388; action={"params": {"button": "left", "hold_ms": 200, "x": 953, "x2": 953, "y": 611, "y2": 611}, "tool": "drag"}; visual=unclear; refs: e05e13613200466b8222c206126e4150
- **19.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:392; action={"params": {"button": "left", "hold_ms": 200, "x": 933, "x2": 933, "y": 622, "y2": 622}, "tool": "drag"}; visual=unclear; refs: c5f4c78e778147e18c37e3cc0cfa54e2
- **19.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:396; action={"params": {"button": "left", "hold_ms": 200, "x": 918, "x2": 918, "y": 632, "y2": 632}, "tool": "drag"}; visual=unclear; refs: a95218aaff2b4826acd20c5c203af28b
- **20.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:400; action={"params": {"button": "left", "hold_ms": 200, "x": 899, "x2": 899, "y": 640, "y2": 640}, "tool": "drag"}; visual=unclear; refs: bbe693346ea54634aec03ba0a3e6ea36
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:404; action={"params": {"button": "left", "hold_ms": 200, "x": 881, "x2": 881, "y": 650, "y2": 650}, "tool": "drag"}; visual=unclear; refs: 25fa3e5f13234e57ba1177e7d373f977
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:408; action={"params": {"button": "left", "hold_ms": 200, "x": 863, "x2": 863, "y": 661, "y2": 661}, "tool": "drag"}; visual=unclear; refs: 298ad97a9bfc48788ec84751e967faef
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:412; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 357, "y2": 357}, "tool": "drag"}; visual=unclear; refs: f51754c5a3494381931b56a94c60e090
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:416; action={"params": {"button": "left", "hold_ms": 200, "x": 180, "x2": 180, "y": 355, "y2": 355}, "tool": "drag"}; visual=unclear; refs: afa175624c1046298e3bf020f17df12f
- **21.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:420; action={"params": {"button": "left", "hold_ms": 200, "x": 160, "x2": 160, "y": 355, "y2": 355}, "tool": "drag"}; visual=unclear; refs: bf07fbf107b14474a25f88bccf08a81d
- **21.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:424; action={"params": {"button": "left", "hold_ms": 200, "x": 139, "x2": 139, "y": 354, "y2": 354}, "tool": "drag"}; visual=unclear; refs: 5af3d54134304a0dadb372dd209a0d46
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:428; action={"params": {"button": "left", "hold_ms": 200, "x": 121, "x2": 121, "y": 353, "y2": 353}, "tool": "drag"}; visual=unclear; refs: 74102b9ea06849ca87c82b36390b7d7b
- **21.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:432; action={"params": {"button": "left", "hold_ms": 200, "x": 100, "x2": 100, "y": 351, "y2": 351}, "tool": "drag"}; visual=unclear; refs: 120e65330194475693921df7bd2f5363
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:436; action={"params": {"button": "left", "hold_ms": 200, "x": 79, "x2": 79, "y": 350, "y2": 350}, "tool": "drag"}; visual=unclear; refs: 8234526677324374926dfd92409e2e30
- **22.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:440; action={"params": {"button": "left", "hold_ms": 200, "x": 59, "x2": 59, "y": 348, "y2": 348}, "tool": "drag"}; visual=unclear; refs: db410672a4d14087b0cc9af333acfee9
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:444; action={"params": {"button": "left", "hold_ms": 200, "x": 40, "x2": 40, "y": 348, "y2": 348}, "tool": "drag"}; visual=unclear; refs: dd93f44c983c4c2bb9f6332a52602579
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:448; action={"params": {"button": "left", "hold_ms": 200, "x": 20, "x2": 20, "y": 346, "y2": 346}, "tool": "drag"}; visual=unclear; refs: b14a608476094b4c9b7616848ed18eb9
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:452; action={"params": {"button": "left", "hold_ms": 200, "x": 8, "x2": 8, "y": 344, "y2": 344}, "tool": "drag"}; visual=unclear; refs: 42b9d55c66c04279b5d7e280e4dd285e
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:456; action={"params": {"button": "left", "hold_ms": 200, "x": 596, "x2": 596, "y": 170, "y2": 170}, "tool": "drag"}; visual=unclear; refs: aa6b85c187574d5f80e22451cb341930
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:460; action={"params": {"button": "left", "hold_ms": 200, "x": 586, "x2": 586, "y": 165, "y2": 165}, "tool": "drag"}; visual=unclear; refs: 530c885804ad48c6997857c7c0a1baf4
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:464; action={"params": {"button": "left", "hold_ms": 200, "x": 573, "x2": 573, "y": 158, "y2": 158}, "tool": "drag"}; visual=unclear; refs: 88e8e65f05f7443382f5dfd6b0b2768d
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:468; action={"params": {"button": "left", "hold_ms": 200, "x": 566, "x2": 566, "y": 153, "y2": 153}, "tool": "drag"}; visual=unclear; refs: 2a01fd28a43a4a9fa59e36fbdcb17d40
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:472; action={"params": {"button": "left", "hold_ms": 200, "x": 556, "x2": 556, "y": 153, "y2": 153}, "tool": "drag"}; visual=unclear; refs: 5cf20e769d3b41e0a87ab9e97352efe1
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:476; action={"params": {"button": "left", "hold_ms": 200, "x": 544, "x2": 544, "y": 145, "y2": 145}, "tool": "drag"}; visual=unclear; refs: 577f1b5512614b9e81d5106949c7026e
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:480; action={"params": {"button": "left", "hold_ms": 200, "x": 673, "x2": 673, "y": 269, "y2": 269}, "tool": "drag"}; visual=unclear; refs: 105014203f374b7dadea55412d47b87f
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:488; action={"params": {"button": "left", "hold_ms": 200, "x": 637, "x2": 637, "y": 252, "y2": 252}, "tool": "drag"}; visual=unclear; refs: b5b023e392044b048591a63f9bde7300
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:492; action={"params": {"button": "left", "hold_ms": 200, "x": 619, "x2": 619, "y": 247, "y2": 247}, "tool": "drag"}; visual=unclear; refs: 313dde0d604c4626b04e1c1396bcf2ce
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:496; action={"params": {"button": "left", "hold_ms": 200, "x": 600, "x2": 600, "y": 237, "y2": 237}, "tool": "drag"}; visual=unclear; refs: 39a2cb397ceb4d538b5fa585fc64d2d4
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:500; action={"params": {"button": "left", "hold_ms": 200, "x": 582, "x2": 582, "y": 230, "y2": 230}, "tool": "drag"}; visual=unclear; refs: 5b2c467b06314c629717e9b9b9230c76
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:504; action={"params": {"button": "left", "hold_ms": 200, "x": 563, "x2": 563, "y": 221, "y2": 221}, "tool": "drag"}; visual=unclear; refs: 61826b66aa9e4ec68fc0b35ea597810f
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:508; action={"params": {"button": "left", "hold_ms": 200, "x": 544, "x2": 544, "y": 214, "y2": 214}, "tool": "drag"}; visual=unclear; refs: ba0a29f99b154754ac6acc132e998abb
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:512; action={"params": {"button": "left", "hold_ms": 200, "x": 524, "x2": 524, "y": 206, "y2": 206}, "tool": "drag"}; visual=unclear; refs: a839196f734640af88a54645525649df
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:516; action={"params": {"button": "left", "hold_ms": 200, "x": 508, "x2": 508, "y": 198, "y2": 198}, "tool": "drag"}; visual=unclear; refs: ace97fe690464fc085f1a73c6823551a
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:520; action={"params": {"button": "left", "hold_ms": 200, "x": 490, "x2": 490, "y": 191, "y2": 191}, "tool": "drag"}; visual=unclear; refs: 49df2824ea8b42a4aef5b4e55a53f808
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:524; action={"params": {"button": "left", "hold_ms": 200, "x": 470, "x2": 470, "y": 182, "y2": 182}, "tool": "drag"}; visual=unclear; refs: 1d8fccdf7b764dd9b4ef6ed99b0aaa00
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:528; action={"params": {"button": "left", "hold_ms": 200, "x": 451, "x2": 451, "y": 173, "y2": 173}, "tool": "drag"}; visual=unclear; refs: b77d40cf76a149ef88eba87b506370e8
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:532; action={"params": {"button": "left", "hold_ms": 200, "x": 432, "x2": 432, "y": 166, "y2": 166}, "tool": "drag"}; visual=unclear; refs: 44662a3ab219472293a85f34c9029f61
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:536; action={"params": {"button": "left", "hold_ms": 200, "x": 415, "x2": 415, "y": 158, "y2": 158}, "tool": "drag"}; visual=unclear; refs: 69e7f1e71c8748cf9e3398883bf0d82c
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:540; action={"params": {"button": "left", "hold_ms": 200, "x": 17, "x2": 17, "y": 565, "y2": 565}, "tool": "drag"}; visual=unclear; refs: 0ae7d06390984e3e8980192544fcaf8d
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:544; action={"params": {"button": "left", "hold_ms": 200, "x": 1216, "x2": 1216, "y": 458, "y2": 458}, "tool": "drag"}; visual=unclear; refs: 88e55edb7bc54a858f342cd7c775cd02
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:548; action={"params": {"button": "left", "hold_ms": 200, "x": 1197, "x2": 1197, "y": 451, "y2": 451}, "tool": "drag"}; visual=unclear; refs: c43da4cb46154d399de0415e4ae3db89
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:552; action={"params": {"button": "left", "hold_ms": 200, "x": 379, "x2": 379, "y": 67, "y2": 67}, "tool": "drag"}; visual=unclear; refs: 5a301006a4574f36bd49c5d15c19efcf
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:556; action={"params": {"button": "left", "hold_ms": 200, "x": 317, "x2": 317, "y": 140, "y2": 140}, "tool": "drag"}; visual=unclear; refs: 1807c47da3484d29adb6b713498aabe0
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:564; action={"params": {"button": "left", "hold_ms": 200, "x": 293, "x2": 293, "y": 127, "y2": 127}, "tool": "drag"}; visual=unclear; refs: 83a57ea9f6c249e986f0696d479b8f66
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:568; action={"params": {"button": "left", "hold_ms": 200, "x": 342, "x2": 342, "y": 56, "y2": 56}, "tool": "drag"}; visual=unclear; refs: 8c6c5f8937a94212958643c242dce474
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:572; action={"params": {"button": "left", "hold_ms": 200, "x": 331, "x2": 331, "y": 50, "y2": 50}, "tool": "drag"}; visual=unclear; refs: 697c3f488dcb4b788f6a1a259e304ccf
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:576; action={"params": {"button": "left", "hold_ms": 200, "x": 319, "x2": 319, "y": 41, "y2": 41}, "tool": "drag"}; visual=unclear; refs: f1703fd04ee1428584d8064cf5cd7f0a
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:580; action={"params": {"button": "left", "hold_ms": 200, "x": 310, "x2": 310, "y": 37, "y2": 37}, "tool": "drag"}; visual=unclear; refs: 7f1f4f568e55499c94ff1a5943792552
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:584; action={"params": {"button": "left", "hold_ms": 200, "x": 320, "x2": 320, "y": 38, "y2": 38}, "tool": "drag"}; visual=unclear; refs: e4e42db42dae49bc9bca08bdac0d2396
- **29.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:588; action={"params": {"button": "left", "hold_ms": 200, "x": 176, "x2": 176, "y": 55, "y2": 55}, "tool": "drag"}; visual=unclear; refs: 98eb1aceb4e740db82f94ecfe333443c
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:592; action={"params": {"button": "left", "hold_ms": 200, "x": 156, "x2": 156, "y": 53, "y2": 53}, "tool": "drag"}; visual=unclear; refs: 55b17723630f45728e09d1523ecfb3be
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:596; action={"params": {"button": "left", "hold_ms": 200, "x": 135, "x2": 135, "y": 47, "y2": 47}, "tool": "drag"}; visual=unclear; refs: 76850b1afc7d4c65b7340f7c8ce46e31
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:600; action={"params": {"button": "left", "hold_ms": 200, "x": 120, "x2": 120, "y": 32, "y2": 32}, "tool": "drag"}; visual=unclear; refs: 9745349f67ea4c1e862778e777ec7391
- **30.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:604; action={"params": {"button": "left", "hold_ms": 200, "x": 107, "x2": 107, "y": 23, "y2": 23}, "tool": "drag"}; visual=unclear; refs: 297e9a97c8f54e80af18fe724be8d6db
- **30.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:608; action={"params": {"button": "left", "hold_ms": 200, "x": 255, "x2": 255, "y": 13, "y2": 13}, "tool": "drag"}; visual=unclear; refs: cede25ed95634cb2bce64de95394e390
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:612; action={"params": {"button": "left", "hold_ms": 200, "x": 248, "x2": 248, "y": 10, "y2": 10}, "tool": "drag"}; visual=unclear; refs: 702e04c0d57848058b394bb5f810e44a
- **30.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:616; action={"params": {"button": "left", "hold_ms": 200, "x": 241, "x2": 241, "y": 8, "y2": 8}, "tool": "drag"}; visual=unclear; refs: f1bea3e81fd14ffc83d8ee898ccb14db
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:620; action={"params": {"button": "left", "hold_ms": 200, "x": 223, "x2": 223, "y": 5, "y2": 5}, "tool": "drag"}; visual=unclear; refs: 8666a1826ca94bf4828a5add19320b28
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:624; action={"params": {"button": "left", "hold_ms": 200, "x": 206, "x2": 206, "y": 5, "y2": 5}, "tool": "drag"}; visual=unclear; refs: 35d435dbff2742bdbf3998034684e927
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:628; action={"params": {"button": "left", "hold_ms": 200, "x": 202, "x2": 202, "y": 3, "y2": 3}, "tool": "drag"}; visual=unclear; refs: 0798f394e9814232b4c0ba99648120bb
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:632; action={"params": {"button": "left", "hold_ms": 200, "x": 196, "x2": 196, "y": 2, "y2": 2}, "tool": "drag"}; visual=unclear; refs: 32e17eedb1dd4a82851b11d3a5c29a1f
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:636; action={"params": {"button": "left", "hold_ms": 200, "x": 791, "x2": 791, "y": 289, "y2": 289}, "tool": "drag"}; visual=unclear; refs: dbe555af7f92497da88bd1a9e272c7a8
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:640; action={"params": {"button": "left", "hold_ms": 200, "x": 772, "x2": 772, "y": 282, "y2": 282}, "tool": "drag"}; visual=unclear; refs: 04a2f18be8784186b9424884ec8b1603
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:644; action={"params": {"button": "left", "hold_ms": 200, "x": 753, "x2": 753, "y": 275, "y2": 275}, "tool": "drag"}; visual=unclear; refs: 2638a2a7f8f7451595fa77cfbe07d464
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:648; action={"params": {"button": "left", "hold_ms": 200, "x": 733, "x2": 733, "y": 267, "y2": 267}, "tool": "drag"}; visual=unclear; refs: 65c7a68845904f29b05baa5a7d87231d
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:652; action={"params": {"button": "left", "hold_ms": 200, "x": 713, "x2": 713, "y": 259, "y2": 259}, "tool": "drag"}; visual=unclear; refs: e80ec1cc02504170b1c2f4d225453dee
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:656; action={"params": {"button": "left", "hold_ms": 200, "x": 695, "x2": 695, "y": 249, "y2": 249}, "tool": "drag"}; visual=unclear; refs: 0b6135268a2f490c91cfcea69ce3a664
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:660; action={"params": {"button": "left", "hold_ms": 200, "x": 678, "x2": 678, "y": 243, "y2": 243}, "tool": "drag"}; visual=unclear; refs: 911efdf24c2a4862bc2f292cfe4c7b8c
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:664; action={"params": {"button": "left", "hold_ms": 200, "x": 660, "x2": 660, "y": 235, "y2": 235}, "tool": "drag"}; visual=unclear; refs: 959dbe68723c487cb14be75edea34479
- **33.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:668; action={"params": {"button": "left", "hold_ms": 200, "x": 641, "x2": 641, "y": 229, "y2": 229}, "tool": "drag"}; visual=unclear; refs: 902c5181705f4dcaaac1c938ba14f9a2
- **33.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:672; action={"params": {"button": "left", "hold_ms": 200, "x": 623, "x2": 623, "y": 224, "y2": 224}, "tool": "drag"}; visual=unclear; refs: b299b05d1cd249e68c8c4aa10b140940
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:676; action={"params": {"button": "left", "hold_ms": 200, "x": 604, "x2": 604, "y": 216, "y2": 216}, "tool": "drag"}; visual=unclear; refs: be9651e7f49d457aa928776c464f45e2
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:680; action={"params": {"button": "left", "hold_ms": 200, "x": 587, "x2": 587, "y": 210, "y2": 210}, "tool": "drag"}; visual=unclear; refs: 8304f0d0566f44808ecfd77be09aeac7
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:688; action={"params": {"button": "left", "hold_ms": 200, "x": 549, "x2": 549, "y": 194, "y2": 194}, "tool": "drag"}; visual=unclear; refs: 05a02cc40f8e4c14b6f37e4bf2a327f1
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:692; action={"params": {"button": "left", "hold_ms": 200, "x": 530, "x2": 530, "y": 187, "y2": 187}, "tool": "drag"}; visual=unclear; refs: b2e5f122deb44bddb37850523851700c
- **34.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:696; action={"params": {"button": "left", "hold_ms": 200, "x": 511, "x2": 511, "y": 179, "y2": 179}, "tool": "drag"}; visual=unclear; refs: fd20e46a12e745979457faf852d62877
- **35.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:700; action={"params": {"button": "left", "hold_ms": 200, "x": 494, "x2": 494, "y": 171, "y2": 171}, "tool": "drag"}; visual=unclear; refs: 8a5c35eb95b843ae8be543a317b09953
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:704; action={"params": {"button": "left", "hold_ms": 200, "x": 474, "x2": 474, "y": 165, "y2": 165}, "tool": "drag"}; visual=unclear; refs: 012f4e02c83343b9b105266b69cf6059
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:708; action={"params": {"button": "left", "hold_ms": 200, "x": 456, "x2": 456, "y": 158, "y2": 158}, "tool": "drag"}; visual=unclear; refs: cd37fdfbf840462ebd2ef0632c56255f
- **35.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:712; action={"params": {"button": "left", "hold_ms": 200, "x": 438, "x2": 438, "y": 151, "y2": 151}, "tool": "drag"}; visual=unclear; refs: d59596e5748b406698e9ed2dffaffbf6
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:716; action={"params": {"button": "left", "hold_ms": 200, "x": 419, "x2": 419, "y": 143, "y2": 143}, "tool": "drag"}; visual=unclear; refs: b0d4bbd0405545ea8a6ef88e5cfe3a1d
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:720; action={"params": {"button": "left", "hold_ms": 200, "x": 400, "x2": 400, "y": 136, "y2": 136}, "tool": "drag"}; visual=unclear; refs: fd6ea842d6d14e4c80cf67fbb7306ccd
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:724; action={"params": {"button": "left", "hold_ms": 200, "x": 381, "x2": 381, "y": 128, "y2": 128}, "tool": "drag"}; visual=unclear; refs: 1ed8bbb0eb0245b995c4295a08ad4dc1
- **36.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:728; action={"params": {"button": "left", "hold_ms": 200, "x": 362, "x2": 362, "y": 121, "y2": 121}, "tool": "drag"}; visual=unclear; refs: aae1d34882c5474599364d3119629429
- **36.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:732; action={"params": {"button": "left", "hold_ms": 200, "x": 344, "x2": 344, "y": 113, "y2": 113}, "tool": "drag"}; visual=unclear; refs: a3bd49e25540465490cb987cf4846612
- **36.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:736; action={"params": {"button": "left", "hold_ms": 200, "x": 326, "x2": 326, "y": 106, "y2": 106}, "tool": "drag"}; visual=unclear; refs: 7397b0d5b200414f9842a148ba9ef542
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:740; action={"params": {"button": "left", "hold_ms": 200, "x": 308, "x2": 308, "y": 100, "y2": 100}, "tool": "drag"}; visual=unclear; refs: 45fd8ea5a64443be9493c015c46e8629
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:744; action={"params": {"button": "left", "hold_ms": 200, "x": 288, "x2": 288, "y": 92, "y2": 92}, "tool": "drag"}; visual=unclear; refs: 0e539beda9ab496e9ad41744a2bcd5b1
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:748; action={"params": {"button": "left", "hold_ms": 200, "x": 269, "x2": 269, "y": 85, "y2": 85}, "tool": "drag"}; visual=unclear; refs: 6122a2ed7e5247ed9e131fe096d47cec
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:752; action={"params": {"button": "left", "hold_ms": 200, "x": 251, "x2": 251, "y": 78, "y2": 78}, "tool": "drag"}; visual=unclear; refs: 82fd9c6b220b4feb9c92f891f12f0b72
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:756; action={"params": {"button": "left", "hold_ms": 200, "x": 232, "x2": 232, "y": 69, "y2": 69}, "tool": "drag"}; visual=unclear; refs: 90be2e54acb7407e9bd39837273187fd
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:760; action={"params": {"button": "left", "hold_ms": 200, "x": 213, "x2": 213, "y": 62, "y2": 62}, "tool": "drag"}; visual=unclear; refs: 9e1ca9de1a334d83a25fc76e06f38fcd
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:764; action={"params": {"button": "left", "hold_ms": 200, "x": 195, "x2": 195, "y": 55, "y2": 55}, "tool": "drag"}; visual=unclear; refs: 39ebe737355248d39f9158c075ec4d45
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7b893df0b51f4597939527658ea6fa24
- **38.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 776}; refs: e8fad0415f60474384746ad87d4dc854
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 26ce45b6f41d4f60ac5fe3ab6d183cb5
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3d4ee9065144d619fd998fd9fef8eec
- **39.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 17268b3480c14c8baf98ac493bc73194
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:780; action={"params": {"button": "left", "hold_ms": 200, "x": 121, "x2": 121, "y": 26, "y2": 26}, "tool": "drag"}; visual=unclear; refs: e4e5789bcc13434d84dde50ead6d4160
- **39.20s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:1808", "_entity_semantic_role": "t; refs: 76f9c27b6b67481eaa88e9e889acc15c
- **39.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: afc5620a9471439e9cdd7fe6fc618fe0
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8d4d9ea28d6b4f85aa8913974f6767fa
- **39.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 788}; refs: ad36d7e45ed14da4953cc0f0f4a80e7e
- **39.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f82b22416ae740c8b35120ecfb5e24c1
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3bf3463a73b64e829ff1fa267bd3b480
- **39.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4942ffd0decb481c89807a09c0bbe225
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 85571fe9319340fc8d43eb02fc56d2d1
- **39.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 243e2b30be6f408baa59c911f49ec236
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1d13a34438a4c71b7f42d5f461e06a4
- **40.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c0f7b7458ff14165a08933fc761cecd2
- **40.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:800; action={"params": {"button": "left", "hold_ms": 200, "x": 667, "x2": 667, "y": 460, "y2": 460}, "tool": "drag"}; visual=unclear; refs: ac4adcf89f984e57b67c1a548e47c57e
- **40.20s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:2700", "_entity_semantic_role": "t; refs: 8b6788cee4bf4cb686973b61e058b7f5
- **40.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 57e71f26247444b6916df443eeb3a8de
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b489efb6504c4de49cb47cbb51a0df58
- **40.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 808}; refs: 426751e7b5074e8c8bde68f2506cb8e5
- **40.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87b40a0b18fd44948c47b56c8c213e14
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c62b8f6c0994249a4db25d4905cb726
- **40.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1fa3e355ce0c47b6af9b14c662f1a387
- **40.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 917df4bf04334f94afe183612db8f79a
- **40.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 793fbe3fa7d14591bc67fdb502fe8b15
- **40.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 86680626fdf341d38019dcc929884296
- **41.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fbec68cf4d3347e79a554430f6433625
- **41.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c49268d34da946489ff97aef59b512e4
- **41.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f840637f67d4a0f929ed2e01b828d87
- **41.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b297409e78f4631ab0aab1ea26bc766
- **41.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5459d32950d84e929728078ea9af9a37
- **41.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 82059ffe987e4dc7ac06facc71caa4ff
- **41.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3e89b0729c524f508a633f639f6508d2
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 654192f9ac6c46efb769d60fbf800636
- **41.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 17883a67d00c4581af06b67f666368b0
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:836; action={"params": {"button": "left", "hold_ms": 200, "x": 928, "x2": 928, "y": 802, "y2": 802}, "tool": "drag"}; visual=unclear; refs: 71fb4bb0f7484ec298a9302ff5294da8
- **42.00s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:2842", "_entity_semantic_role": "t; refs: 0922e813b4454d2dbe3416412a4ff326
- **42.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ed5b34b583ad44ca9b6606c10f9401d0
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:840; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 17f1922d54274456833be3a2a97d7e45
- **42.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 844}; refs: 79fa20194bd440dab3ac39ee43f6009d
- **42.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d26ff4667cbb4f2bb0742b5f5cfb3b63
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 94ed94e143d5497a9c85b6c09cd1721f
- **42.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 11716f758466485ebb00562017cacf78
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5eaa8a9cfca244dfa4fdecbb25b7e5d9
- **42.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c9f7dcb5b1104635a6a9a310983c64d3
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5560c04e54b442acaad8a0771edc9bae
- **42.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a60f70f28c7c4d068dd137e2f2bceea4
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:856; action={"params": {"button": "left", "hold_ms": 200, "x": 514, "x2": 514, "y": 449, "y2": 449}, "tool": "drag"}; visual=unclear; refs: c27c9db3c8f542e5b2e676e609a72ca2
- **43.00s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:2919", "_entity_semantic_role": "t; refs: 34ee34b66e424225beb8feee01dbbbda
- **43.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 22edc1d068bc4739aba8bb38e7d39dab
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7d5e2677fac44d758ee4f78827f32da8
- **43.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 864}; refs: da196d6c84c247c38556e8561e179f66
- **43.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ced1f6b8cde744e8ba35d99999478598
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c58b0f2369c460eae0d8d68b92d9108
- **43.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b3dfeac3d25456f99e585f494d71ba5
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 77f97b269e684c7b9c69411be08454d5
- **43.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ced2022721af43c5851cb3643a55f174
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72b7cd883822455f8acc69be5425a194
- **43.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c123812b7830475aaa777c862bca4f5f
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6b45f8596a0f459f8505aff5bc92874c
- **44.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aca961e033684e7f94305780a6471404
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4669f56a77614f2388e0a49ee5501ed4
- **44.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d119c59d8f84ecbbaa9c2ea54ff0994
- **44.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:888; action={"params": {"button": "left", "hold_ms": 200, "x": 1558, "x2": 1558, "y": 466, "y2": 466}, "tool": "drag"}; visual=unclear; refs: 4211d420432b499bb5efbedaab00b815
- **44.60s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:3016", "_entity_semantic_role": "t; refs: e0b7dc13f4054b958ea7763a52058112
- **44.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cf294c145c06425b86dd40169c040a66
- **44.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:892; action={"params": {"button": "left", "hold_ms": 200, "x": 1548, "x2": 1548, "y": 468, "y2": 468}, "tool": "drag"}; visual=unclear; refs: 53082b716b624bc6923130bfc16e6aee
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:896; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8a2721dd2d7443589b3293ec51b8711c
- **45.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 900}; refs: 80a61f6e26d34d95b77117129c12a46e
- **45.00s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: e43eed6e214e4a73be91868ee7a61566
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:900; action={"params": {"button": "left", "hold_ms": 200, "x": 82, "x2": 82, "y": 834, "y2": 834}, "tool": "drag"}; visual=unclear; refs: ecf69938461d45a284fb5af4bfcf1ca7
- **45.20s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:3059", "_entity_semantic_role": "t; refs: b5d06ae9bf344937a8373e08015aa154
- **45.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9dbf7e891c944738b27f973cbeb69c7f
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:904; action={"params": {"button": "left", "hold_ms": 200, "x": 1518, "x2": 1518, "y": 478, "y2": 478}, "tool": "drag"}; visual=unclear; refs: 50c069905978418cbc898bff5f4139a5
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:908; action={"params": {"button": "left", "hold_ms": 200, "x": 1510, "x2": 1510, "y": 480, "y2": 480}, "tool": "drag"}; visual=unclear; refs: e1d19db2044a4cf2b617223bed4e4071
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:912; action={"params": {"button": "left", "hold_ms": 200, "x": 1498, "x2": 1498, "y": 483, "y2": 483}, "tool": "drag"}; visual=unclear; refs: 83dc2744276f49fa91ce038d6900c6bf
- **45.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:916; action={"params": {"button": "left", "hold_ms": 200, "x": 1490, "x2": 1490, "y": 487, "y2": 487}, "tool": "drag"}; visual=unclear; refs: 6f2f8185e932426e860e3f1098992cb1
- **46.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:920; action={"params": {"button": "left", "hold_ms": 200, "x": 1480, "x2": 1480, "y": 490, "y2": 490}, "tool": "drag"}; visual=unclear; refs: a4a4e271a21e444982486c99317de0cf
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:924; action={"params": {"button": "left", "hold_ms": 200, "x": 1563, "x2": 1563, "y": 415, "y2": 415}, "tool": "drag"}; visual=unclear; refs: 893f06c8811041f987c9c5e84d75f77c
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:928; action={"params": {"button": "left", "hold_ms": 200, "x": 1553, "x2": 1553, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: f3705029c9a94ef0a9105842f2ce7771
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:932; action={"params": {"button": "left", "hold_ms": 200, "x": 1453, "x2": 1453, "y": 499, "y2": 499}, "tool": "drag"}; visual=unclear; refs: 785eb71cd78b47e0a5c5944c3ae90196
- **46.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:936; action={"params": {"button": "left", "hold_ms": 200, "x": 1444, "x2": 1444, "y": 502, "y2": 502}, "tool": "drag"}; visual=unclear; refs: 2d5888f8f5874b71965d4d66366e5ddf
- **47.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:940; action={"params": {"button": "left", "hold_ms": 200, "x": 1434, "x2": 1434, "y": 507, "y2": 507}, "tool": "drag"}; visual=unclear; refs: eda0f9bb1b6442f6ae11c86173ce3d31
- **47.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:944; action={"params": {"button": "left", "hold_ms": 200, "x": 1493, "x2": 1493, "y": 415, "y2": 415}, "tool": "drag"}; visual=unclear; refs: 3db24b60b0c44d3cadc31cbf47572cab
- **47.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:948; action={"params": {"button": "left", "hold_ms": 200, "x": 1415, "x2": 1415, "y": 511, "y2": 511}, "tool": "drag"}; visual=unclear; refs: 4e48f86ce9224fbcb99bd317bef8b808
- **47.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:952; action={"params": {"button": "left", "hold_ms": 200, "x": 358, "x2": 358, "y": 900, "y2": 900}, "tool": "drag"}; visual=unclear; refs: 27181f9e7f7c4890b6b64cb240c00bd9
- **47.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:956; action={"params": {"button": "left", "hold_ms": 200, "x": 1396, "x2": 1396, "y": 520, "y2": 520}, "tool": "drag"}; visual=unclear; refs: e5b533eac8674b13b565935cb1b4f863
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:964; action={"params": {"button": "left", "hold_ms": 200, "x": 1464, "x2": 1464, "y": 414, "y2": 414}, "tool": "drag"}; visual=unclear; refs: 82d748919e1f4b15be8e425282d26564
- **48.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:968; action={"params": {"button": "left", "hold_ms": 200, "x": 1454, "x2": 1454, "y": 420, "y2": 420}, "tool": "drag"}; visual=unclear; refs: 3d5abffeb0294d6bb52108f66a7c876c
- **48.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:972; action={"params": {"button": "left", "hold_ms": 200, "x": 1436, "x2": 1436, "y": 411, "y2": 411}, "tool": "drag"}; visual=unclear; refs: 2cd0a48b707f408e937cedca5cfecd9f
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:976; action={"params": {"button": "left", "hold_ms": 200, "x": 1430, "x2": 1430, "y": 411, "y2": 411}, "tool": "drag"}; visual=unclear; refs: a997a3bd4dd544108a4f7ae72f59d772
- **49.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:980; action={"params": {"button": "left", "hold_ms": 200, "x": 1422, "x2": 1422, "y": 414, "y2": 414}, "tool": "drag"}; visual=unclear; refs: d01751d1d9754873b06b5d0c9e53667c
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:984; action={"params": {"button": "left", "hold_ms": 200, "x": 1338, "x2": 1338, "y": 555, "y2": 555}, "tool": "drag"}; visual=unclear; refs: 87562262fbd44f50aa778ac8be94ff1c
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:988; action={"params": {"button": "left", "hold_ms": 200, "x": 1391, "x2": 1391, "y": 422, "y2": 422}, "tool": "drag"}; visual=unclear; refs: 5f38a9a34b5a4029876294b6baf867cd
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:992; action={"params": {"button": "left", "hold_ms": 200, "x": 1373, "x2": 1373, "y": 406, "y2": 406}, "tool": "drag"}; visual=unclear; refs: 7cf9149b4f94452aa2287e3cc2c8940a
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:996; action={"params": {"button": "left", "hold_ms": 200, "x": 1381, "x2": 1381, "y": 391, "y2": 391}, "tool": "drag"}; visual=unclear; refs: e220d41110d349f08e5bb8656e6758a0
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1000; action={"params": {"button": "left", "hold_ms": 200, "x": 1292, "x2": 1292, "y": 552, "y2": 552}, "tool": "drag"}; visual=unclear; refs: f77b89c7468048b9bc90bba2f7948075
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1004; action={"params": {"button": "left", "hold_ms": 200, "x": 1283, "x2": 1283, "y": 555, "y2": 555}, "tool": "drag"}; visual=unclear; refs: 578f5f9392fb45b8be8b6de50e60c352
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1008; action={"params": {"button": "left", "hold_ms": 200, "x": 1270, "x2": 1270, "y": 560, "y2": 560}, "tool": "drag"}; visual=unclear; refs: ff9c769e4d114c6a916109dfd9926346
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1012; action={"params": {"button": "left", "hold_ms": 200, "x": 1342, "x2": 1342, "y": 414, "y2": 414}, "tool": "drag"}; visual=unclear; refs: 9a2aa74cabf64f3085825d531fb7e1de
- **50.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1016; action={"params": {"button": "left", "hold_ms": 200, "x": 1331, "x2": 1331, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: dd609ddbbaff45a88deb1123678b8893
- **51.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1020; action={"params": {"button": "left", "hold_ms": 200, "x": 1309, "x2": 1309, "y": 418, "y2": 418}, "tool": "drag"}; visual=unclear; refs: b86267b411984aed89a583beb0799f8a
- **51.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1024; action={"params": {"button": "left", "hold_ms": 200, "x": 1307, "x2": 1307, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: 4a8e2cfe5ced40f0afca46c4446370be
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1028; action={"params": {"button": "left", "hold_ms": 200, "x": 1496, "x2": 1496, "y": 15, "y2": 15}, "tool": "drag"}; visual=unclear; refs: 50602a4dbaef4147a53a5c454e3dd32c
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1032; action={"params": {"button": "left", "hold_ms": 200, "x": 1476, "x2": 1476, "y": 14, "y2": 14}, "tool": "drag"}; visual=unclear; refs: cd72eb24e77b49d6b49d50d639166dd8
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1036; action={"params": {"button": "left", "hold_ms": 200, "x": 1281, "x2": 1281, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: c723d8240e134ef99c62602dfa509d73
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1040; action={"params": {"button": "left", "hold_ms": 200, "x": 1272, "x2": 1272, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: c19dce9d5c894f0998c63a544999db4c
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1044; action={"params": {"button": "left", "hold_ms": 200, "x": 1258, "x2": 1258, "y": 412, "y2": 412}, "tool": "drag"}; visual=unclear; refs: 3f3efb15fcf84b8badaec3d341926aae
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1048; action={"params": {"button": "left", "hold_ms": 200, "x": 1245, "x2": 1245, "y": 410, "y2": 410}, "tool": "drag"}; visual=unclear; refs: 624188b6c63e4be1b3ae1a839b2fd109
- **52.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1052; action={"params": {"button": "left", "hold_ms": 200, "x": 1232, "x2": 1232, "y": 411, "y2": 411}, "tool": "drag"}; visual=unclear; refs: 333c2ad76dc24d51927427d2cecd5206
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1056; action={"params": {"button": "left", "hold_ms": 200, "x": 1225, "x2": 1225, "y": 414, "y2": 414}, "tool": "drag"}; visual=unclear; refs: 09154a939a514866bb748f0bab3e4cb4
- **53.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1060; action={"params": {"button": "left", "hold_ms": 200, "x": 1215, "x2": 1215, "y": 414, "y2": 414}, "tool": "drag"}; visual=unclear; refs: ea626030f09c45b4b5160394753661ce
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1064; action={"params": {"button": "left", "hold_ms": 200, "x": 1209, "x2": 1209, "y": 412, "y2": 412}, "tool": "drag"}; visual=unclear; refs: 636533ab3bf54425a58c6d59982650e6
- **53.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1068; action={"params": {"button": "left", "hold_ms": 200, "x": 1196, "x2": 1196, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: 082c31a19dde47c3aca7735902abde2f
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1072; action={"params": {"button": "left", "hold_ms": 200, "x": 1186, "x2": 1186, "y": 412, "y2": 412}, "tool": "drag"}; visual=unclear; refs: 78260fd1b38e4ecd85cdb05d1cd0ed4d
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1076; action={"params": {"button": "left", "hold_ms": 200, "x": 1170, "x2": 1170, "y": 409, "y2": 409}, "tool": "drag"}; visual=unclear; refs: 54de31c19e7d4fecbf0e7d594539cc5b
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1080; action={"params": {"button": "left", "hold_ms": 200, "x": 1233, "x2": 1233, "y": 11, "y2": 11}, "tool": "drag"}; visual=unclear; refs: 3697570b01694c42a4f4f148b3ab1c95
- **54.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1088; action={"params": {"button": "left", "hold_ms": 200, "x": 1191, "x2": 1191, "y": 10, "y2": 10}, "tool": "drag"}; visual=unclear; refs: 30f13c7f856948e8b82a79c462bde5ca
- **54.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1092; action={"params": {"button": "left", "hold_ms": 200, "x": 1172, "x2": 1172, "y": 9, "y2": 9}, "tool": "drag"}; visual=unclear; refs: b29b722934664625af720605ab54e4a3
- **54.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1096; action={"params": {"button": "left", "hold_ms": 200, "x": 1152, "x2": 1152, "y": 8, "y2": 8}, "tool": "drag"}; visual=unclear; refs: 44570dc4beee451e8ce7462d46c96c37
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1100; action={"params": {"button": "left", "hold_ms": 200, "x": 1131, "x2": 1131, "y": 9, "y2": 9}, "tool": "drag"}; visual=unclear; refs: 46bb1ee68a79415d9574e400d2885525
- **55.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1104; action={"params": {"button": "left", "hold_ms": 200, "x": 1111, "x2": 1111, "y": 8, "y2": 8}, "tool": "drag"}; visual=unclear; refs: ffaf93134df448e2b40ae4cad5603cf4
- **55.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1108; action={"params": {"button": "left", "hold_ms": 200, "x": 1090, "x2": 1090, "y": 7, "y2": 7}, "tool": "drag"}; visual=unclear; refs: e67edec18d514681a8acaded19ef1dc8
- **55.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1112; action={"params": {"button": "left", "hold_ms": 200, "x": 1071, "x2": 1071, "y": 7, "y2": 7}, "tool": "drag"}; visual=unclear; refs: a2c368d127154057bfc45ce313cd7d63
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1116; action={"params": {"button": "left", "hold_ms": 200, "x": 1051, "x2": 1051, "y": 6, "y2": 6}, "tool": "drag"}; visual=unclear; refs: 23061dcda0064291b8a28ecb18cc8748
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1120; action={"params": {"button": "left", "hold_ms": 200, "x": 1031, "x2": 1031, "y": 6, "y2": 6}, "tool": "drag"}; visual=unclear; refs: 9789b9d4a6804218ad24eb574d2a4556
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1124; action={"params": {"button": "left", "hold_ms": 200, "x": 1013, "x2": 1013, "y": 6, "y2": 6}, "tool": "drag"}; visual=unclear; refs: 64ebfb7b64e54ffeb50a074987fdac5d
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1128; action={"params": {"button": "left", "hold_ms": 200, "x": 993, "x2": 993, "y": 6, "y2": 6}, "tool": "drag"}; visual=unclear; refs: 563cc0e3d0f647138535559373d73bf5
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1132; action={"params": {"button": "left", "hold_ms": 200, "x": 973, "x2": 973, "y": 6, "y2": 6}, "tool": "drag"}; visual=unclear; refs: 2930cefb6e4a4addbc54a2f6c24321b0
- **56.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1136; action={"params": {"button": "left", "hold_ms": 200, "x": 953, "x2": 953, "y": 6, "y2": 6}, "tool": "drag"}; visual=unclear; refs: ec29d14a95ac4981a81e92545d32a3f0
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1140; action={"params": {"button": "left", "hold_ms": 200, "x": 934, "x2": 934, "y": 6, "y2": 6}, "tool": "drag"}; visual=unclear; refs: 4700904fb0dd4e1fa6a88bcefc0889ac
- **57.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1144; action={"params": {"button": "left", "hold_ms": 200, "x": 913, "x2": 913, "y": 6, "y2": 6}, "tool": "drag"}; visual=unclear; refs: bf9881bf78314e2cb6965e0228374e6d
- **57.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1148; action={"params": {"button": "left", "hold_ms": 200, "x": 944, "x2": 944, "y": 666, "y2": 666}, "tool": "drag"}; visual=unclear; refs: 78cefd92153e4a22ada80d4d93bf6466
- **57.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1152; action={"params": {"button": "left", "hold_ms": 200, "x": 934, "x2": 934, "y": 671, "y2": 671}, "tool": "drag"}; visual=unclear; refs: 895072888db3475ba082e6eeaf529d6c
- **57.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1156; action={"params": {"button": "left", "hold_ms": 200, "x": 855, "x2": 855, "y": 5, "y2": 5}, "tool": "drag"}; visual=unclear; refs: 8b90f8693481433e814ac8897f0a3b8a
- **58.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1160; action={"params": {"button": "left", "hold_ms": 200, "x": 832, "x2": 832, "y": 4, "y2": 4}, "tool": "drag"}; visual=unclear; refs: af21963d98ef4f3cad17d32ce6c9f592
- **58.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1168; action={"params": {"button": "left", "hold_ms": 200, "x": 795, "x2": 795, "y": 3, "y2": 3}, "tool": "drag"}; visual=unclear; refs: bb414976e1034bfd923fb65ed43db2f8
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1172; action={"params": {"button": "left", "hold_ms": 200, "x": 774, "x2": 774, "y": 2, "y2": 2}, "tool": "drag"}; visual=unclear; refs: 05a49acfb2104fc29c22a7dc2dd4928d
- **58.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1176; action={"params": {"button": "left", "hold_ms": 200, "x": 753, "x2": 753, "y": 3, "y2": 3}, "tool": "drag"}; visual=unclear; refs: baeaccea1d1243d18f8fe661d5b845de
- **59.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1180; action={"params": {"button": "left", "hold_ms": 200, "x": 735, "x2": 735, "y": 2, "y2": 2}, "tool": "drag"}; visual=unclear; refs: 1b5121eafada415bb02bcf3881c56a78
- **59.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1184; action={"params": {"button": "left", "hold_ms": 200, "x": 857, "x2": 857, "y": 695, "y2": 695}, "tool": "drag"}; visual=unclear; refs: 7857f94d5ac74c1a8d3b9559c13f5472
- **59.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1188; action={"params": {"button": "left", "hold_ms": 200, "x": 850, "x2": 850, "y": 697, "y2": 697}, "tool": "drag"}; visual=unclear; refs: 251b71a8edfa4783a5e75cbd8ce30787
- **59.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1192; action={"params": {"button": "left", "hold_ms": 200, "x": 673, "x2": 673, "y": 2, "y2": 2}, "tool": "drag"}; visual=unclear; refs: 659044f5644f4932b8629ba176c50429
- **59.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1196; action={"params": {"button": "left", "hold_ms": 200, "x": 653, "x2": 653, "y": 2, "y2": 2}, "tool": "drag"}; visual=unclear; refs: d0b84b2ae3cb476ba67fa60f068cb358
- **60.29s | G4** Inputs released during interruption; refs: e16560840b954617a8a963016e590748

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 3, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `77.833s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `1422.157s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V81-05 | deferred | None | N/A | N/A |  |
| V889-04 | deferred | None | N/A | N/A |  |
| asteroid_capitalist:visual_quality_not_assessed | deferred | None | N/A | N/A |  |

Codex reported 3 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


