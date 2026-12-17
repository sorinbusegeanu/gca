# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "gamescaling", "benchmark_version": "V10.2.96-gamescaling-direct-fresh-proposals", "duration_override_s": 30.0, "duration_s_per_game": 30.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gamescaling", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: INSUFFICIENT_EVIDENCE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: No spatial.world_state trace events were recorded.

### S-02 — Validated player identity evidence: INSUFFICIENT_EVIDENCE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: No input-grounded spatial identity events were recorded.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261217_0749_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "historical_context", "compatible": false, "reference": "V10.2"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 1549, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_visual_assessments": 0, "inference_attempts": 50, "inference_calls": 50, "inference_failures": 0, "owner_transitions": {"count": 3, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_cpu_gameplay", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:344", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:428", "reason": "continuous_cpu_gameplay", "to": "cpu-selection"}]}}, "bytes_written": 2403850, "dropped": 0, "dropped_essential": 0, "events": 1517, "finalized": true, "flush_complete": true, "flush_duration_s": 6.955998833291233e-05, "instrumentation_overhead_s": 0.07792667916510254, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 38, "saturation": 0, "serialization_s": 0.03140358455129899, "total_instrumentation_overhead_s": 0.07792667916510254, "trace_bytes": 2403850, "trace_writer": {"bytes_written": 2403850, "dropped": 0, "dropped_essential": 0, "events": 1517, "flush_complete": true, "flush_duration_s": 6.955998833291233e-05, "instrumentation_overhead_s": 0.07792667916510254, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 38, "saturation": 0, "serialization_s": 0.03140358455129899, "total_instrumentation_overhead_s": 0.07792667916510254, "trace_bytes": 2403850, "write_errors": 0, "writer_busy_s": 0.10894027145695873, "writer_terminated": true, "written": 1517}, "write_errors": 0, "writer_busy_s": 0.10894027145695873, "writer_terminated": true, "written": 1517}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.075835, "p95_s": 0.0852, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.00224834123326328, "p95_s": 0.0033542769961059093, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.09764, "p95_s": 0.1074, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: INSUFFICIENT_EVIDENCE
Expected: Model inference and response parsing complete successfully.
Observed: No inference lifecycle evidence.
Value: `{"actual_timeouts": 0, "completed_requests": 0, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 0, "successful_responses": 0, "valid_empty_actions": 0, "valid_empty_requests": 0}`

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
Value: `{"blarglike": {"decision_count": 149, "lifecycle_owner_samples": 149, "lifecycle_samples": 149, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 114, "completed_execution_ids": {"count": 114, "samples": ["06948350ba4b45f5ac91a9f8a1743a1b", "07bd7d947b1449ea884d04fede6e0a00", "08c32604b423471fa517eea4ab605b73", "0930968289424993bd776b6f6e51cf1d", "094a07f787474983b7824071d029c4cf"]}, "completed_programs": 32, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 24, "samples": ["094a07f787474983b7824071d029c4cf", "17652de8d43f48adb3d6d10315eb71b4", "1d262e1573c14401815c54a170685fd5", "2c3d829abdaf44aabe610daccc757815", "36ef09c053e842929783c45fce4559b4"]}, "cpu_opportunities": 59, "cpu_suppressed_by_lifecycle": 59, "dispatched_actions": 90, "effective_actions": 114, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 90, "samples": ["06948350ba4b45f5ac91a9f8a1743a1b", "07bd7d947b1449ea884d04fede6e0a00", "08c32604b423471fa517eea4ab605b73", "0930968289424993bd776b6f6e51cf1d", "0c357616e3624690b69a93fcdf13e8e1"]}, "physical_inputs": 556, "selected_action_decisions": 115, "selected_decisions": 149, "selected_execution_ids": {"count": 115, "samples": ["06948350ba4b45f5ac91a9f8a1743a1b", "07bd7d947b1449ea884d04fede6e0a00", "08c32604b423471fa517eea4ab605b73", "0930968289424993bd776b6f6e51cf1d", "094a07f787474983b7824071d029c4cf"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 32, "started": 32}, "terminal_executions": 32}`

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

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: blarglike: uncertain/unknown 29.600/29.600s=1.000 > 0.500 (uncertainty branch)
Value: `{"blarglike": {"fraction": 1.0, "lifecycle_s": 29.599999999999998, "observed_s": 29.599999999999998}}`
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 29.599999999999998, "observed_s": 0, "program_success_warning": false}}`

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
Value: `{"episodes": {"20261217_0749_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 149 | 223.683 | 0.00224834123326328 / 0.0033542769961059093 | 0 / 117 | 117 / 0 | 0 | 0 | 117 / 0 | 58 | 0.24983128551734965 / 0.2996729600126855 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 117 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 58}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 149 | 0.00224834123326328 / 0.0033542769961059093 | 0 / 117 | 117 / 0 | 117 / 0 | 58 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 117 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/117 | 0.0% | no attributable action-effect or objective-progress evidence (117) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 149 | 0 / 0 | 556 | 58 | 1.0 | 0 |
| 30.0–39.96733535500243 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `5c403c1508d44c3b87bfa288adf49f87` |
| 1.2 | 0 | 0 | 0.0 | 0 | `581c251240f44b9d9632d321c4514092` |
| 2.2 | 0 | 0 | 0.0 | 0 | `f0fdb3a59c9745f6bb887ba2e0218f9c` |
| 3.2 | 1 | 1 | 0.0 | 1 | `227b80adb14d4ae3829434128200cc85` |
| 4.2 | 1 | 1 | 0.0 | 0 | `b19313050ba34aeb98dd6f993ccbc740` |
| 5.2 | 1 | 1 | 0.0 | 0 | `3b88edd642f34109936841cacfde482e` |
| 6.2 | 1 | 1 | 0.0 | 0 | `657982ae81b14c8ab8baa9c1d81ae89f` |
| 7.2 | 1 | 1 | 0.0 | 0 | `e50f92ce056548078c4ece149c81609f` |
| 8.2 | 1 | 1 | 0.0 | 0 | `882823ccb2974beb9b2040328f794949` |
| 9.2 | 1 | 1 | 0.0 | 0 | `e7abb2c9c307492a86db29e5d4b96102` |
| 10.2 | 1 | 1 | 0.0 | 0 | `4c95abefd79a471ea3eef3aecbdf7786` |
| 11.2 | 1 | 1 | 0.0 | 0 | `d619dff22a024744b3561d2c19d86b6e` |
| 12.2 | 1 | 1 | 0.0 | 0 | `6715fa09f75f4446b074b399c2b6ed1a` |
| 13.2 | 1 | 1 | 0.0 | 0 | `45fcdd7f34cb4663aa865cca49ed9ca4` |
| 14.2 | 1 | 1 | 0.0 | 0 | `1a005116803342c4a4e173e6a860053b` |
| 15.2 | 1 | 1 | 0.0 | 0 | `0c81b5eaef6343e9ad73d52f13adab43` |
| 16.2 | 1 | 1 | 0.0 | 0 | `480d4d37f0684155a5466350bbf02975` |
| 17.2 | 1 | 1 | 0.0 | 0 | `25883f07f5d143238dacb08eeb507872` |
| 18.2 | 0 | 1 | 0.0 | -1 | `2d422e4ea1cb4dc587ac2248d4e9951d` |
| 19.2 | 0 | 1 | 0.0 | 0 | `0c48b836989b4a55ba146e3bc5af0dac` |
| 20.2 | 0 | 1 | 0.0 | 0 | `3337f63d54864b3fa0ef5a5b14f86f58` |
| 21.2 | 0 | 1 | 0.0 | 0 | `c0960ef522d1493fba8a3f22290c862f` |
| 22.2 | 1 | 1 | 0.0 | 1 | `fd0c09e6d93d43be8be41fd1a279a820` |
| 23.2 | 1 | 1 | 0.0 | 0 | `1cf9b949add847d99e7bd240f2744595` |
| 24.2 | 1 | 1 | 0.0 | 0 | `814a17e8286749d5ae35a3c171be305e` |
| 25.2 | 1 | 1 | 0.0 | 0 | `7da31b24538e4d3f8e18dfcbeb36a6e6` |
| 26.2 | 1 | 1 | 0.0 | 0 | `42efecd8a3e645aaabbe32301576beaa` |
| 27.2 | 1 | 1 | 0.0 | 0 | `70835b7c253e4591b4e8b8468fcc052c` |
| 28.2 | 1 | 1 | 0.0 | 0 | `8d950ca0cdb54ec28706e456823534ae` |
| 29.2 | 1 | 1 | 0.0 | 0 | `9bf00a2e40a94852b6675ab9e9ddaab0` |
| 30.0 | 1 | 1 | 0.0 | 0 | `b359a7d07ab34909a2abcdbb622ee30e` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=117
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 94 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=94.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261217_0749_r01_01_blarglike_blarglike

- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 6e65a5ac6b1e4dd39bf7c7adf1e94e87
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33f7998ed9e645fe8afc3b7b8aa16cde
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 9d69ad293fc34264852f629619528234
- **0.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 2050b4d9672f47518dc3ca9dc2efd74f
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5fe361bbb1fe48758589231aece3662e
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: 074ca6d5b6c74729aa45396966f92ba0, 22ed42f8bae84ba3968e3a90aa27c5d1, a1385532b8904145903d82f84f81f355
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ced7eddd90de4ad18a414c5b2b7cee51
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.4s; refs: 03fd270d5d8f489d922cd4eb477573b6, f0ea10a09c534fa3817c780008b4cfa6
- **1.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: aa31bffcda2648e8ac755784135282f1
- **1.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bb33d49ee87d4c868e239edebb2f1f24
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 47cc8f271cc54773b55378cb471a2261, c958b3b304d84705a2d64811fb6228f4
- **1.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: c1569b3e13604660ab007561dc34593b
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 36c456c7fd4344e29273c51cd8f0264c, 9768cc81d2cf4b55b1edf4a2a5bdbfbc
- **2.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 9f6b0d23cba2488d839bb2d4563773ec
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 35233de7541a4fa3ba84c74326cbfa14, 354d683108e645b4a3501c2d7b3a07ed
- **2.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 2cb884f1451c46de9fab44b393847cba
- **2.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 3435effffe25492c91dafc3c954fe02c
- **3.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowLeft"], "mouse_endpoint": [800; refs: 7bdc0b4852264083acecad3e29f247cf
- **3.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b7b5e4e1cb74c36a05514113b25e590
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:60; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0dd03e9f39cd4f6da19782ed5d36f231
- **3.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2446add3335f46d1acce0887e3e1b3f1
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:64; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: aee02260aace417faaa7866bed195751
- **3.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: f4c6d48d53cc470e82b603e2ca18c7d3
- **3.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 061e7fef55ee4df096996a00be0e8262
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6944ce69fcb040a1b19dbf4f1de08d24
- **3.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowUp"], "mouse_endpoint": [800, ; refs: d209fe0195534936be5c3ce703762432
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b215a12af0e4773892e84f6ba5c4391
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fa0243faa5b545a691e91df926fffcbb
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e405705e483465f90e22d71c4eea210
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:76; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 075dea60f0c348d7a71b5b372a2e3756
- **4.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 6c370e1ef036451c8d74cd677d74dd9a
- **4.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7632400f072c4acca5d334bb556b72ec
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e1fe156e89f45afa9f509aacf6ba20c
- **4.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowUp"], "mouse_endpoint": [800, ; refs: 57bc3aaea0714076a4cbbe2620d7d1b1
- **4.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7d6ff23e6b8453bb51ca12c3114b6e6
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:84; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d7a0cf246fe545df965babba487d273b
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e75c1e47f9f644b5b6148d26a54a70e0
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:88; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 4.8s; refs: c80ac1f6b79d4565af05c07a8c18ebd0, 5313315a7b1141cf9f7fa687bbe40d04, 1a3a48ac967e4cb2a3774a67b96b164d
- **4.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 87e3f5e422e74438ad82676d737e6912
- **4.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 65eb98ee3cb74e65a010f1deb24a8d58
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"], "x": 800, "y": 500}, {"buttons": [], "dura; visual=unclear; refs: 8b5276233f084f9c966ca84f573c782c
- **5.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowUp"], "mouse_endpoint": [800, ; refs: d1cc4b19b88b4b8da5c8aefb06443355
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 14581bc1f1724c8db0b4155b0699ee8b
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b255c299bd334d549387ce2e5d84dd22
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b9bcd2576ed40b0b1dcc423efdf3896
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"], "x": 800, "y": 500}, {"buttons": [], "dura; visual=unclear; refs: 62c52d6c7fec41408ed800094aa960a5
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ba3185b3db54075b070d55745522c3f
- **5.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 735057225a7b458a909e4dc5522891de
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 035542f61b9f4d19bebc7f74ed28268d
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"], "x": 800, "y": 500}, {"buttons": [], "dura; visual=unclear; refs: 21886f2f7db94facbc9aadbc313d8da3
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c56158554f454943b53642b66ad1f85c
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 216e01aa0cf948c6b6bb4ef0e9b0be4a
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec09ed7ff9cb404db56026ae71cfba8f
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"], "x": 800, "y": 500}, {"buttons": [], "dura; visual=unclear; refs: 90028d1d4d5048209d6b520d1189ec26
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 997e3e2eeec64c918f8e5e5129a20752
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d0d318df3dc4ed7b0965135cb56bc1b
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95d40161c4e14bd5b4f77470a9a312bd
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 07f666fa27804551bff6f2f7fd6d9b6f
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3164b411b5154c2093968253ac7ac876
- **6.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 93edbbdb0f2d447ea879d1078909ebd5
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a285cde958d3429b9a419e15b499861b
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:140; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 7.2s; refs: 513bce9bf3044652bdff2630f870ddb9, 70a30d45ff6449d5912fe33fce9a03e5
- **7.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 2dd371f1ba3b4d8a932ffbcd60d97525
- **7.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 515bcf8452d546cf8a38fd0870b7bcd0
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"], "x": 800, "y": 500}, {"buttons": [], "dura; visual=unclear; refs: b896f72871174856b7aac69308cc6597
- **7.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowUp"], "mouse_endpoint": [800, ; refs: 62e6ede8427b4b4aba3dd585b6f1dc33
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5aecad0bc6104709a4916b294d3b0784
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5af3026c36eb4d79bd652ab3c62f7395
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 66d02c972ca6406e98dd7bc1027fd83f
- **7.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:156; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 6b39963f7d90487c815ef732160d9fc6
- **8.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: e33c254b03574123b091d3a7a9eb87bd
- **8.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 97de7d2fbd5e4aea85fb097a9905ee6e
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"], "x": 800, "y": 500}, {"buttons": [], "dura; visual=unclear; refs: 55713769fc1846459384d2d44d2492b2
- **8.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowUp"], "mouse_endpoint": [800, ; refs: e95156686e16401fa0c57f6cf5721969
- **8.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8da4ff2cadcb4c08a8a296ea3b9eccae
- **8.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 05f563649b284be8a08497883d25fc70
- **8.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dbd9641869194d0083691070970df10e
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 172dbf3ec16b44418a80b14d092874fd
- **8.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 379ca32699f5432f90eacf96bc1f6d96
- **8.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1e8e221fb0e74aba98af633c090848bc
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 27d76c2a9bf7466c8a37cfe78f0ba85b
- **8.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowLeft"], "mouse_endpoint": [800; refs: d3491985364a4293b56b0d12e58a1fb4
- **8.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4b875315f4e4d5e90fef4afc77f6b7b
- **8.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4ebc9b0c869a43aeb56af75551fe33f2
- **9.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b283aea1bfe7452ab4de4baac2f65504
- **9.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:180; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 9.6s; refs: 6cb959bc2c29443984f1bb557f3b6624, bf41d4995a674ebaa0e8d48de61ec33c, b58bd29fe11d4bc681424a8c769f1134, +1 trace refs
- **9.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 5b99f55878fc432798607eee95b2a3e8
- **9.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fba93b31c1bf47068b1de216484eb3e6
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: f168eb49b09d41c68056259db836784f
- **10.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowLeft"], "mouse_endpoint": [800; refs: 65ad99ad4ecc4bc884c89c35a020dcb1
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 407440d5c0ef40efa8e21ab6f0006492
- **10.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b325953c1264a86a54a85886395f1f7
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95cdbcf6ac8a4820a27e0b31adc15184
- **10.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:204; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 10.8s; refs: 513d175500a24e5c81f4ce26b466ab4f, 360f08f112824b4082ac4b02a163ccfd, 54c74a25a8544c99b3c52a7a233bfef4, +1 trace refs
- **10.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 3bb1e18eb4e74420b13f8a5faf8979f0
- **10.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7efa9cc87d4346b7812c78ca57491111
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb682af6c2b14404959cf920038b0e1b
- **11.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowDown"], "mouse_endpoint": [800; refs: 7ba9805deeb84f91a509bb9a2808caa1
- **11.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e3a40c9f3a64084b4eadd0649f18628
- **11.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a11aa76510724573bbf58b99259bc94b
- **11.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71af6b7e85634c22b1fe27a6df8e6127
- **11.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:228; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 3abaf1ea8a2342b3a056621fd2347c43
- **11.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 320c3124f0c547548fb2595d27651a23
- **11.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: eabf01df6cfe4efcb056c7b8127321af
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"], "x": 800, "y": 500}, {"buttons": [], "d; visual=unclear; refs: ba2c3abb65e04511b813da98ca2506c4
- **11.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowRight"], "mouse_endpoint": [80; refs: c87139da327a4cbd98c7eedf9ef5f9b9
- **11.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7d86e9ff30f34e6ca203264cdf45f6ad
- **11.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 49b08587a86e4748a003d2fa6eb7fa44
- **12.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9c54a10aebed46d18774cbcb83907756
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:240; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: d6f7d76ee7674349899bd9fa0934d63c
- **12.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: c4a550372bb74a1cbdd126308e401551
- **12.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 165f06b7cd3148a9896481fb77de052f
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7b5a8861c53a4648a308eee55097836a
- **12.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowUp"], "mouse_endpoint": [800, ; refs: 845676a8fdf64b22a75e38f28071b940
- **12.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 284d558f3c994ae5af32d7121ded8d33
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:248; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 12.6s; refs: 70598888f6a84210986a93494c7f504b, 5e714d3e1459409fb760715983b4aacb
- **12.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 686c987fed1b481a89752d2748f7aa0e
- **12.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"], "x": 800, "y": 500}, {"buttons": [], "d; visual=unclear; refs: d69ae657f34c45708c677868f66179f1
- **13.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f74cb214cb2a44da9b78b520d8468bcd
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 258ef2c4abd14bd089f0f452d72c5b43
- **13.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 08f756d055a34ea887869f65420ff825
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:264; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 13.8s; refs: 68090f0f557149c7885f51276dbe20d3, 8a03128ecc76421d8aad70dbb6507edb, 65df0920cdf848e3b6ca7e6fe238013f, +1 trace refs
- **13.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 69127cb65b724616b9bcbabfc9cc8f32
- **13.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 40367539e4e942fd8fef9aca9ba192e3
- **14.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 74aba566afa244c0816043657dfb0b7b
- **14.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowRight"], "mouse_endpoint": [80; refs: c1bb726d8e0e43f7bafc59eef33a6ee6
- **14.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28f005779f1546a4959945d4e64f7968
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 819425ef79164ab1a498e0ab60f1945d
- **14.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7160eb7cb16a496fafb4bda3598a5d6c
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:288; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 081ad0ba18ec493e9891a6290d4c5b59
- **14.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 2695fa183fc14a67af62ca6a42a4ff6e
- **14.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 24658c7d2eb04d8b93597e83a1f67cf8
- **14.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 94a53c8af9fe4749aa6fb7926f9e35a1
- **14.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowUp"], "mouse_endpoint": [800, ; refs: a58cfd37eb894a34af6300768132acea
- **14.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 352ab46e1b534ccb958fda91f821ce8e
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4d6d21b5d83a405abf8e32492c1fc0d5
- **15.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d6bd388db3742938dac24e0b824010f
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:300; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 15.6s; refs: c0e9fe5d54584d3a88262d4b41710393, e43626208b1049de8adb0f1a94740a2f, 758a1016cfd747cd8479e157163dc488, +1 trace refs
- **15.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: dfe1dcdb326e48b8a9c609f83e8a87f3
- **15.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ab365dfe497a42b6bc2d1eb172d3a0d4
- **15.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"], "x": 800, "y": 500}, {"buttons": [], "dura; visual=unclear; refs: 46a57975087c43e380a8eb35e7c0ec69
- **16.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowUp"], "mouse_endpoint": [800, ; refs: fb33fc234dd04251a25a2c065e843e10
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 751789779bc8465eba223e470377708a
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2502a0d989c4d33a2009d4f703a4ad0
- **16.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e5943e11b9bb4209a434bc228b597fae
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:324; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 6b3c5a39606c4042a2a3e1bf4915862e
- **16.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 28ae9326bcab4006af9fc0865d8ba999
- **16.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bde180515c054dc3ac556f584aee9236
- **16.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 086f95fec66c4ed1a8669138589354f3
- **16.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowDown"], "mouse_endpoint": [800; refs: abcef516c6444d898a36e6033e649476
- **16.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 93d686c061e0401f838aad1d77e7d30e
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f880b3aec30546e5a8d9a69d0795a793
- **16.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3fa863e26a2d4b249d364fc5bb21b3d4
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:336; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 17.0s; refs: 86589f0a252e434ba5955aa351351d5b, a9ce810ca7db4cdf9bfbb78c0fec579e
- **17.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 458d679127f9421d8a06d61997bac153
- **17.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 944632b9909641d2b450656f181f18c2
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:344; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: aade8103f2db43b184600a9f2cdcaeb1
- **17.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: a465fb9df28242a58f3536c6b15f1cec
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:348; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 20 times through 21.2s; refs: d3424903d59c4a0bb6be73575d2b2bbc, 5dd52dff4c394a9fa7aee372ecec6184, 5a4ecb77d09e4d12b3767ba4b07cc58b, +17 trace refs
- **17.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01e7fb016c5246949446d799a92cbc88
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:428; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 22.2s; refs: 5e07ae18137c4f918f22e939b4dc9386, 638b31fddd7545d19d8e051ee8c56d70, 525cbb422fe64d7ba3e85bd1c884d48a, +2 trace refs
- **21.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: ddd4d928fca54e25b21ef20b9e06f5fa
- **21.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 469c294752914dcc9e8d8cd370f2d2f2
- **22.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 49d7bf99d2a54aa3a277d8118c711755
- **22.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowDown"], "mouse_endpoint": [800; refs: c896d9514f704a43afaa7d2f2877c627
- **22.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0457e8822d3b48d3a992aee0b169c111
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 89c6ceb95e2c4ba3aa2a5c7611f903ed
- **22.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0caa701ce4944708ab9f84e020f34408
- **22.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 1a1fdbd52b4341739160a7094d54ad91
- **23.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ceeef8794f34f558ca52e31d9ca4bf3
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7106a96ddbcf44aeafb3866a6426db52
- **23.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ceece06e75f740d4881e339b30b91df5
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:464; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 23.6s; refs: e67847a71bdc4c99a4049c2206e62468, c5c64ee67ce64a57af4a8626f123bdd8, 0d4ab11e47514057a5431d887289276f
- **23.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: dd1398f8139646c0a0afca74a0c79f1d
- **23.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3abacb03d6ac440ebe6401f5dd7dcd71
- **23.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 7afb9ac742a84c069d85cfc3b413e3be
- **24.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowDown"], "mouse_endpoint": [800; refs: ac15d6b95bcd4751a3817b170bcf33a9
- **24.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b2a298b0e33e4558906ea4b76e776ee9
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d0b0769a8d6941baa3953942bf925a6d
- **24.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0960864e407343e3836a75cdb8012136
- **24.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"], "x": 800, "y": 500}, {"buttons": [], "dura; visual=unclear; refs: cd9c472a04fe4022b2181ff7af717bf0
- **24.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 61e721d3711247bd930fbb3764c60f49
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4eb5521423f34ff7a13624f8935e7d83
- **24.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c816c2b8b83b47dab16545bcf9ace310
- **24.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 030a2a25f8314b2ebcc457242cc16826
- **24.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ea7ac3c66c24bed8d0f00593b61b37b
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6972bff195a7454ba9917b59df3e314e
- **25.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d188c2111d244b27b3e9863b131d4186
- **25.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 17d97bcd5c0c4e418566f901c6026efd
- **25.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b21f73888fa14991a528e26cd2341d6d
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a85487d391f14512bbd1aa96e1329205
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0b3be60cb37640289852f446bf0b2eef
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:508; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 25.6s; refs: b5334d99576e43deaad5110a7f80ba72, 1afe5cb0c296430982a45cf8156d34e6
- **25.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 7b588a0c47cb4a8592def0fdc3b41a45
- **25.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 74c8e9d318284ec18fe3c9f369886a4f
- **25.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: edc8662c37c4402396935b4ccd152c6c
- **26.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowLeft"], "mouse_endpoint": [800; refs: ad91f58fadb1400988ff5ba7c26cdc85
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4df1a90b3e74d8e9052467b39f735e6
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b73c3d6e32bd4c2c9ecb947b8a1a17dd
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6fc7773e4de46c997f7bb936b7e35d6
- **26.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 2bba22b6e98749379390637a1c7a5cfd
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1567bdf380ae481b82e5c5f0081e17b9
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 338037c798a242038c21f18c8779c23f
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ea230be9b58548bc9ca3e20a41ff1c3b
- **26.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: f43f115b9c854c908cf90a7fa69e1ccd
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51d217007a474a8f828e161f41be8f63
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:536; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 27.0s; refs: eac3e681011a403f91860b8c324c72c6, a2c1c3c65f2849e584893751efa2c056
- **27.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a7c145d6320445c1815c854c9d4040dc
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:544; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 9ae2f5da181943dc8f3b40cbfda5d71f
- **27.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 4c8f98d6be5c4030a03b118e93302443
- **27.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ecd4b1327e124116ba7cbdfb70369b69
- **27.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 2174183fd9f34cebbcdcd5cb05da3888
- **27.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowLeft"], "mouse_endpoint": [800; refs: 5855959732ca45889c5a2bc00325d7cc
- **27.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c184d3dff2fa488ca630208af839c6dc
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec634f8ecbba4ce293e943356bf3f23b
- **27.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33f0b3e5601641b39c026539ca3ccb9f
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:556; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 28.0s; refs: 07755a3fe85544fd856759a89cb4d2a5, 0ee7967980654540865a1314a1f61913
- **28.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 9ccc0e1bc9f045bdbcc50de795ef87bf
- **28.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 000cf2169c8d457997b52b67ad53e108
- **28.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 738497d027a04ac7959f02186ed5f628
- **28.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowDown"], "mouse_endpoint": [800; refs: 53a783cd676745c68987ea0cecf74e48
- **28.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 322401afc707438989334e016dce473b
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ecd82b32eda943378e3480676b971f73
- **28.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47e04b23214649c6b186e906ce1c290a
- **28.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: fb1c097ab9ab4a23b82dddf372051a08
- **28.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6670113252f44576801dde453a06b9b1
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f12bc42e1baf446fa050b95d6e3b72e5
- **29.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0813346b69604354be939e0a411ab0c5
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:580; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 29.8s; refs: 0e1183c8a52244e089011f15c6ba545b, 637c9e4db76941e1ac490d79a559acbb, 82995afa70d74169bd9479d065c7afab, +2 trace refs
- **29.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 1f517f2aa9e24fc8abd826fb7c323932
- **29.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b2d7248b8f6e454a8c02d010465ba77f
- **39.97s | G4** Inputs released during interruption; refs: cda749a108e14dc8b503db1641a88630

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 9; Not applicable: 6; Partial: 6; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `30.275s`; investigation duration this resume: `281.733s`; cumulative investigation duration: `281.733s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1393.014s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V81-05 | complete | complete | 76.561 | 200.0 |  |
| S-01 | incomplete | incomplete | 70.789 | 200.0 |  |
| S-02 | incomplete | incomplete | 70.788 | 200.0 |  |
| blarglike:visual_quality_not_assessed | complete | complete | 63.595 | 200.0 |  |

Codex reported 4 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


