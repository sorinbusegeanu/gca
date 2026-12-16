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
Value: `{"configured_games": {"count": 1, "samples": ["asteroid_capitalist"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-84-asteroid-30s-moving-target-recovery-r2-20261216_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2.83-lumine2-lifecycle-candidate-fix"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V1"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 1105, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 2, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 16, "inference_events": {"count": 16, "samples": [{"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 1.7529279730224516, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004132822010433301, "image_source": "observation.image", "image_width": 1152, "latency_s": 1.8277331620047335, "lumine_server_confirmed_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:56", "observation_index": 13, "raw_output": "<|action_start|>0 0 0<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 4.8, "execution_history_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "http_request_latency_s": 1.0513895929907449, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004688671004259959, "image_source": "observation.image", "image_width": 1152, "latency_s": 1.0860320570063777, "lumine_server_confirmed_execution_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "lumine_server_confirmed_observation_indices": {"count": 9, "samples": [14, 15, 16, 17, 18]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:96", "observation_index": 22, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "request_observation_indices": {"count": 1, "samples": [22]}, "server_confirmed_execution_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "server_confirmed_observation_indices": {"count": 9, "samples": [14, 15, 16, 17, 18]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 6.0, "execution_history_indices": {"count": 5, "samples": [13, 23, 24, 25, 26]}, "http_request_latency_s": 0.7599615989893209, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004015401005744934, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.8039062220195774, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [13, 23, 24, 25, 26]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [13, 23, 24, 25, 26]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:120", "observation_index": 27, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|> A<|action_sep|> A<|action_sep|> A<|action_sep|> A<|action_sep|> A<|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [13, 23, 24, 25, 26]}, "request_observation_indices": {"count": 1, "samples": [27]}, "server_confirmed_execution_indices": {"count": 5, "samples": [13, 23, 24, 25, 26]}, "server_confirmed_observation_indices": {"count": 6, "samples": [13, 23, 24, 25, 26]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 7.0, "execution_history_indices": {"count": 4, "samples": [22, 28, 29, 30]}, "http_request_latency_s": 0.6435333229892422, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004565668001305312, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.6621298440149985, "lumine_server_confirmed_execution_indices": {"count": 4, "samples": [22, 28, 29, 30]}, "lumine_server_confirmed_observation_indices": {"count": 5, "samples": [22, 28, 29, 30, 31]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:140", "observation_index": 31, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 4, "samples": [22, 28, 29, 30]}, "request_observation_indices": {"count": 1, "samples": [31]}, "server_confirmed_execution_indices": {"count": 4, "samples": [22, 28, 29, 30]}, "server_confirmed_observation_indices": {"count": 5, "samples": [22, 28, 29, 30, 31]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.8, "execution_history_indices": {"count": 3, "samples": [27, 32, 33]}, "http_request_latency_s": 0.5428616649878677, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.003832054993836209, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.5550229140208103, "lumine_server_confirmed_execution_indices": {"count": 3, "samples": [27, 32, 33]}, "lumine_server_confirmed_observation_indices": {"count": 4, "samples": [27, 32, 33, 34]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:156", "observation_index": 34, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 3, "samples": [27, 32, 33]}, "request_observation_indices": {"count": 1, "samples": [34]}, "server_confirmed_execution_indices": {"count": 3, "samples": [27, 32, 33]}, "server_confirmed_observation_indices": {"count": 4, "samples": [27, 32, 33, 34]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 16, "owner_transitions": {"count": 5, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:asteroid_capitalist:56", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:260", "reason": "prolonged_unproductive_inactivity", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:asteroid_capitalist:360", "reason": "ownership_watchdog", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:460", "reason": "prolonged_unproductive_inactivity", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:asteroid_capitalist:560", "reason": "ownership_watchdog", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 1052859, "dropped": 0, "dropped_essential": 0, "events": 1075, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00016089298878796399, "instrumentation_overhead_s": 0.0436342015163973, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 50, "saturation": 0, "serialization_s": 0.019712713081389666, "total_instrumentation_overhead_s": 0.0436342015163973, "trace_bytes": 1052859, "trace_writer": {"bytes_written": 1052859, "dropped": 0, "dropped_essential": 0, "events": 1075, "flush_complete": true, "flush_duration_s": 0.00016089298878796399, "instrumentation_overhead_s": 0.0436342015163973, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 50, "saturation": 0, "serialization_s": 0.019712713081389666, "total_instrumentation_overhead_s": 0.0436342015163973, "trace_bytes": 1052859, "write_errors": 0, "writer_busy_s": 0.06036981154466048, "writer_terminated": true, "written": 1075}, "write_errors": 0, "writer_busy_s": 0.06036981154466048, "writer_terminated": true, "written": 1075}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 133, "mean_s": 0.049819, "p95_s": 0.053, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 63, "mean_s": 0.021904878667093782, "p95_s": 0.02960285299923271, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 133, "mean_s": 0.106606, "p95_s": 0.2603, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 16, "trace_errors": 16}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `540a6f2ebe114bc18531178348f05c84` at `2.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `c2e941d700664b43ad31cecf83debc22` at `4.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a67f61825e4741f4b846bb8e5f954809` at `6.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `ee388d40c53b4c34bd3ade44affa6aca` at `7.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `bebb41ff968c4a599b0f4975e9923230` at `7.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `6d3fb94e905745fdb8cff52a6b72d06c` at `8.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `5584570a9868438d9ecc5ce8859ced3b` at `9.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a1d1c43a2ec94336af78660e73855373` at `9.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f7395e98c4844a658ec48ec9b25eddc7` at `10.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `3e0f08c652a041218442ee3495a38858` at `10.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `2970975816274042ab7afcaed4434d84` at `11.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `70b4bff2ece54f60bf3fc4964281a9c7` at `12.0s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 15, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 16, "valid_empty_actions": 12}`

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
Value: `{"asteroid_capitalist": {"decision_count": 63, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"effective_actions": 119, "game": "asteroid_capitalist", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 39}, {"completed_actions": 106, "game": "asteroid_capitalist", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 39}]}, "asteroid_capitalist": {"completed_actions": 106, "completed_programs": 24, "completed_without_physical_dispatch": 0, "cpu_opportunities": 63, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 27, "effective_actions": 119, "physical_inputs": 27, "selected_action_decisions": 39, "selected_decisions": 63}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 24, "started": 26}, "terminal_executions": 24}`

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
Value: `{"episodes": {"v10-2-84-asteroid-30s-moving-target-recovery-r2-20261216_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 63 | 124.64 | 0.021904878667093782 / 0.02960285299923271 | 0 / 63 | 63 / 0 | 0 | 0 | 63 / 0 | 3 | 0.17882190499221906 / 0.17882190499221906 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 63 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 1, "lumine2-cpu-recovery": 2}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 63 | 0.021904878667093782 / 0.02960285299923271 | 0 / 63 | 63 / 0 | 63 / 0 | 3 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 63 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/63 | 0.0% | no attributable action-effect or objective-progress evidence (63) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 63 | 0 / 0 | 27 | 1 | 0.0 | 0 |
| 30.0–30.327371233986923 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `d32072e9c02746b99ee160a00b642502` |
| 1.2 | 0 | 0 | 0.0 | 0 | `9d07a758d33e4006a02214dbcd9e35d6` |
| 2.2 | 0 | 0 | 0.0 | 0 | `1731141a343a41fa81bf8d8afd439d08` |
| 3.4 | 0 | 0 | 0.0 | 0 | `97f8d8f0db0545609186ba118433bab4` |
| 4.4 | 0 | 0 | 0.0 | 0 | `c38460fecd2f4ee3b58e34eb78eb4325` |
| 5.6 | 0 | 0 | 0.0 | 0 | `0d2d096b4944423aa3afc113dbb1b718` |
| 6.8 | 0 | 0 | 0.0 | 0 | `39fc66e60f3141789825ddd47cce668a` |
| 8.2 | 0 | 0 | 0.0 | 0 | `636d9284a444479eb9defa51a11a282e` |
| 9.6 | 0 | 0 | 0.0 | 0 | `dd0a1211d60d40d393ba217d2c34be76` |
| 11.2 | 0 | 0 | 0.0 | 0 | `dd5ebd8f515b4962aa15ced5efdf0e4b` |
| 12.6 | 0 | 0 | 0.0 | 0 | `5ae05ebb4c0444ca835fca60f4743e48` |
| 13.8 | 0 | 0 | 0.0 | 0 | `4ba8f7d3feae4ffda2da33a8046f7b69` |
| 14.8 | 0 | 0 | 0.0 | 0 | `1654f93c53aa4857bcfbd31a4e37258e` |
| 15.8 | 0 | 0 | 0.0 | 0 | `a26db4d9165a4aeda7dcb667cdba32cd` |
| 16.8 | 0 | 0 | 0.0 | 0 | `8d2891094d35406297022a880039c68c` |
| 17.8 | 0 | 0 | 0.0 | 0 | `017877abe45946f5af02e85a93d090e2` |
| 19.0 | 0 | 0 | 0.0 | 0 | `199dc80b65c648719622d1a3a7749391` |
| 20.0 | 0 | 0 | 0.0 | 0 | `17f9a8da237842b9859b21222d16d08d` |
| 21.0 | 0 | 0 | 0.0 | 0 | `05cc2ccd58df4dd99940e2ea44392578` |
| 22.2 | 0 | 0 | 0.0 | 0 | `55a93fd578c3498a86608327332bc101` |
| 23.2 | 0 | 0 | 0.0 | 0 | `830b969724c2418d979b2ca1cca34797` |
| 24.2 | 0 | 0 | 0.0 | 0 | `f5436ced1a284137b99694449e9220a9` |
| 25.2 | 0 | 0 | 0.0 | 0 | `60d15e2921144e859ad228877828cc0b` |
| 26.2 | 0 | 0 | 0.0 | 0 | `89f325c160c54f67a59235137616b85b` |
| 27.2 | 0 | 0 | 0.0 | 0 | `65594c2df6664d6cb2f3f34f8691d807` |
| 28.4 | 0 | 0 | 0.0 | 0 | `3d289762f82744449e6af1476db774d8` |
| 29.4 | 0 | 0 | 0.0 | 0 | `d51c762a2fdf41e79d4edfdcfd38b0fa` |
| 30.0 | 0 | 0 | 0.0 | 0 | `41fcd5be7f784afaa1bb4513bf0da514` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=63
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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 52 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=52.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — v10-2-84-asteroid-30s-moving-target-recovery-r2-20261216_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:asteroid_capitalist:4; state="uncertain"; refs: fd0d1952d98946dabda350eff1398ec3
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 10 times through 2.0s; refs: e305fdd8f5c946289d52e1172a21c615, e49d38684bf04923b1716ccef3f5a04e, a48d6de50ab148a8b74d5c42d835a68a, +7 trace refs
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a4c25c3a43e6493f9ec4bd4eebe6abc1
- **2.20s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:44; state="title"; refs: f556c9061d3c43148e596773f75d2cbf
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:44; action={"params": {"x": 794, "y": 629}, "tool": "click"}; visual=unclear; refs: ffc5c19ce9954826b0e355b2e54e21b5
- **2.40s | G4** Physical input dispatched: click; action={"action": "click", "x": 794, "y": 629}; refs: 21d3bc57a2194c019a9eb1e77bfbd709
- **2.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c06fac371486438db657c35ad11879f7
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:48; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 2 times through 2.6s; refs: 57d0c8e1a4c84cd49234b44736ea0904, 44609174de944391952b5e28cd2b9dac
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ec5ecabf6c0474a8a0a15bd29813ec2
- **2.80s | G2** Lifecycle title->active; obs=gga-1:asteroid_capitalist:56; state="active"; refs: 15aa28b887064bd19dd193d54c6e030a
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ccd5993a2c794d74941f90055921f1d9
- **13.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 264}; refs: 856eb58fc0ac4d98bcdfab08b251999a
- **13.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bff88b0225ab452dac01b295d9faaa80
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e2b2323068e049f9ad138dd95e7688c0
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac95dd9b6eb44f7c9513c9528e4dd055
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f97a2ebbd8ef4bfe993fac27dde98e3d
- **13.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 22198bad9591427c9b8f512365336669
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6eb720473a35403e9fe120296fabe371
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b8342a379154cb4bb95faa48c8735fc
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 98b7926127cc44b58e16bd687818c7df
- **14.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e43ead924f5340518f5b5ec5c911a14a
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 240bdc327a634f2faa969a4614976340
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2944063ac1ba4ad0a0925cb557d538f2
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 583d8af033644b23944dbed38620364d
- **14.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dede9bcd34ee45778218268ac61da1b4
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5f932eb84ceb4f28a0f275c8d64f3b85
- **14.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 48152ed857fb43219f187ee3e97acd53
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3495a0f75fd64b5cbcb343a6b5d1b647
- **14.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b70ddc10edfb41d2bcc1140e009ca5da
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa6d2011144c4139bd3d2b16a37154ec
- **15.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bd4c2a0e12a54631aa8f69a6399a9d15
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cfc14cad9aea4f5f820c2cc35e9cf142
- **15.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4818b0861ce543fd965162cc8b7defd4
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c07b15758e246a4ab74ee0092c22b1b
- **15.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4005bb36f1394c678fa3c750b2d1aba3
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7ce9df59ac4b4e73a83c09e15d1b9ede
- **15.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 780e8d79c66142398e795f0d495007c6
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6c6b695bc8d4d7e8b97e56f47d0e1e1
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ad41e066fe4440578074228f63b83ca7
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 52e02c15a99248e7a03abb8467d7488b
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29502653bc6143eda994185fb57c7021
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae200f12a4e54d24bdd7bfb98fc38b2c
- **16.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77dd741f35374bad981305eb9db703ad
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d66188e6835146b78e9c4db3a51c07dc
- **16.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a24a47868dc54d71a2f39c89bc38c344
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6c764d04ba81457a8756a0d9e06d4e0e
- **16.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 82e96b8d28e743fcab1d33e88c691778
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2e3dbd0f1abf4f93a0b9816937a55326
- **16.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 32fb6fb418794e5783ba6a6f2ca6f851
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 98c359b5e3e449a8b04f18ea755e8856
- **17.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e74aa930a3c146aaa15b063c4e90d68e
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 51d9893f1dd44241b2658f3bb97eb62e
- **17.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d887e78e7464ab69005c6186da8dbe8
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0dfe3c832b4f4c2ba15f6f250ef6c888
- **17.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b94cdd195ac8433a9c55135103dd70f8
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 45892e149b94464b93c1b342563e2270
- **17.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a2181cd3193b4ffcb5a47aae0046f80b
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4d45cc73afe74e25907ec98d863a0000
- **17.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64ac31fe77d948b9b466407de0638ef0
- **17.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 2 times through 23.0s; refs: 9f7320da488f4f8a82db04874676f4fd, c35b5ac7c0ae4dacb654f9cd50168eb5
- **18.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5715165e4794283be1a8fcd9e43c0d5
- **18.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4024f68c02fc47efb167cca93d85dc62
- **23.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 464}; refs: cc596446dedf4899b3c9c9eb670fe867
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ffb58f525404ffa94b7eb09f23f52a2
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 581cc8add77b437f8b56d4291f7b1084
- **23.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1886d79b33af42be83c27bb4a0ca6498
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8a24a9bfbf5a412d92658c052ebfbf8e
- **23.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 545ab25c7754462680d370955a552a52
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 26063638ee8b49fab3e8ffcf882e486d
- **23.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 031ca2ae97e840948e388e9bdb423d64
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cdab4773e0234c4b9974b69e102f20ab
- **24.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eeb3b5fe84a94443ab176055682ed908
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2122ec11809d4faa801c8c042152a905
- **24.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d8a04a0fe49042fe8c771126871df9e0
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c0a89d461b624b3599bae2f36da75ff2
- **24.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cbb1c25ace9d45e2908b03661f2f52ea
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2959278321f9461db9b16e20248193c7
- **24.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a599a50a613d4b428fe3e1dd6a90c43c
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 12659d6937af46fca6b987abee4e94ef
- **24.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f2c30b18fdf34c82876b80decf5a0abe
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9323de37a5414ec08b6ca8e3eaedb9f6
- **25.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 63469752c5c7455a9cfa06a5f2a9f87d
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 237cf72328414198946464e511047ccd
- **25.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3100726437642168052f4d6864f196f
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d668a10fe221424c968dc850512ce47d
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b50174e818a44c58aec5c7ea8d39d704
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 489b16d38e614ef6913e1a698ac65ace
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76c2e587ee1a41268c0182d4965e6894
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 86e75ec247e54532a513fe44ca5ae657
- **25.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ff56706cb1345c5a97ecdce10365f68
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 125c6a43dc5649908823f87430167347
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5c90c8eea4f44fd93e4cba3f45c0233
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8a7de814ab724c8f8c0c410f5e027848
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b260411c24ec493286ca530f3f633f80
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3a52b740e192456aaecfc527005f7d87
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c89956ad2b7b4999b16c9bce7d190564
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea14a1fb220c4a1ab6e20e66e95cdf8e
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab53d69e9f05465b854ab9d550c22f04
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b2d412116ad445d48c017ece696b799c
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: db75b3ebe4ab41dbb66119775794181d
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4082fe1f012b42bea441a178b2659b5a
- **27.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f72eab47ae1446db9d85e1b115c5bbcd
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c3bae9fb75f24d5aba1e72c3338e5086
- **27.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f6e254622a72415980004e7f01f5da0d
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e72860be12574c998c7807eaaf0ae895
- **27.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4b2d166302eb4a6b96424c539167cf5d
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 57c80be3841b45b99095949ae0fab2b9
- **27.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 055e62fed62741e5a0f6872b39d8e236
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 52db3f809c664bb49433768b2ab72885
- **27.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d241825cf47405f9c403e4a0bbe254f
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 13c59d6f7f8a4a3a85f97e163b6c0d89
- **28.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4cde6f45c6a24b3cbb4a655675a6ee0d
- **28.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 548b2c110e3849a2a0eda19e38e93e15
- **30.33s | G4** Inputs released during interruption; refs: 84af7516b17d4ac8a127baa6ec2d4b12

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 1, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `37.837s`; investigation duration this resume: `368.756s`; cumulative investigation duration: `368.757s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1342.507s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| asteroid_capitalist:lifecycle_uncertainty | incomplete | incomplete | 53.142 | 200.0 |  |
| asteroid_capitalist:long_inter_dispatch_gap | complete | complete | 97.874 | 200.0 |  |
| R-05 | incomplete | incomplete | 119.586 | 200.0 |  |
| R-12 | complete | complete | 98.155 | 200.0 |  |
| asteroid_capitalist:visual_quality_not_assessed | deferred | None | N/A | N/A |  |

Codex reported 5 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


