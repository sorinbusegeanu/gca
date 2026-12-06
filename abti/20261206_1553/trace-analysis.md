# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: FAIL
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Benchmark configuration does not match the declared profile or its duration is invalid.
Value: `[{"actual": {"continuous_capture": true, "dynamic_cpu_candidates": true, "entity_discovery": true, "entity_tracking": true, "mechanics_experiments": true, "productive_persistence": true, "reusable_behaviors": true, "semantic_learning": true, "slow_llm": true, "tactical_vlm": true}, "expected": {"continuous_capture": true, "dynamic_cpu_candidates": true, "entity_discovery": true, "entity_tracking": true, "mechanics_experiments": true, "productive_persistence": true, "reusable_behaviors": true, "semantic_learning": true, "slow_llm": true, "spatial_world_model": true, "tactical_vlm": true}, "field": "capabilities"}]`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Input-grounded player identity evidence: NOT_APPLICABLE
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "20261206_1553_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0640685019206146, "errors": [], "expected_aggregate": 0.0640685019206146, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "invalid_current_configuration", "compatible": false, "reference": "V9"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: FAIL
Expected: Trace events are valid JSON objects with required fields.
Observed: Malformed JSONL lines or events missing required trace fields were found.
Value: `{"event_count": 35042, "malformed_lines": ["artifact read: /home/zodrak/gca/data/experiments/V10/20261206_1553/episodes/20261206_1553_r01_off_line/trace_metrics.json: ArtifactReadError: missing artifact: /home/zodrak/gca/data/experiments/V10/20261206_1553/episodes/20261206_1553_r01_off_line/trace_metrics.json"]}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 9331124, "dropped": 0, "dropped_essential": 0, "events": 8912, "flush_complete": true, "flush_duration_s": 5.330017302185297e-06, "instrumentation_overhead_s": 0.4393861370626837, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.17716665973421186, "total_instrumentation_overhead_s": 0.4393861370626837, "trace_bytes": 9331124, "write_errors": 0, "writer_busy_s": 1.3646790260099806, "writer_terminated": true, "written": 8912}, {"bytes_written": 8816670, "dropped": 0, "dropped_essential": 0, "events": 8457, "flush_complete": true, "flush_duration_s": 0.00014533300418406725, "instrumentation_overhead_s": 0.31057405209867284, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.15783433406613767, "total_instrumentation_overhead_s": 0.31057405209867284, "trace_bytes": 8816670, "write_errors": 0, "writer_busy_s": 0.8172089197905734, "writer_terminated": true, "written": 8457}, {"bytes_written": 8615827, "dropped": 0, "dropped_essential": 0, "events": 8509, "flush_complete": true, "flush_duration_s": 7.017201278358698e-05, "instrumentation_overhead_s": 0.42732174223056063, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.1767009767354466, "total_instrumentation_overhead_s": 0.42732174223056063, "trace_bytes": 8615827, "write_errors": 0, "writer_busy_s": 1.1506324258516543, "writer_terminated": true, "written": 8509}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5994, "mean_s": 0.057255, "p95_s": 0.0815, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5990, "mean_s": 0.016827538265690802, "p95_s": 0.02521436003735289, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5994, "mean_s": 0.086692, "p95_s": 0.1179, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: INSUFFICIENT_EVIDENCE
Expected: Model inference and response parsing complete successfully.
Observed: No inference lifecycle evidence.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0}`

### T-04 — Tactical recommendation age and processing stages: INSUFFICIENT_EVIDENCE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is unavailable s; successful requests 0/0; stage samples 0.
Value: `{"recommendation_age_s": {}, "stage_latency_s": {}, "submitted": 0, "successful": 0}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 0, "selected": 0, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 0, "requests": 99, "responses": 99, "unmatched": 0}`

