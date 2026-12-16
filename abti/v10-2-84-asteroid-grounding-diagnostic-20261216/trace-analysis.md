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
Value: `{"configured_games": {"count": 1, "samples": ["asteroid_capitalist"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-84-asteroid-grounding-diagnostic-20261216_r01"}]}}`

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
Value: `{"event_count": 498, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 13, "inference_events": {"count": 13, "samples": [{"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 1.7534486910153646, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00470341500476934, "image_source": "observation.image", "image_width": 1152, "latency_s": 1.8295955500216223, "lumine_server_confirmed_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:56", "observation_index": 13, "raw_output": "<|action_start|>0 0 0<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 4.8, "execution_history_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "http_request_latency_s": 1.056416049017571, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0039225450018420815, "image_source": "observation.image", "image_width": 1152, "latency_s": 1.0909817689971533, "lumine_server_confirmed_execution_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "lumine_server_confirmed_observation_indices": {"count": 9, "samples": [14, 15, 16, 17, 18]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:96", "observation_index": 22, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "request_observation_indices": {"count": 1, "samples": [22]}, "server_confirmed_execution_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "server_confirmed_observation_indices": {"count": 9, "samples": [14, 15, 16, 17, 18]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 6.0, "execution_history_indices": {"count": 5, "samples": [13, 23, 24, 25, 26]}, "http_request_latency_s": 0.7610588370007463, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004415462986798957, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.8040917070175055, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [13, 23, 24, 25, 26]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [13, 23, 24, 25, 26]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:120", "observation_index": 27, "raw_output": "<|action_start|>15 10 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [13, 23, 24, 25, 26]}, "request_observation_indices": {"count": 1, "samples": [27]}, "server_confirmed_execution_indices": {"count": 5, "samples": [13, 23, 24, 25, 26]}, "server_confirmed_observation_indices": {"count": 6, "samples": [13, 23, 24, 25, 26]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 7.0, "execution_history_indices": {"count": 4, "samples": [22, 28, 29, 30]}, "http_request_latency_s": 0.6422419500013348, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004305176000343636, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.6591008210089058, "lumine_server_confirmed_execution_indices": {"count": 4, "samples": [22, 28, 29, 30]}, "lumine_server_confirmed_observation_indices": {"count": 5, "samples": [22, 28, 29, 30, 31]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:140", "observation_index": 31, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 4, "samples": [22, 28, 29, 30]}, "request_observation_indices": {"count": 1, "samples": [31]}, "server_confirmed_execution_indices": {"count": 4, "samples": [22, 28, 29, 30]}, "server_confirmed_observation_indices": {"count": 5, "samples": [22, 28, 29, 30, 31]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.8, "execution_history_indices": {"count": 3, "samples": [27, 32, 33]}, "http_request_latency_s": 0.5504833789891563, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004192223015706986, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.5645007409912068, "lumine_server_confirmed_execution_indices": {"count": 3, "samples": [27, 32, 33]}, "lumine_server_confirmed_observation_indices": {"count": 4, "samples": [27, 32, 33, 34]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:156", "observation_index": 34, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 3, "samples": [27, 32, 33]}, "request_observation_indices": {"count": 1, "samples": [34]}, "server_confirmed_execution_indices": {"count": 3, "samples": [27, 32, 33]}, "server_confirmed_observation_indices": {"count": 4, "samples": [27, 32, 33, 34]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 13, "owner_transitions": {"count": 2, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:asteroid_capitalist:56", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:260", "reason": "prolonged_unproductive_inactivity", "to": "cpu-recovery"}]}, "tokens": null}, "bytes_written": 479302, "dropped": 0, "dropped_essential": 0, "events": 483, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00030607599182985723, "instrumentation_overhead_s": 0.020008772698929533, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 27, "saturation": 0, "serialization_s": 0.009111555991694331, "total_instrumentation_overhead_s": 0.020008772698929533, "trace_bytes": 479302, "trace_writer": {"bytes_written": 479302, "dropped": 0, "dropped_essential": 0, "events": 483, "flush_complete": true, "flush_duration_s": 0.00030607599182985723, "instrumentation_overhead_s": 0.020008772698929533, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 27, "saturation": 0, "serialization_s": 0.009111555991694331, "total_instrumentation_overhead_s": 0.020008772698929533, "trace_bytes": 479302, "write_errors": 0, "writer_busy_s": 0.03054114503902383, "writer_terminated": true, "written": 483}, "write_errors": 0, "writer_busy_s": 0.03054114503902383, "writer_terminated": true, "written": 483}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 61, "mean_s": 0.052611, "p95_s": 0.0534, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 23, "mean_s": 0.02424339808361686, "p95_s": 0.029126067995093763, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 61, "mean_s": 0.125767, "p95_s": 0.2622, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 13, "trace_errors": 13}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `eb6f751b3b2043feb7483c693e8d44b4` at `2.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `5fdc08bd94c74b7d9b1ed00d66822c64` at `4.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `4f6d084b52504095993a1b6f47c0f7d7` at `6.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `1be27a68e1e344139b7096a41865f96d` at `7.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `c8e689b18444476db3f9c4a021922329` at `7.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `cc964c8d13894a45a8f1a4a2e5c905e2` at `8.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `45a98fba0741407d95294fc9599b5202` at `9.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `17a778e437b544d2a8ef3b01fec8cf6c` at `9.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d874d2f8d4a44f7a956403ea6b66a0d1` at `10.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `7921cdd1dcaf4db3a085c43e5459f334` at `10.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `996ac0b93077404a84abd671758c0ef0` at `11.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e2f000dafb644e21a627b6c984ac53a4` at `12.0s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 13, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 13, "valid_empty_actions": 10}`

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
Value: `{"asteroid_capitalist": {"decision_count": 23, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"effective_actions": 68, "game": "asteroid_capitalist", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 18}, {"completed_actions": 55, "game": "asteroid_capitalist", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 18}]}, "asteroid_capitalist": {"completed_actions": 55, "completed_programs": 4, "completed_without_physical_dispatch": 0, "cpu_opportunities": 23, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 6, "effective_actions": 68, "physical_inputs": 6, "selected_action_decisions": 18, "selected_decisions": 23}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 4, "started": 5}, "terminal_executions": 4}`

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
Value: `{"episodes": {"v10-2-84-asteroid-grounding-diagnostic-20261216_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 23 | 90.702 | 0.02424339808361686 / 0.029126067995093763 | 0 / 23 | 23 / 0 | 0 | 0 | 23 / 0 | 2 | 0.17810470200493 / 0.17810470200493 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 23 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 1, "lumine2-cpu-recovery": 1}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 23 | 0.02424339808361686 / 0.029126067995093763 | 0 / 23 | 23 / 0 | 23 / 0 | 2 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 23 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/23 | 0.0% | no attributable action-effect or objective-progress evidence (23) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–15.214716337999562 | 23 | 0 / 0 | 6 | 1 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `5f372ccf90e24729b39cc3e65c02c69e` |
| 1.2 | 0 | 0 | 0.0 | 0 | `a1fa8efbabc54e7c8315fcc44b668f78` |
| 2.2 | 0 | 0 | 0.0 | 0 | `8f4175d7dfcd40c0ba9c03ba3d1c0a8e` |
| 3.4 | 0 | 0 | 0.0 | 0 | `85f1b2949ecf447fbb282ed76505a7bc` |
| 4.4 | 0 | 0 | 0.0 | 0 | `b3a655886212413b87407baf75a19e91` |
| 5.6 | 0 | 0 | 0.0 | 0 | `0d46dc555c614e1cab489d1552ef9d46` |
| 6.8 | 0 | 0 | 0.0 | 0 | `66242bd9f992472c98fd9ed3b2faa745` |
| 8.2 | 0 | 0 | 0.0 | 0 | `30c3670e97744e2298ea36f7e9204889` |
| 9.6 | 0 | 0 | 0.0 | 0 | `85e0380f2e334e3287a0f6dbbc0dd217` |
| 11.2 | 0 | 0 | 0.0 | 0 | `8d7ebfb48da1460290742b1c211ec646` |
| 12.6 | 0 | 0 | 0.0 | 0 | `8151cb98eb51433690895e00453fb58d` |
| 13.8 | 0 | 0 | 0.0 | 0 | `514a72db61514ac1880a97a464a31fbe` |
| 14.8 | 0 | 0 | 0.0 | 0 | `0e534906ff6a4cd39d1dc040115ee5d3` |
| 15.0 | 0 | 0 | 0.0 | 0 | `54cfc593c6c844b89e260b58b4038e96` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=23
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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 1 / 13 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=12.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — v10-2-84-asteroid-grounding-diagnostic-20261216_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:asteroid_capitalist:4; state="uncertain"; refs: 0acbef593b0c4bb194b409f5f0dd49e7
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 10 times through 2.0s; refs: cf2407f18e914855a477b8d869e9e0e7, 9f07ccf169644d4181fa51cf588bbcd7, fd8a9662f0c4403597d4338e3c84fb2e, +7 trace refs
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 28adfb04055b47e0b3b852f4ee2f224f
- **2.20s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:44; state="title"; refs: ae4354e9ed0149dc8aa527c6e2b353c7
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:44; action={"params": {"x": 794, "y": 629}, "tool": "click"}; visual=appropriate; refs: 6c0aed8ec4c04dc0a0ebfc2b99ef81f7
- **2.40s | G4** Physical input dispatched: click; action={"action": "click", "x": 794, "y": 629}; refs: 4d3717fe5e984b188b5c0907fcd030bd
- **2.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9850ba4af43e4a26801357cf538d0a3f
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:48; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 2 times through 2.6s; refs: 8d2615febc7e49fea78d48a1fcfab668, 968ee3cb51754c9aa647f9adbbb78605
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c5f3c5fecba44001888936feb38590d6
- **2.80s | G2** Lifecycle title->active; obs=gga-1:asteroid_capitalist:56; state="active"; refs: 897d5be7112c4ab690e87cf86ce300de
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 334de3c1a7cb40f49eaeae2c30a8757f
- **13.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 264}; refs: ec87d0ac09214d3083feb9bf6af8b6c5
- **13.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d894a57e49904a9ba805417537a0bb14
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a81fd9fc685e40efb4a2b36ef57115de
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ffcaccf454a241018342d04f6eece68b
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cdde2dd57c224d44a53a4745b5348d4c
- **13.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1dff1d1ec8854d8ab26636550c3228a1
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c8a4ee85b8c43ebb64fe371e918e057
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d51f807ec1b481eb6a7facef377dee4
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: afae2363e5ab40e7adf7966a13c4751a
- **14.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a4eee5070eff4576b150ba74069ef19f
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6b00578e7824673b86932b25cb2ca55
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77ff888153fc463e90ac5ac4de2449ee
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 94fa7079c76b486c92cca7a84e80d26a
- **14.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4fb9451691904ecaaf6d51c834f98d24
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa9543473868453eb4db7ff19d22b2ad
- **14.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 90493399ce634c67b5a2269f8e91ed51
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8c94e5cc9484418b94efda0c08b9278e
- **14.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac644dfe2ff94ab499e1e99deeecd585
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cebde8c814b64638b20183f291ac8550
- **15.21s | G4** Inputs released during interruption; refs: c950ed77864a46bda9a8f46ca474d4a6

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | cpu | 1 | 1 | 0 | 0 | 0 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| asteroid_capitalist | cpu | appropriate | effective | 0.92 | associated | `6c0aed8ec4c04dc0a0ebfc2b99ef81f7` / `gga-1:asteroid_capitalist:44` | The supplied pre-action screenshot visibly places the Play control at the dispatched click coordinates. The post-action screenshot remains on the title screen; this indicates no observed transition in the sampled outcome frame, but does not establish why. | decision event 6c0aed8ec4c04dc0a0ebfc2b99ef81f7, physical dispatch event 4d3717fe5e984b188b5c0907fcd030bd, observation gga-1:asteroid_capitalist:44, outcome observation gga-1:asteroid_capitalist:48, data/experiments/V10.2.84-lumine2-gameplay-recovery/v10-2-84-asteroid-grounding-diagnostic-20261216/episodes/v10-2-84-asteroid-grounding-diagnostic-20261216_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000044.jpg, data/experiments/V10.2.84-lumine2-gameplay-recovery/v10-2-84-asteroid-grounding-diagnostic-20261216/episodes/v10-2-84-asteroid-grounding-diagnostic-20261216_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000048.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 11; Missing evidence: 8; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `64.72s`; investigation duration this resume: `211.154s`; cumulative investigation duration: `211.154s`; per-issue limit: `200s`; new calls: `3`; recorded calls: `3`; reused results: `0`; remaining budget: `1323.197s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| AST-LONG-DISPATCH-GAP | incomplete | incomplete | 112.047 | 200.0 |  |
| AST-UNCERTAIN-LIFECYCLE | complete | complete | 55.221 | 200.0 |  |
| AST-VISUAL-BEHAVIOR-EVIDENCE | incomplete | incomplete | 43.886 | 200.0 |  |

Codex reported 3 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