### R-08 — Input ownership and cleanup: INSUFFICIENT_EVIDENCE
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Input ownership evidence unavailable.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-1:asteroid_capitalist:8", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}, {"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-2:blarglike:8", "game_id": "blarglike", "last_observation_id": "gga-2:blarglike:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}, {"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-3:cavebots:8", "game_id": "cavebots", "last_observation_id": "gga-3:cavebots:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}, {"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-4:off_line:8", "game_id": "off_line", "last_observation_id": "gga-4:off_line:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}]`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `bad9ed96588d484c812364c33939f6d9` at `0.4s`.
Evidence: `episodes/gga-2:blarglike/trace.jsonl` event `5b39ce2de4d44c6eb6f6e40b854adc13` at `0.4s`.
Evidence: `episodes/gga-3:cavebots/trace.jsonl` event `b827f82d2dab469da290641b3a156599` at `0.4s`.
Evidence: `episodes/gga-4:off_line/trace.jsonl` event `1f87df3c2a624405b51c07894ba9c790` at `0.4s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 1498, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 1496, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 1498, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 1498, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 0, "completed_without_physical_dispatch": null, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1496, "physical_inputs": null, "selected_decisions": 1498}, "blarglike": {"completed_actions": 0, "completed_without_physical_dispatch": null, "cpu_opportunities": 1496, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1468, "physical_inputs": null, "selected_decisions": 1496}, "cavebots": {"completed_actions": 0, "completed_without_physical_dispatch": null, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1494, "physical_inputs": null, "selected_decisions": 1498}, "off_line": {"completed_actions": 98, "completed_without_physical_dispatch": null, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1338, "physical_inputs": null, "selected_decisions": 1498}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 98, "interrupted": 14, "started": 136}, "terminal_executions": 98}`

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
Value: `{"deadline_comparisons": 99, "games": {"asteroid_capitalist": {"count": 26, "median_s": 7.3552225, "p95_s": 15.19955}, "blarglike": {"count": 23, "median_s": 10.937785, "p95_s": 35.197249}, "cavebots": {"count": 23, "median_s": 7.432361, "p95_s": 20.586479}, "off_line": {"count": 27, "median_s": 7.524744, "p95_s": 16.05262}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"gga-1:asteroid_capitalist": 21.014283561962657, "gga-2:blarglike": 30.556894221983384, "gga-3:cavebots": 19.610346906993072, "gga-4:off_line": 26.4361585379811}}`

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
Value: `{"attributed": 0, "covered": 0, "cues": 1, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:asteroid_capitalist": 21.014283561962657, "gga-2:blarglike": 30.556894221983384, "gga-3:cavebots": 19.610346906993072, "gga-4:off_line": 26.4361585379811}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"20261206_1553_r01_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "20261206_1553_r01_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "20261206_1553_r01_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "20261206_1553_r01_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "gga-1:asteroid_capitalist": {"actionable_guidance_delay_s": 20.77661124500446, "first_observation_id": "gga-1:asteroid_capitalist:8", "objective_request_delay_s": -0.0012013179948553443, "provisional_before_first_decision": true, "validated_objective_delay_s": 20.800312231003772}, "gga-2:blarglike": {"actionable_guidance_delay_s": 30.27347319299588, "first_observation_id": "gga-2:blarglike:8", "objective_request_delay_s": 10.055319460050669, "provisional_before_first_decision": true, "validated_objective_delay_s": 30.294394134019967}, "gga-3:cavebots": {"actionable_guidance_delay_s": 19.37871247099247, "first_observation_id": "gga-3:cavebots:8", "objective_request_delay_s": -0.0034065819927491248, "provisional_before_first_decision": true, "validated_objective_delay_s": 19.40305161604192}, "gga-4:off_line": {"actionable_guidance_delay_s": 26.222270857018884, "first_observation_id": "gga-4:off_line:8", "objective_request_delay_s": 10.030782031011768, "provisional_before_first_decision": true, "validated_objective_delay_s": 26.233779337024316}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `76a607330ccd4d85b8bb31528bcfd2e7` at `Nones`.
Evidence: `episodes/20261206_1553_r01_asteroid_capitalist/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/gga-2:blarglike/trace.jsonl` event `0e43346a753e4d37b19ea9ef6319b437` at `Nones`.
Evidence: `episodes/20261206_1553_r01_blarglike/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/gga-3:cavebots/trace.jsonl` event `ff8d3281f7af4f4dac570992c0eabc10` at `Nones`.
Evidence: `episodes/20261206_1553_r01_cavebots/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/gga-4:off_line/trace.jsonl` event `8a64c7966eee4d65b45e6d8e03e742a7` at `Nones`.
Evidence: `episodes/20261206_1553_r01_off_line/trace.jsonl` event `None` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 3657, "association_rate": 0.0, "associations": [{"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "171515b515c5460ca692fbb84c30d5b0", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "8f3ee4420b1a4234b1fb8abc5f756320", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "3fd6de8fdd34420c813795f16520df74", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "d6f9ce5c99bd43d788ffa70592ecfcb0", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "eea52851f1b44104abb63367011c8ed1", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "b3f0dda620fd4eec959aede0e96c1863", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "a3dc9916e5cd4840b79400c732003ea0", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "8bd751bbe3a64723b13fce997f674ac8", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "85be696b3f124f9b97d21c2521e51cfb", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "fef40ad572cd4945b497127f89140ea1", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "120060b28d9b4e8392393bf442ebaabf", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "d95ef7dce8924119adb027c0d6bbffc5", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "0af8050b2f4048e9b237fecee3653c4a", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "f4df55ac9cd244f9af8b6cb3b364dda9", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "e24e474892d3420ca50b525884a48aa2", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "84612879c5bd40488644edea9ca7b203", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "4fe553d4cb784137a3eefd3e92871582", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "7db59aefcfe940d6aa7254ef5c7a1870", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "4713d4943df44b948be4df7e866ea811", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "d4ef99567b764c388309736546f14f66", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "eaf3a226a4fc43eab3abdefc4718a1e3", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "0a8bfc944ee1463a97df8cef7bf86ed7", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "8f4c704b94c34808817d1ab942787171", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "d6edd2828041429981cd836e2aef1f54", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "d1d0747e0c594ff3a799b4d7c3492bea", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "6298e8755c06460ea9e27fc9f158615a", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "56f81f9037d54f8c804c8ce798e50589", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "8e9547945c5a450cb4bbf1cb01bdb187", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "b699e2a11a6646288afb791d1670a2d4", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "99f5416fbb7a43248ee31ca3c6eadbd4", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "b4b1aaad52d148aead69fca0f2fb8b41", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "d1f97544ab4a45faa6fc580915fbfea9", "guidance_request_id": "a42d34899d674b0ba345e0719d7123a7", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `171515b515c5460ca692fbb84c30d5b0` at `21.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `8f3ee4420b1a4234b1fb8abc5f756320` at `21.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `3fd6de8fdd34420c813795f16520df74` at `21.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d6f9ce5c99bd43d788ffa70592ecfcb0` at `21.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `eea52851f1b44104abb63367011c8ed1` at `22.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `b3f0dda620fd4eec959aede0e96c1863` at `22.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a3dc9916e5cd4840b79400c732003ea0` at `22.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `8bd751bbe3a64723b13fce997f674ac8` at `22.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `85be696b3f124f9b97d21c2521e51cfb` at `22.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `fef40ad572cd4945b497127f89140ea1` at `23.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `120060b28d9b4e8392393bf442ebaabf` at `23.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d95ef7dce8924119adb027c0d6bbffc5` at `23.4s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 21/21.
Value: `{"discovery_events": 21, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 21}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 1204}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 5846, "malformed": 0, "scene_transitions": 4, "trial_events": 5842}`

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
| F7-06 | Exclusive execution ownership | Missing evidence | R-08 | INSUFFICIENT_EVIDENCE |
| F7-07 | Intended versus dispatched input consistency | Not applicable | F7-07 | NOT_APPLICABLE |
| F7-08 | Execution completion and cancellation | Partial | R-07 | PASS |
| F7-09 | Key and mouse release correctness | Missing evidence | R-08 | INSUFFICIENT_EVIDENCE |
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
| M-02 | Response contract and schema validity | Missing evidence | R-06 | INSUFFICIENT_EVIDENCE |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Missing evidence | R-06 | INSUFFICIENT_EVIDENCE |
| M-05 | Inference latency and latency outliers | Covered | M-05 | PASS |
| M-06 | Context budget utilization | Unimplemented | — | — |
| M-07 | Redundant prompts, screenshots and history | Unimplemented | — | — |
| M-08 | Useful proposal generation relative to inference workload | Unimplemented | — | — |
| T-01 | Trace schema and required fields | Covered | T-01 | FAIL |
| T-02 | Event ID uniqueness | Covered | T-02 | PASS |
| T-03 | Event sequence integrity | Covered | T-02 | PASS |
| T-04 | Timestamp consistency | Unimplemented | — | — |
| T-05 | Correlation ID and reference integrity | Unimplemented | — | — |
| T-06 | Request, proposal and execution lifecycle reconciliation | Covered | R-07 | PASS |
| T-07 | Trace drops, persistence errors and completeness | Partial | T-03 | PASS |
| T-08 | Consistency between traces and reported aggregate metrics | Partial | R-12 | FAIL |
| B-01 | Benchmark configuration matches declared protocol | Covered | B-01 | FAIL |
| B-02 | Game and episode coverage | Covered | B-02 | PASS |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | FAIL |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


