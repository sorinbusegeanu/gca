# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: FAIL
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Benchmark configuration does not match the declared profile or its duration is invalid.
Value: `{"count": 1, "samples": [{"actual": "v8", "expected": "v9", "field": "gcastarter_strategic_prompt_variant"}]}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "step3-offline-v4_5_160-20270102_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.03329065300896287, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.03329065300896287, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V4.5.159-GCA-Starter"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V4.5.155-GCA-Starter"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 10144, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"agent_kind": "gamescaling"}, "bytes_written": 11158271, "dropped": 0, "dropped_essential": 0, "events": 10022, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0001226209569722414, "instrumentation_overhead_s": 0.37651584134437144, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.1338629787787795, "total_instrumentation_overhead_s": 0.37651584134437144, "trace_bytes": 11158271, "trace_writer": {"bytes_written": 11158271, "dropped": 0, "dropped_essential": 0, "events": 10022, "flush_complete": true, "flush_duration_s": 0.0001226209569722414, "instrumentation_overhead_s": 0.37651584134437144, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.1338629787787795, "total_instrumentation_overhead_s": 0.37651584134437144, "trace_bytes": 11158271, "write_errors": 0, "writer_busy_s": 0.3976610528770834, "writer_terminated": true, "written": 10022}, "write_errors": 0, "writer_busy_s": 0.3976610528770834, "writer_terminated": true, "written": 10022}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 599, "mean_s": 0.048215, "p95_s": 0.0501, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 599, "mean_s": 0.013551426277136763, "p95_s": 0.019705187994986773, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 599, "mean_s": 0.068219, "p95_s": 0.0881, "threshold_s": 2.0}`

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
Value: `{"off_line": {"decision_count": 599, "lifecycle_owner_samples": 599, "lifecycle_samples": 599, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "off_line": {"completed_actions": 315, "completed_execution_ids": {"count": 315, "samples": ["00fc37c9ca0943aa8bb98f6d5e3abdd3", "010dbd7e61144c5b8ea97c97071d76f1", "01ecc6e6eb134fb78e587d3dc1c531be", "0490a5a7f0044644997dc4b2cfe120fb", "06074453f7414c09ad3390a7da8ca1f7"]}, "completed_programs": 283, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 32, "samples": ["10751dea749b403a830d24d5c035bc69", "2ff22ce7e74d44f39c640bc839415209", "3168d7c142834d74bdb24cf981e2bbb1", "37ad8b6ebc9c4fa18e25cd7eb36cb8e7", "471b6f3e7aa14cef8b895271a9c713b8"]}, "cpu_opportunities": 284, "cpu_suppressed_by_lifecycle": 284, "dispatched_actions": 283, "effective_actions": 315, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 283, "samples": ["00fc37c9ca0943aa8bb98f6d5e3abdd3", "010dbd7e61144c5b8ea97c97071d76f1", "01ecc6e6eb134fb78e587d3dc1c531be", "0490a5a7f0044644997dc4b2cfe120fb", "06074453f7414c09ad3390a7da8ca1f7"]}, "physical_inputs": 412, "selected_action_decisions": 316, "selected_decisions": 599, "selected_execution_ids": {"count": 316, "samples": ["00fc37c9ca0943aa8bb98f6d5e3abdd3", "010dbd7e61144c5b8ea97c97071d76f1", "01ecc6e6eb134fb78e587d3dc1c531be", "0490a5a7f0044644997dc4b2cfe120fb", "06074453f7414c09ad3390a7da8ca1f7"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 283, "started": 284}, "terminal_executions": 283}`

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
Value: `{"off_line": {"fraction": 0.0016722408026755855, "lifecycle_s": 119.6, "observed_s": 0.2}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"off_line": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 119.6, "observed_s": 0, "program_success_warning": false}}`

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
Value: `{"episodes": {"step3-offline-v4_5_160-20270102_r01_01_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 599 | 298.821 | 0.013551426277136763 / 0.019705187994986773 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {}.

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 599 | 0.013551426277136763 / 0.019705187994986773 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 149 | 0 / 0 | 103 | 0 | 5.0 | 0 |
| 30.0–60.0 | 150 | 0 / 0 | 102 | 0 | 3.0 | 0 |
| 60.0–90.0 | 150 | 0 / 0 | 104 | 0 | -3.0 | 0 |
| 90.0–120.0 | 150 | 0 / 0 | 103 | 0 | 7.0 | 0 |
| 120.0–120.27265109703876 | 0 | 0 / 0 | 0 | 0 | 3.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `e6ca1725491c458aaf6590b5d1f28556` |
| 1.2 | 2 | 2 | 0.002560819462227913 | 2 | `537807f587ac4da18436833687a52ec2` |
| 2.2 | 6 | 6 | 0.0076824583866837385 | 4 | `61feb29d1e704baea7a06c4d38ed9102` |
| 3.2 | 10 | 10 | 0.012804097311139564 | 4 | `b760ab6aac624cda90d91222f11f50ca` |
| 4.2 | 15 | 15 | 0.019206145966709345 | 5 | `c4439de3c42d4aa59d36392e8442c46d` |
| 5.2 | 15 | 15 | 0.019206145966709345 | 0 | `8ac6b734bcb04445aad33bfc764b6552` |
| 6.2 | 3 | 15 | 0.019206145966709345 | -12 | `b74f706ec0904a068b59b42aa832c983` |
| 7.2 | 7 | 15 | 0.019206145966709345 | 4 | `8af8fe5a15cd49df93cb9d805b0cb289` |
| 8.2 | 7 | 15 | 0.019206145966709345 | 0 | `99afbc741af34101bda2ccb5ea1322cb` |
| 9.2 | 7 | 15 | 0.019206145966709345 | 0 | `87eaf5339e214410bdb277771025f321` |
| 10.2 | 2 | 15 | 0.019206145966709345 | -5 | `a4bc4e2cd05246c98ed94f2ea9ba4ab5` |
| 11.2 | 3 | 15 | 0.019206145966709345 | 1 | `4bb8655f8fbe49db91587c9fc7eaa9d4` |
| 12.2 | 8 | 15 | 0.019206145966709345 | 5 | `d72ef989aa1644a28557bdc7f1fb38e7` |
| 13.2 | 8 | 15 | 0.019206145966709345 | 0 | `e0284ee311bf4dfc808b8bf27196a09c` |
| 14.2 | 2 | 15 | 0.019206145966709345 | -6 | `84c691f8614140c688fa7e72b899c12f` |
| 15.2 | 6 | 15 | 0.019206145966709345 | 4 | `0c36872505d14b808ab529c9f2cf3379` |
| 16.2 | 8 | 15 | 0.019206145966709345 | 2 | `ad1c2b2db8d44862a7ca119f3d18872e` |
| 17.2 | 8 | 15 | 0.019206145966709345 | 0 | `6b7b547addba4dedab72976413d2ed5a` |
| 18.2 | 2 | 15 | 0.019206145966709345 | -6 | `8088da192fff488a8e441fc2afabf2e5` |
| 19.2 | 2 | 15 | 0.019206145966709345 | 0 | `ef6bbf4027d6418581c0f8044742ea73` |
| 20.2 | 2 | 15 | 0.019206145966709345 | 0 | `7e28eb0fbdae4668b01d66fbf47f00dd` |
| 21.2 | 2 | 15 | 0.019206145966709345 | 0 | `3f00fb1355ee4a1eb58a40f3361bf1be` |
| 22.2 | 1 | 15 | 0.019206145966709345 | -1 | `35b7da1d9cca4cc6a16edcded9cea60b` |
| 23.2 | 7 | 15 | 0.019206145966709345 | 6 | `cc4027ebced641d186d817a7d9467306` |
| 24.2 | 13 | 15 | 0.019206145966709345 | 6 | `1ea8ab477ce947d7b902687dd2cc417d` |
| 25.2 | 15 | 15 | 0.019206145966709345 | 2 | `99b63096752c4fc6935b09c92a0f5886` |
| 26.2 | 19 | 19 | 0.024327784891165175 | 4 | `75dc4afc6d054c9492b88e6818846cb3` |
| 27.2 | 21 | 21 | 0.026888604353393086 | 2 | `bd81efea61084b9293fcb2c7182d87cf` |
| 28.2 | 1 | 21 | 0.026888604353393086 | -20 | `ca6705ae0a9647bc9676cdebccaab0af` |
| 29.2 | 5 | 21 | 0.026888604353393086 | 4 | `f26b2a9053b345c9b8676b678426d4eb` |
| 30.2 | 10 | 21 | 0.026888604353393086 | 5 | `4e4f458ebd004ea7895da88d4d7a7c0e` |
| 31.2 | 15 | 21 | 0.026888604353393086 | 5 | `bd5e8b4b2c6844088666f8e45c71df60` |
| 32.2 | 19 | 21 | 0.026888604353393086 | 4 | `8b1aa7a6492b4b33aad26086693a6b9c` |
| 33.2 | 23 | 23 | 0.029449423815621 | 4 | `2cf2cbe14f694801bc70f9bc20e238e9` |
| 34.2 | 25 | 25 | 0.03201024327784891 | 2 | `1534cb131116490eb38d2a88296b8798` |
| 35.2 | 2 | 25 | 0.03201024327784891 | -23 | `b245e92371ab41f78cbd041eb1c4b61a` |
| 36.2 | 7 | 25 | 0.03201024327784891 | 5 | `bb79918d7515489e913fdfa427b1e515` |
| 37.2 | 11 | 25 | 0.03201024327784891 | 4 | `0d0485f6ff704018b4ade7144b847af9` |
| 38.2 | 13 | 25 | 0.03201024327784891 | 2 | `7f67f42388c14c0c802c5c155146c5d3` |
| 39.2 | 1 | 25 | 0.03201024327784891 | -12 | `b09b62a553c34a62bb5f529acbaacee1` |
| 40.2 | 2 | 25 | 0.03201024327784891 | 1 | `1a43acb4f7e84d2e91bf2d086b7d7bc9` |
| 41.2 | 8 | 25 | 0.03201024327784891 | 6 | `a8ab7f2612494a82a89e3a60a9995e5a` |
| 42.2 | 8 | 25 | 0.03201024327784891 | 0 | `34ea74ac3aa54cd4aed16641cef250da` |
| 43.2 | 2 | 25 | 0.03201024327784891 | -6 | `067205b84ba94843aeffcd33065b07d9` |
| 44.2 | 3 | 25 | 0.03201024327784891 | 1 | `4184a3ff14104420bf4b748ea91eb633` |
| 45.2 | 8 | 25 | 0.03201024327784891 | 5 | `61ae9de2983141d191bc756f84320e6f` |
| 46.2 | 8 | 25 | 0.03201024327784891 | 0 | `a3b49ca89c29404bab59e27eec8243df` |
| 47.2 | 1 | 25 | 0.03201024327784891 | -7 | `29d4f2725628407fa68cb9b534642dbe` |
| 48.2 | 5 | 25 | 0.03201024327784891 | 4 | `85a28108915b40b7804248be054e56c5` |
| 49.2 | 5 | 25 | 0.03201024327784891 | 0 | `425f0f14f5ce4d3fa121db965e8bda76` |
| 50.2 | 5 | 25 | 0.03201024327784891 | 0 | `6f84bb1b010e402f89206725566496b8` |
| 51.2 | 5 | 25 | 0.03201024327784891 | 0 | `c50d1e9f82194c63a1c7e18d80c49ac8` |
| 52.2 | 1 | 25 | 0.03201024327784891 | -4 | `e36256cd4df043008d5f6db5ac0e1aec` |
| 53.2 | 3 | 25 | 0.03201024327784891 | 2 | `4bb35c01fbb0431d88f30858b84670e9` |
| 54.2 | 8 | 25 | 0.03201024327784891 | 5 | `f21dbcc5e83d46ccb92b488eebb348eb` |
| 55.2 | 8 | 25 | 0.03201024327784891 | 0 | `31e4aaf3229b43b3956573fd12193b8d` |
| 56.2 | 2 | 25 | 0.03201024327784891 | -6 | `876cec93162a44248d1418151a08ffbd` |
| 57.2 | 3 | 25 | 0.03201024327784891 | 1 | `8138571ac61b41828c904f53b348998b` |
| 58.2 | 8 | 25 | 0.03201024327784891 | 5 | `91e7954a47fd4be9908a93c60ab26998` |
| 59.2 | 8 | 25 | 0.03201024327784891 | 0 | `d999451eac8646dd8de39dd4424483f5` |
| 60.2 | 2 | 25 | 0.03201024327784891 | -6 | `6731c0d1ef994de3af242cb948fb3797` |
| 61.2 | 3 | 25 | 0.03201024327784891 | 1 | `f2cbe02239334fb1842eb39bf0b7bc39` |
| 62.2 | 7 | 25 | 0.03201024327784891 | 4 | `a7a062752e174a2799c355cfb27b3483` |
| 63.2 | 7 | 25 | 0.03201024327784891 | 0 | `315e8785971548849491831e3d014039` |
| 64.2 | 1 | 25 | 0.03201024327784891 | -6 | `6e3582a727a140ea86bda679803455d2` |
| 65.2 | 4 | 25 | 0.03201024327784891 | 3 | `73e0d7cdf0e5439ea20476e7a3705d9d` |
| 66.2 | 7 | 25 | 0.03201024327784891 | 3 | `1158c6420383401e95852d0c09d1ec89` |
| 67.2 | 7 | 25 | 0.03201024327784891 | 0 | `d331b3da032f4cd8a1bea80ed9d6e1c0` |
| 68.2 | 7 | 25 | 0.03201024327784891 | 0 | `68fdc6d58f8d4973bc4996edd5e2e0e4` |
| 69.2 | 3 | 25 | 0.03201024327784891 | -4 | `911637e3b98c4310a5b6d659a6f3de58` |
| 70.2 | 6 | 25 | 0.03201024327784891 | 3 | `d64fe43e8d3c4a6187a6393bfb451bf7` |
| 71.2 | 10 | 25 | 0.03201024327784891 | 4 | `8c2427ecc9cd41fbb4e52270723fc3bc` |
| 72.2 | 1 | 25 | 0.03201024327784891 | -9 | `be76917875e343868c5dea6fd121ee53` |
| 73.2 | 4 | 25 | 0.03201024327784891 | 3 | `87c6b2f5f6184134ad8be674153f1b11` |
| 74.2 | 7 | 25 | 0.03201024327784891 | 3 | `644e1b5518eb44c9aa9bf2ef11ff318b` |
| 75.2 | 10 | 25 | 0.03201024327784891 | 3 | `38209b5594a14d4c8b0e74e474a30ad9` |
| 76.2 | 10 | 25 | 0.03201024327784891 | 0 | `6d0a7d08b76840bc952182a493842d49` |
| 77.2 | 3 | 25 | 0.03201024327784891 | -7 | `d8d9c322ea5a4a29bfcf5e060ffefb1a` |
| 78.2 | 4 | 25 | 0.03201024327784891 | 1 | `c1340ff9730845bea109cfa90ec62279` |
| 79.2 | 4 | 25 | 0.03201024327784891 | 0 | `ade8ca5683884d0f8fb05d979889da72` |
| 80.2 | 1 | 25 | 0.03201024327784891 | -3 | `5f718a42ffbd489dae40c05a8e2dc09b` |
| 81.2 | 2 | 25 | 0.03201024327784891 | 1 | `477499dc83f4486b94447580c7c8a577` |
| 82.2 | 2 | 25 | 0.03201024327784891 | 0 | `51571d7e063d4bcab8b7da61aef9f48d` |
| 83.2 | 2 | 25 | 0.03201024327784891 | 0 | `92ed16dcea5142b5acd4b548ba4dad7f` |
| 84.2 | 2 | 25 | 0.03201024327784891 | 0 | `35e0378ad410413aa46df330aefcf7de` |
| 85.2 | 3 | 25 | 0.03201024327784891 | 1 | `227b474f5e7c4f398b935f38aebd44c8` |
| 86.2 | 4 | 25 | 0.03201024327784891 | 1 | `5432f0ab8e554b30befb02036facce5a` |
| 87.2 | 4 | 25 | 0.03201024327784891 | 0 | `37320a1c93d94965994e19b1bb5b910c` |
| 88.2 | 1 | 25 | 0.03201024327784891 | -3 | `df21b42eaafa4770b0c67dc0cd31a5f0` |
| 89.2 | 5 | 25 | 0.03201024327784891 | 4 | `06c6569b8982494388105307be8d4977` |
| 90.2 | 10 | 25 | 0.03201024327784891 | 5 | `b01a83da084c4986b4a36027490f0dce` |
| 91.2 | 15 | 25 | 0.03201024327784891 | 5 | `255f5e36ac114bbead09b3dbcb341d63` |
| 92.2 | 19 | 25 | 0.03201024327784891 | 4 | `46ef5bef33d549398314926938edf44b` |
| 93.2 | 20 | 25 | 0.03201024327784891 | 1 | `9eb33bb8c0ca4e4da292fc8d3886c67e` |
| 94.2 | 4 | 25 | 0.03201024327784891 | -16 | `7085d023cc9c44178ed89861166ff30d` |
| 95.2 | 8 | 25 | 0.03201024327784891 | 4 | `798e95d8e7ca4cdfb3aa809313396acc` |
| 96.2 | 10 | 25 | 0.03201024327784891 | 2 | `59323f6739d8467ea21df7b4b46bf70b` |
| 97.2 | 10 | 25 | 0.03201024327784891 | 0 | `bb98a96963114fc3b10a17c6407cdd9d` |
| 98.2 | 5 | 25 | 0.03201024327784891 | -5 | `684b15f0ba5940a2b4994cbb2014a4b3` |
| 99.2 | 8 | 25 | 0.03201024327784891 | 3 | `a747e3761c9f4c87808ef485cfdca3e7` |
| 100.2 | 8 | 25 | 0.03201024327784891 | 0 | `f32442de1fdf4a2b90427ace6a472585` |
| 101.2 | 14 | 25 | 0.03201024327784891 | 6 | `4c60be7354824ea4b0c91e20489cee06` |
| 102.2 | 19 | 25 | 0.03201024327784891 | 5 | `81909eb4cd614c9a8aed538f3a9c8c39` |
| 103.2 | 19 | 25 | 0.03201024327784891 | 0 | `e0adbd35d51b4b64987891ccf0b5eede` |
| 104.2 | 1 | 25 | 0.03201024327784891 | -18 | `118ac7a037374fb2b9d29f7241030724` |
| 105.2 | 7 | 25 | 0.03201024327784891 | 6 | `1cf30bf0dca84c5ca4ed310bab96c557` |
| 106.2 | 11 | 25 | 0.03201024327784891 | 4 | `18387d7c5fb54b14987d285dd293571c` |
| 107.2 | 11 | 25 | 0.03201024327784891 | 0 | `b97afb65325c413395207836c7e47a03` |
| 108.2 | 17 | 25 | 0.03201024327784891 | 6 | `5f7fedc1c71f4426afdefac6d17fb7ab` |
| 109.2 | 23 | 25 | 0.03201024327784891 | 6 | `f2ddff34e68c409c807a886026686187` |
| 110.2 | 24 | 25 | 0.03201024327784891 | 1 | `588a03477a824e15b5a86ac98fb2b410` |
| 111.2 | 26 | 26 | 0.03329065300896287 | 2 | `c62f4d0732624fa3a6bb0fce8a832cdb` |
| 112.2 | 26 | 26 | 0.03329065300896287 | 0 | `c758520263ab4c4d8f6c0203916bfe29` |
| 113.2 | 5 | 26 | 0.03329065300896287 | -21 | `d111013024754d52a8823461981b7921` |
| 114.2 | 7 | 26 | 0.03329065300896287 | 2 | `1d78377fbbc945ddaf251865172e9771` |
| 115.2 | 12 | 26 | 0.03329065300896287 | 5 | `901f2763bc044a269bbcd5eb678e0bee` |
| 116.2 | 17 | 26 | 0.03329065300896287 | 5 | `389a3cab3cf543f8bd2f8ef0505f5906` |
| 117.2 | 17 | 26 | 0.03329065300896287 | 0 | `617e4677f4d54ef5add471b2889a29df` |
| 118.2 | 3 | 26 | 0.03329065300896287 | -14 | `d079a55826c2494b9129ef63cc283e19` |
| 119.2 | 9 | 26 | 0.03329065300896287 | 6 | `98e15f6632fd45c9aa3651aa05d52371` |
| 120.0 | 12 | 26 | 0.03329065300896287 | 3 | `ddbe8a9616fd4e7da847bd2b6ec02666` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** no explicit component failure classification
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| off_line | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| off_line | 530 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 599 | 0 | 0 |

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=599.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### off_line — step3-offline-v4_5_160-20270102_r01_01_off_line_off_line

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b4501ef8c3e64bb3abde585e3cde1a78
- **0.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d667e0de4a734039b972712043902f15
- **0.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8caa99a719b645d6ba53e859a91139ba
- **0.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:8; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e02ad61a3f504d028f2c045ea0d2428f
- **0.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ba30369dd7c4fbca064e6a06fb9a0cb
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 87537edf2aa74ff9a861a913de4d57c1
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a05bb8a7977e4e99be5be16159f4bc79
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:16; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a149d7c1c29c4599a39e5657a1e7c7e0
- **1.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d5dae9ed2424be6afcdba3d8c2d270f
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 558cf63f94d9444ead20c7095cde7cbb
- **1.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e4631b93bdc49dc86d3f917690ee329
- **1.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:24; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 97c764f15dc14c29926d0962b075beed
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bbd31595f82243f6afbcedd7e8dd6efd
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: e4a764e05d9a4db481fbf0cce5f468bd
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4467f07a75364779b4038f363a79a7b2
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:32; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1cadefa9acd5448089b729ba9592d3d9
- **1.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 655e5e6a2c384e5c9e88e20274ff7ffd
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ff073f98f08f4a1ea0744f8bf0d2d1d2
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f748f693167e4051b6f9e1e59dde8f44
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:40; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 067b320f4efd4a879255692490d9e422
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8320f873594840fe8ccac180af0242df
- **2.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7158a06b1a74415ba60fb0e1ee4b07fb
- **2.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b1bccfe3e014f4285489b6cd79f4edf
- **2.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:48; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4a69e0a8455f43ffb29f8e1cdbd53b38
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 412f1018eedf4ddc803bac6ab23c4245
- **2.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: b41ecf60beac4d69a242ef1ae39b92b5
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c3e6527296b41d5a086631b51b85aae
- **2.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:56; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34ef2a7a7751420eae0d3d4f627eff54
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 164027093c564032939cd7ca490f1612
- **3.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 64c12cd3283149cbb0027cbc953c19b8
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 856a020d423940228fdfb0f6b979213e
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:64; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c0447f08f8d45f2aacb9ee3d4471c8a
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ce0122a9442a40eda4e181ca7ca617fe
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 5149a6b6a4ad48a09d3dc759c18fdbf5
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c40b9894f6e458a953ee0e8b2a8ae31
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 972229463e6f445db73146dc2de9083e
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ea680f927874f00a6b4cf38e8661d8c
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:76; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 66ed246ac0124caeab9598c9fc803a58
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5dfdfcf7bfaf47fa9111bb582573feb4
- **4.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3bf782b5a70e44b397054930fd9b3027
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:84; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1094e6ccc8424b26ad13a66183b7267d
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a389d0e45c2c4b09a36d418954e4910e
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f779230adade485a9107935e1d1618ff
- **4.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c6784af828744584845190d622f2e3e7
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:92; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7685260059ee440389b818fa8d0c0576
- **4.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 32bb032de49a443c8b981521b0dcc814
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d0e51dc3f6ae480d91a59233c967fc59
- **5.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec581145933941eba7eb463bc7037cad
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c57c10cf7a144b91bb28e9826c7b586f
- **5.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6ac15c27a5ac4887b6625d49d0c80971
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 9e803aeca4424301ba2057df634e251f
- **5.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a72ba26f11034712ba8a4c703ef16c9f
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b4ca4221fc314da29e517078defc2133
- **5.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2cb8909bc74a4216a3a02850dd40729d
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: d3b05cc3691e46b3ac7719506dd226cb
- **5.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe3bd6a5727543d3a421b8335c140796
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 771fd27600ee41e8bdf98c2f348fd059
- **6.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: efd8059890744969b513ca93795690a2
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: e95ebb5a64e44fb7ab7a1aa0901174fe
- **6.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2cd716b380284486a584e18e85b55efe
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 257c3098268b4e54b93976148cd76ba2
- **6.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9066923b59504a0384f2b72db5722f91
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 9c9b3f6b4b134232afeedcdbe6282a12
- **6.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63b5c675432d4224bcc181f515f74358
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f58311382c4f41b48e688eb75a2d2d7c
- **6.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c2fa656221441038d85a8c0d88da588
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 51bfc148022f421e822acd6506be40b1
- **7.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b55dc67381594893bae1f5b037302a85
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1af7da61d3e54bccbd18fabd155ac7da
- **7.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a538bcf552014a4daf3d274200b09410
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e318bf2ea4c64552966fb650d10dc5ed
- **7.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 407b083dc0dd4c23b930368177c47f7c
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13ef87e287a74885b32e17d0adb38d72
- **7.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 78d894f954bd4267b671deaaf52c9bba
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:152; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 554cbecf41e449718a7974e7f6703d88
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 169e57218a02431b8141f9b6517df91a
- **8.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 994eff71283346afa3b7897ad15482a5
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 004b4ad1a11947dea243ed8e1c67da00
- **8.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ea63a6f1614e46bfa67ae54c0ff70f9c
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 43f1c8aaa5d54a7c9a88f15513272e0f
- **8.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e180c3d45f84980bfdbe0f833ee2544
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 27dda999758647fdb04284c1e30dc0dc
- **8.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 401ddd4d44c34e2ba4d1ca754259917e
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f5a1506c71d649ae8411ec6c3c7a9b79
- **8.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0bbccbd7ed54acfb777f99831fd5a7b
- **8.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 51ae7d440e5a4e9c8d19b88edc3cca59
- **9.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cca6ca4c382f495f8f5f8ab86c9a2a9c
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8a6a45d4dfb94906948ad0666c48db16
- **9.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d3d74d1d4424c9bb5b67732af2259ee
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea229645ea0c4a38bb5b4f9b297470d6
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f43c0073a32485c87f68e07529e9ed5
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 5469ec1e9da5410eb727066abb0a00e6
- **9.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce4ba3d2341f4e9eb0ac889786ba72aa
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a41afed4cba24369ac40f496d41e3879
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c18a2afbdd2445e8bae475a7a86511ce
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 7b854bb1bd874884abb41e6a201ba4bd
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ea3abd6df9ef45558b46db8ee17e7ab7
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 122508e79fae49e49dd1f275afd79ad1
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac6c6c9d6e444d0db89660fd5679416b
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 32a5e874e26a40f2873d38779bba01d2
- **10.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b6eddad716b43c4ba2f86ee10275619
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3efc8015be96484d8bf33ff501904b93
- **10.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2fb35c6477d34ce9996b0ccaf09dafd3
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e64d47680a8a42cba1b032ce3d4f3c4b
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 40a014af91ad4cd29218ae2279c2fb3a
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b6ec187c25fc4c39b928321088c908a1
- **11.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7db5a96b3c864de688023166c358a1bf
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: d678de91ab79414f942c7cedb831b3d5
- **11.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a03d9a8a6f04be4a5cceb522140567b
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 90e400e336f344e2a4f97ef451316437
- **11.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 703409aae48a4211bb65755010377145
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:228; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 52e1f743ff8e47ee8800d6cf56a7bd91
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 22dfe3b7855e488697c84ca0fbafb353
- **11.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 895ce69e6b6848df9be8242e617c9a1b
- **11.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 96e4c08160a446a5989895ee92d03f0a
- **12.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12bc7393bc17417db9bafdbbad65e680
- **12.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7a39a21a7ff44d648b4723f60410a685
- **12.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a6927596a0ab4fd8849b6d1eb52e3484
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 40bb262526ae4393900a22648f7fe38c
- **12.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 25098d9ca870450c82de4da51ef5346c
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: d66f4c869eaf40a8a20218d8a23fb4a0
- **12.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 519a822108db47edbc1be857852f95d9
- **12.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a332ce7747f44c3af532b9e11a7aef4
- **12.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a50ee6dcfc2402b874c5adcff3cfe17
- **12.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 2c03cce340ca43c3bf7ab2c84fd49941
- **13.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f01807e82bb24afba4ff56ee03f86c30
- **13.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 365cf85396b94c3982b058aaaa0d4e90
- **13.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d7b5a72946343b0a174a843b09ecb64
- **13.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 2fc9a0b461b84f0cbac937f0e6273698
- **13.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0667e033c75c43d29e46c0a5091a7ede
- **13.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b709a8dbdaf469b9208b4c2b568d621
- **13.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de41e8eedd5946a1b56abafc339254a1
- **13.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 18f7a6bc2cc24446a2912e287f72e469
- **13.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 234e47cb10ab4c67a7aa37f7b886b911
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e9f68b2a9164301af465444f3d0ff4e
- **14.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 63ebc33eca224863ab5d195c98f7ddba
- **14.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: dba921cefb8f432fb825806e664f2664
- **14.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f422015aba84d8394c71a7e39b38859
- **14.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca84f9e2e667437e8d1925784925fef9
- **14.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a80d03caa43f499c973903852cc8b54f
- **14.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 37394b6e48054770a33bec557e41796a
- **14.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 393c587e32254dbe8362d518424e48e4
- **14.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a952da059404d1caa6c2892ddc8830c
- **14.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47f290a4a6b54c0a93e1c1124d1185a2
- **14.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 080a2ccbfc044bf091409200cfe1a429
- **15.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f676cead7f9947e5a0a5df7f7992685a
- **15.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 07f7101b388746838fd1bf5193c33785
- **15.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a227351a43b4781aecbdfba9dd4de7e
- **15.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:304; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: b37df6fe9f7748dd9f21e2461ba281d6
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 02c0baf74bd04f46be95002a354c6bb0
- **15.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d19c2c3732b54e4085b541a6bcf1e75f
- **15.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b4f4598b05647e6a42de4096632543e
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 562f070422e246f5ab8f8de33798c90f
- **15.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: d2dc6f1ee1994b8aab53867fb2d57fba
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bdd6a3d0be044c26854beea2f9d69537
- **16.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1bd9959be7aa4b4f9568899ba80d5b34
- **16.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 90bfb8ca1af64ddb96c9628fe43f13d2
- **16.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 605e7aef7faf479981adcda212c070d8
- **16.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9964130e68744ac28fdfa1e072e7d7be
- **16.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3bb82940f1334d04897080b2c10cf77f
- **16.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 311bee5899394f28850b4e569e110e78
- **16.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2ee2352506af417792f2c97bfc6f6adb
- **16.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e43b7abbae104fe1b2415155094ae3f9
- **16.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa3b16ea41c541d9857eaf5360607498
- **17.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 22c90e169677450491bf4887e33c036b
- **17.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: c0392432a7054cabb739d9832df7c797
- **17.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f17650f17174b93bff629e03c75217f
- **17.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d319d0d3b3e94656807424820ed8e458
- **17.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2199354a48f44378637e4cb78ab7344
- **17.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: b8c6f2a7567949949d967e8908c5d04a
- **17.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6ed8ca9acde4c29aaac1f04665da2c2
- **17.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f833a99f6a2463096e929c4ddcd2ae7
- **17.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 055cd17df4a5483caa65f3be93618be3
- **17.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 8fb9a5e91c2b4ed28c71ee6ac69b8973
- **18.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87a6d79108a147e5b2c3a70e78acc744
- **18.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a79cb67cac124be7a1bc6c996d1a3786
- **18.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b4cabb9ad1543e8bfcc81f186ab76db
- **18.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5b5918ed2a3d455590ee7c46c05001b3
- **18.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e9cb2c7ce9204be58849636dc493e7cc
- **18.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e9fd683cab2447d686f2508bf56c4f25
- **18.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5857370ba9b5426d858173711d0ff358
- **18.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f4e7e2dcb0c34b2d840864592ba446b8
- **18.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0400ff1622b84a769414d88d4f1c8e06
- **18.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3fbc8419c59b44deac71fbf1f4c9de40
- **19.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 57fc3832402442569a0ccafb7ee13d0e
- **19.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:380; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 3ee58345787243158b19f495aadddf6c
- **19.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: cc4a56e80de145508f4a26e9387665aa
- **19.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc447b86f2db4394be1fcc13b382e6c4
- **19.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 19080164d43c4f8ca83ed4fc7c3c6c93
- **19.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 523290839c6743e8b0e525d65bf1440e
- **19.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 28fea7ae46c14ae482dd096bf4532c0f
- **19.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 398b69fe2c0d42a7b2da617c8fd4134e
- **19.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b5aaea8be4844e36a14f24c8edb12a0b
- **20.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e2b80b89646416fa40a0e7a04bae783
- **20.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 25d762eabd52440ea027ad434ec52099
- **20.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: da0be7a795824cf1ba23fb10865ce838
- **20.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 11a02528c2bf474fb05a0a1595063e68
- **20.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a5d2327d28d4dd79e3914ee7d5e3fbb
- **20.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9fa84e7ea3534cbebc4cf07c8378f763
- **20.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39d4527a707748c58a642ad2cba26ce2
- **20.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:412; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8289403c521c42c080860a20ddd35750
- **20.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e25f5bb7bad42ddb51ce11942e967ea
- **20.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 75fed22323784fed9d4ec0b99b3fdda7
- **21.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5dec3dea7a046a3b35d80674d29dfb6
- **21.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:420; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66f45f70147943a5afe7c94669e19f03
- **21.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd6ac42c619844dc87d37cb68fea468e
- **21.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 83fddc8eb1a148a697f1d09872070d47
- **21.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 22fbb9973c924aa99a80c8acec46e378
- **21.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 182e08550d164d24bfa47a3b80398a79
- **21.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6ea2f44739543ffadb69e2810ae487b
- **21.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 508c240937c1436f8302c5e738ae0cd2
- **21.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4d6ae49aa06f447aa9a1d994344cef0c
- **21.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:436; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bab642c9dd054feba6c10ba24e368929
- **22.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f54c94752fa4097a5dbc9c93c6e9272
- **22.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: ab23d30068b648ff935b56dbd78cff7f
- **22.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e2a6bbd0fde74c059af8d4074ea74d48
- **22.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 347050b3ee15411986e4f4d407cefc45
- **22.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ad54cf051e7e49d1b13514b67f1f80d3
- **22.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7473d62fc0a143ffafaaaf0556d12289
- **22.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0d97ba81e5ab45769cb1940d3523ff35
- **22.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dbc17a4fd2854135b76a9df3937a0403
- **22.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8742d9713be491ba145d14c7983f5e8
- **22.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:456; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: ddf9c9f8da4e44debcc04853c8012e7e
- **23.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 42460521c35e47b99a3120f1f526964c
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d8b7f250109a45598a5401df709239fc
- **23.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63753b7e42844182b1f048dc653700d3
- **23.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 76661142754242d48b8023bb17831c0b
- **23.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: c9d6d61321324771bbcafad0b9a95e18
- **23.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 734ccc0b52764b859a04a012f5b7e895
- **23.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a14503a1b5f4e64bc9dfc5aad366dd6
- **23.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cebcfe8919a543d7a6dda849f729e525
- **23.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ef76d805b5764480a789cb67768d0ebb
- **24.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f6c0f1ab8e5e40e5bcee275f6ac90bc2
- **24.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a9f98f15a649498f80371c278ddedc0d
- **24.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33a597799d7f415d8304790c47c0a8b8
- **24.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 675034ac18544184bbbb484a7bf1503e
- **24.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 40b5b5e8ade04567990dd40fee22ab7b
- **24.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d916eedb53254ac2924e044582b189cf
- **24.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc122f2beee047dab4b55a8846723b28
- **24.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: cbbfbf29cd1140cfbe8e1abaf8f51a8e
- **24.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b222478a9d174ecea2b2533e21720517
- **24.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 73e79887754b4c20b03d03e72bcfefe7
- **25.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd97ba362baa42e788751cc44e2c7f73
- **25.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 7a470b43eda448c38a251d9db1e084ed
- **25.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 47c80ed30cdf43a2a02afb8d95c046fa
- **25.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b90a09907a5b46a9815d6b6cb4292f60
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a188756aff747b7835ec449a956ec2f
- **25.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b010d5c025094587aa4263e914939d32
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 49bafa43f341493eaa82a8c3e6b00cf2
- **25.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 658da489e59240be8d522e0205647201
- **25.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c087eec0c9e94be7af4b3410fb2a2c59
- **25.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 29ab75d253ab40b996940b0ff239491a
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1eee3cd8ef464de4869c90cd43c51bec
- **26.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1ed676d8300428d9b48633a76effdf2
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 864a45d458b74f419f48b569e671b18e
- **26.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:524; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 31add1c93a164e3691c7afeba7aaa2e8
- **26.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:528; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b81235cc2aec4ef79b898c0264f09c4d
- **26.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d394b0aaa9e4138accdabb1959bf390
- **26.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:532; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09f8200ac27f47f0a967fa8504e65706
- **26.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 73368a5480be48778fcc8d2fe89fc467
- **26.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 074983d493304e219e09a0730b0bdafd
- **27.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6eec7e712e6f477292c7f38ec121edbe
- **27.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 60704078afc8445d82f231a601c525cb
- **27.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb8574d71d1e4452be1a339c292bc53f
- **27.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 74919354cdc7432ab6af33254a5b376a
- **27.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee17a8dea6c54f209f2a7756ea576a72
- **27.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: faa570de62a446808edd76452355a6ef
- **27.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb931026393048f8aac09af85d7116a0
- **27.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b7ce0598658e4d20bd57c3e2f569cf83
- **27.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a02f2a35f5c045baa9c05509a0222310
- **27.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:556; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d04c296927d4472cb5dd3f2f150facf6
- **28.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: efc9bd71d5904cda9e3a3cef8917134a
- **28.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: c1565729d5164d3682083ebfa85f9ce4
- **28.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 825dbbe1f1f147028e8fb63013cdf823
- **28.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 504f602435c748aa8cda5c1d7e328567
- **28.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4dfe4872215d4b9da239f1d1aff13bce
- **28.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 22630687ea3e4010b881268ab43db08b
- **28.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4db5889cf942411cae3f06e42a6a66ec
- **28.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:572; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 751f3b09d292432496e89bd3fee48427
- **28.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 11d1208d382347e891eeba779fd4a392
- **28.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: b541c6b1e90d43acbe675e021b4c8d72
- **29.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f3ccf14c3394260aa983644db7b4608
- **29.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:580; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e97ea0614d4f46f7b2000b0e72a67d9d
- **29.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1bbea4514f0a44bfbfccfdbd163258a2
- **29.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: caf92f3254d847c48f4efed0e7eafc73
- **29.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 655b883542e34cba8831c79bc9ea2437
- **29.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d934f7e395e24e31998ccfc4d332cf0a
- **29.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7dd1b7da4c264a73b4974178d13df1f1
- **29.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: eb375741548d4cc0a0d955fec92a1b02
- **29.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94b6268cfdd54db89d2c2eeb84e036cb
- **29.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a5d62095738a4c37a46eac3978c49afb
- **30.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 492d0a5e1f1148adb29c1518f2dd7cdf
- **30.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:600; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 39d20f312d80406a9ce73a68cf2e2089
- **30.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 62b48d28514c4c92b8b2e651d35e2166
- **30.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9fc18e4f71d147869615dd7c4f27b86d
- **30.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b509ea5f63e453c987603dfde5f364c
- **30.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4fa7a9919f264eccbc6b89fa46c5bacd
- **30.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 026aad5e4f124ac8a2c84efc917bb2d3
- **30.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02ff643c75874be9adb3bdfe72a0405b
- **30.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b77c347304c74065bc0667c15a6de67f
- **31.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2bba229e775f44fdb5e059725ff70ebd
- **31.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b71b48495f494faea6d3951b12f3397a
- **31.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aad89af97e09451d91769575ce042a7b
- **31.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63d6b0c01fc84a969f8de91bde9e2f86
- **31.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd765d78765a4ba980dc295e618e9818
- **31.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 5fad171907ed4f5c8f0e9be62c1ed284
- **31.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7530bd1442f469bb9985e571b97b2d4
- **31.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f6d57a8b8ba340958494539d593c8001
- **31.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb5bfece2d0e4ae5b481d96fe317699c
- **31.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 940572039fb34add90dab994facf7649
- **32.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6358ae6ded4342eaad8bce59d8374234
- **32.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 078aed83769c40e6afe81830cb467339
- **32.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a7a828823a7f4c309689f5aeef5fa7be
- **32.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 65620a82d3404ae2af4e231b76d6047c
- **32.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac9699bddc2b4f589be0243aafdefc39
- **32.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7799ce15766a4729a705bc381b753181
- **32.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 08824d286e754a4cafbb62da0f73b2a3
- **32.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a7c1d5b16f454bc59cc09d6e03800355
- **32.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ebff97156c143d99d6d9a74d1247554
- **32.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef38b9fb7dfd45b0b1410fb56cfc3ed0
- **33.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f2ddd4b689654e5f80b799835ead4935
- **33.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f8e76e8f2c5243ce895cb1adbe7358c7
- **33.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: efcff98f216e465d95c15ece8cd069c3
- **33.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a23541a4aca746629512863a50b39ce8
- **33.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fcec24b623c94c9bac1a5e449eb101d1
- **33.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:668; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 8d8c047080ad4a8fa3cf5369de6d0a78
- **33.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 0a656ddec8cb44bcbd4ce8829329c871
- **33.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e491b5a4caaf454aa1f4da950a66379a
- **33.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:676; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d0115c0ae914afdbcc14e17aada6a93
- **34.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e91132ba6284f019362ea718a57a9d7
- **34.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e2aaa430cf8543d7ab0819e43b7dacd0
- **34.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f9fc9215ec044e339b378739d5dd5ec9
- **34.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 045e885ea2ab4699ae36c013c7b0f9f0
- **34.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8dc2a6a2683f4cfc92c78f3a20340380
- **34.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0a86e0993a8e4d0893ea7821a5734147
- **34.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f5bbfdae86a439eac535d32e88b83d9
- **34.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:692; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 38406b51bd9543f19b9c7ca3997e548a
- **34.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4c9349f203bf455aa24ffbc3b8c12555
- **34.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:696; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 5a33740b70f94329b6948cad517329bb
- **35.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb1e21a42d854834a3d0b296ec23f582
- **35.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:700; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e7a169b7a72f471798206ff33b6e3f95
- **35.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 943732b8493748509c43baf72ac52686
- **35.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:704; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: fb4674ffde754c1ab59c33f96a352292
- **35.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc1212eae8e44a4ba64cbaa800b44abe
- **35.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:708; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f4f6d98484a0436b8bc5d25c44551756
- **35.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 55db1ab2b2f54cb89ce78e936d98f9a4
- **35.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:712; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7c4e1fef2d374a06bec8be0c676b7186
- **35.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7e962acc38f44ddb72f751d0b7e428f
- **35.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:716; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 90299beb9fd741b6ad8289f0a71fbd3b
- **36.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1829b9097754158ae64b34aed5ff4f2
- **36.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:720; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 8db7e19136aa442db280f86e00b7fac1
- **36.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4f9e88dba5184b389f81fd91f3e1943e
- **36.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:724; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9152e0ea0cc247379ec216206b6dc18f
- **36.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4adbf11c8e5d43aa956f99e3a7b4255c
- **36.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:728; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 15c188866e114c0b8b08baff0870d4e7
- **36.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f08975b8090c491cb74b28e0264e949a
- **36.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:732; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 053e739ade9b44eda1fef9eeb8aaaaec
- **36.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9195e562dcfe4dcab95823c56123a644
- **36.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:736; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 060d5c1d792747579901084c3a9202f9
- **37.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 379724df1ce544d3948961e16047bc3e
- **37.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 53a7deb8269b4bbb812c848fb8539da8
- **37.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5b4190f2fb104811a04a1e04d06261d6
- **37.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:744; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: b19f5d6629554a7c8008644294e2a8e2
- **37.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c41ea39b0b7441b0aaf276825da2b0f0
- **37.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f703a06f07a48c3a59d411206f9fd8b
- **37.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc2c92d4c27847518d4f087905f38dc5
- **37.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f3e7fed83a0241a4b02823c630b2359f
- **37.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: aed20a514b3d4927b43eaf158c02e05e
- **38.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bdc923e6db604cf0a805f6b8652751fa
- **38.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e0901b0b348b41c089a665b2c3ccbd86
- **38.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4c94457961ba4ba7b6068da225312579
- **38.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 62eece6483ce48fa878bfa16b4601ee4
- **38.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: afab3e1e8ae7405588e18ab2a8c71791
- **38.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad6f8f8d9a134846b3866f4674de8ee9
- **38.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a4b31322b363424a950e94e0c8b91a6d
- **38.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9c7d690af74d4359886e3a7a0c371570
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 19a02c6379d64d188f17136d11092e03
- **38.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 593b2d66c6ff44f59aafbeba1776863c
- **39.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c7c1da959a8c441fb3aa299996f2301a
- **39.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e10e04bf66914c758a0984ce101d901b
- **39.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5ae4c760604046eb9328a891ba4c4721
- **39.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c535714bdbf46518172230d136ec6b0
- **39.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d3d3d3d61dbf463db3f3b475fb174b1e
- **39.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: faf39be21da44935b7473ca9c16bb1b0
- **39.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b3a45625a9743fda60277c889c1e396
- **39.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9b1ba5f232240ed83635d062439d863
- **39.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a67ad674a33f49728c2252f80702ec15
- **39.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 6f8c09ee0766408c9638f2c07b170763
- **40.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4c161b3b0184fe08f3398e6ac761544
- **40.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c243cde7de8d44b38e9eded354ceca22
- **40.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 26cd290717b6441098861563717fc89d
- **40.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 41f5aa7963b742f392bc460ed8f74cab
- **40.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94cb8ebdd5ed4c5ea3f49034d54aac83
- **40.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c748c483fd244873b382f139affda38e
- **40.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d3d9e56ce564e83abfb30ebef5de01d
- **40.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 73e56b1b6d6b4b04a92ff381d3cae361
- **40.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c5e81016021410fbb335b7c89d8fb34
- **40.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 937c3e3c3e5e4ab7b48eab9c3bc022b4
- **41.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e000e1f3a9d848b8971f48ad64b3cead
- **41.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:820; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: cb3656ff737a493d91bad4f558757d7f
- **41.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9d9e9bfb31fd46f9b0e5ae7d10216dd9
- **41.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12bac078789241b38cb57b41dfee1288
- **41.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:828; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 394a9bba5721452182ff7cbff1fd7f58
- **41.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 99e2917012ed44b3b532c9fff9ac3594
- **41.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:832; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 31c37fc5515c4f59afc756a2c4ba8f72
- **41.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d680e7de7e2b4189be3ed3a214f108d7
- **41.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:836; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6b2bc277de94c99814f2a88549551f6
- **42.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef283f8803624f16a91e7843d17aaa6c
- **42.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:840; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 63b6d65363604d939b2d00ef56818182
- **42.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 50d3e6090e5c44e0b2ab3aec64743e9a
- **42.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 78a29a10ed394db59d604cbc466c9cf4
- **42.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: db58c8fc28804fac9bda0b4c0e6ae963
- **42.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 248ac988494c4d2fa08adedc6d53489a
- **42.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 258d2036c2d74d449e9452e36da8021b
- **42.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c55c417b9dad4f308e2b71ba91524a2d
- **42.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 515c0c9986544392864fb83a1a462f6b
- **42.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:856; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e3608dff5f74474bae7644304b8b97d8
- **43.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 31037c406d1b47dea7b8ddca113cb705
- **43.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0493e7f4af4b4ae58e8942a7838647bc
- **43.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e0ffdbde36c4cc88027413b84af121f
- **43.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:864; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 2438d753328f4714a6e8b9bb53764c0c
- **43.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78326c213b1f4560ae40fb850ad70fab
- **43.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 844c23333c414a24822131c185584311
- **43.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 124e2361097d44788c35596d249f9607
- **43.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: c914d731411a4b739bd5a6c9128e8b9e
- **43.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7078e5ae89fd435bbb481dec200a2b90
- **43.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:876; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea030ab75cb5450e8b9335270f6b3f3f
- **44.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 749fa19c73d24f0d81fc660b0980bbaa
- **44.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:880; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3630661fd247498484c6a3a1de0f650c
- **44.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ab3b139f2244028a96bf3faedd677cd
- **44.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 23ab1e6d104c455da141b6d4e317404b
- **44.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe44ca3d36144d9d9ee54e84a292066b
- **44.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:888; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 178b36feaf204ee2870a587f2ffec594
- **44.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2654f462c9f6488f963d4598e1afb91c
- **44.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b91b04d35c1e4052ba888d91fd093322
- **44.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 990b8bac9e804fdf8ef5045e96d725ae
- **44.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:896; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: a85d8762c5c044b28ac32e9e10531b28
- **45.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 751b3db408c144eaba2f98514fee359d
- **45.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37ac0b98d60d4236a8d1dd90be73e376
- **45.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e762fdfbd77459ca922a5881f2aadc5
- **45.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 17e66a2e681441a385ba8fc5ec025953
- **45.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 7aafe314fea34633bf6d85c4e727513b
- **45.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d466dc5252842ae92c710cd20e73ef0
- **45.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff2142fefcf14cd896edfcf81906302e
- **45.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec5a549eeb5e408494b67ef2e4930271
- **45.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 48e1f2778053485397965171fc6c9d5e
- **46.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ec3ae3a211e4646ba539504fe886065
- **46.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 660faa02077d4cc788a7f508b38e8fc6
- **46.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d40d434d13e941d29fdcfb724d89454f
- **46.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 991b8b3ce1c046e89449d57f98727b69
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2eeda2a3ead0498a843afcaa81cf20cb
- **46.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4d44f66a48c54e20ad0a81d9682865b1
- **46.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3936b9bf1cf24fc1ad6d354cecffb1bb
- **46.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 72e70a4abcbc429d81b0c017a5e7e328
- **46.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5550df9ee0a846488ad44535cfe6195b
- **46.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 91f0b5f1752a4883ab50ae1660c3611f
- **47.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b90b82a8b1a145908b09043210f9d601
- **47.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 40612874e1ea423eb37b61ad78b417ef
- **47.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f8e23d905a34d91b9a2d707c6e297b5
- **47.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d6fdb80caa6f4351a85fb94f91338aad
- **47.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8cf5f76ff67744978b5cdc666193c713
- **47.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 342f775073204052848976df271f2e5d
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 230bcb4da5a64cd1992a912420a96bc8
- **47.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8b8abe9806cb4b8c8a134e0d255ac837
- **47.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 532b1c672b174561acabdb540ba25471
- **47.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: e6eae544ccff40f3acd9548df58e05e8
- **48.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 16a05e2b610641618e64b1bf1b6ae498
- **48.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9765c3b5d0a840e7b82b506e279dd429
- **48.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b147d5d0a33a4994bcb8c23c6416152d
- **48.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ffc68bc3ebff42f2b0dbacff9bc18f48
- **48.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a07775bbd57b40699f3ae27aee80dc97
- **48.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2fdd5cc6d0d94b8c9382bd5b09d60802
- **48.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b98b6a85741d43f294deb688e831acf5
- **48.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:972; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: fb4f2aee4af14762b40382e41288a696
- **48.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: f94aacca732c4f518a3885b54456b4ee
- **49.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5916490ef97246d0b5a87f7b9c0ae920
- **49.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f644adcd9f2c489bb235f028c36d301f
- **49.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47a263921d18479f842c320aa41b630a
- **49.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 160b4bfe4a5a4a27a78d2837f6cf8a3f
- **49.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8872edab9bb14bc18806df4406255206
- **49.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:988; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 32b34da782114ef6ad5932c2e0ea101c
- **49.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d0e3ea9ddf954af7b7bd16f570279ef4
- **49.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: dd35c56233ae45158ceb45dea35fcace
- **49.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 98a433dc3c78405a9bb0cf56757b600d
- **49.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:996; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a5ab20a754484cf9a95a51dee68dfa78
- **50.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6a4e0c0d6b904fc196ad684fe39df08b
- **50.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1000; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 7479ba4fba5e470ca23459ff3bc9a433
- **50.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1dbbeddccba14e2eaf30adfe3eeb32a1
- **50.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a79eb1c5a8647c09165aa2a49620a7d
- **50.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 48d63085fb5e4577825dd8835c1bfa7f
- **50.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 17d0d8e294124b06a00d546595354a82
- **50.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 984e33cac8ea4d90971d29e1e4d37c49
- **50.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1012; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f8f8294da6849cd9525ab4b43c99a7c
- **50.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 06660ef416fe44ceb825aa14918b9ecb
- **50.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: e00da72b436b45829fe7f1385d4d61be
- **51.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3e95be7b63cf49bb856d515e928c7f18
- **51.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1020; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 26cecf0215a743edb6bc588707655421
- **51.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a451b539a5354c43ada3e322e1943ae0
- **51.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 3c93470bdd1c4ab2859fece0f682cedd
- **51.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d68492e91b994b25b31427074e8c6843
- **51.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1028; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e75b2d020cf84b98bdce95c8baa3761a
- **51.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 601e654332684c8e8258e32f43896a9a
- **51.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b942b847d6514de180153df73c7dbed9
- **51.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cb7152f51e6e4f8da341d089852ad57e
- **51.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1036; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d3feada4eae4ec6b4fdec65478a77c4
- **52.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8bfe1f903db242dca0c03663b0d4aeb0
- **52.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1040; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 4043c65ec203470fa6d279d855e34960
- **52.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78c961b8bc37460ea8078d2e1bf81da9
- **52.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 84eebc896de3448a827c97678bd99810
- **52.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2de2d709c5bb432b8470b5f3bf6b0d6a
- **52.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1048; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: d5d9128a1da3404e8b4191b3d64859f3
- **52.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1052; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 8fec6b431263434b90a4c8140332b70e
- **52.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81b580b0c38d4ef5b52795a27ae3e4d3
- **52.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b2b2d2566924a929e80c02722366fa8
- **53.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba1ae7e7deed4fd18b0f128ac24d7a97
- **53.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6022f19aafba4eb680d5afa78d3c4f88
- **53.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17afc5a312804871b391ff69bd182912
- **53.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a1ad975bb3ee46a28ff93149b7fcf34b
- **53.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd30829c4f7e42e8abd7eefaa5653d59
- **53.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2c8dd2eddeb6456bb0303251aafc37cc
- **53.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3db06f0c28474238a02ea055e8aa7b34
- **53.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a050b14aaa3c4c12914b8d7f37215d55
- **53.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97f782add0aa4a618f1d9955348c7d39
- **53.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1076; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 0883c5c6932044c88f93bacf1fa1a6b7
- **54.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 98bc0cbd4dfa41b2869dbb350dc51296
- **54.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bd59bc1b4e7844308a1992cbb868afa5
- **54.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 74c654965b294f83be6fc2f48a199a29
- **54.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2a8bec6b963d4f60ba42606146fdaddb
- **54.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 160b18830df24504ab07804ed92da1b4
- **54.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8accb0e3cdf9479e80fa22f593028267
- **54.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a20bcdb590c841b3b8f6658de05acfbe
- **54.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: bb097bf5795f474a8d8c41f698118b9a
- **54.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 91b8480ec0824b4fb69ee60b4f15b3e7
- **54.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b18495ff91494765a4c585185f9d188c
- **55.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 287276c3b1644cbe88f09f77de6d7727
- **55.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 10e95657935f45759d4fbe6101192999
- **55.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 270e5ab70f734ccaa8a587e781ff606b
- **55.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5604d4947a62495d9ad5638e78df30c5
- **55.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 21547aebbd42416d801e0089b494029c
- **55.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b61993be93f34823bab9f060a4f36a64
- **55.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e7c0a761bbf43039d1b4c5ec7691529
- **55.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 48aaf424ab5d49eea260d8aff943c2d4
- **55.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01615f3fb59348c7acce6a5242c7432a
- **55.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 90b776833f6a424c9a2d3ab52ffb4f42
- **56.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 55127a8215e24c26b17387254540777a
- **56.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 93ff3101dc2b41c28aa1c21256d09e54
- **56.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38ef21996e77400792d88ae71ae13582
- **56.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1124; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 7a1b60517bab4bb0bf8745ed465449d2
- **56.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1128; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: c8fb1d6a7e0648848ecc3b3c3810dbbb
- **56.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c6e945909bc04ae79605042b0d57a450
- **56.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 54f0a0d0e70c49f0acfcca2371dcbef1
- **56.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 004bceea78d049dd824ba761ffd8ddb0
- **56.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1136; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9f33547cb1d74962aa87a04ae4d90f02
- **57.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0fa8ece8a3fd46ac853d312fc76cbe58
- **57.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: affb93f5068b498c955d388928f24a36
- **57.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca5a6e7878a946969008b8b5a47f0b2d
- **57.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1144; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ef66c92111764bb5b5cf02477ac8e4c8
- **57.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c7eca65a38b940d59215779eae2efe7a
- **57.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c089deedbce44405ac75146a4c318cbb
- **57.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e17576148854409cbfe65aa872700936
- **57.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1152; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 7a2cb38819af430e88d13b9965da847a
- **57.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b6b4c612984a4989b2de0dc2f7f3c247
- **57.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1156; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7328611d888049aa9deb413a42fcbe9a
- **58.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ba3529f078c4dc68f81b0a4162f117f
- **58.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1160; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a1c034400f014eff980bd616b5f38c43
- **58.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac8fa6e7f4e04f199fba571907358b5c
- **58.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 702bd726e9b14d9da262ae9838db5d14
- **58.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5335b6448e5148cbb2548b0bc7a941ae
- **58.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1168; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: ce72ff912ace4f33bec1244d71746723
- **58.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: afae1d8071324148a809cb1391d7838a
- **58.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4bc7543677c346af8b2bd8957105ddb1
- **58.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 82a0a583fc464d48a90ce9639451e546
- **58.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1176; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7af09e8ddf4a474ea0bfe5d339d2219c
- **59.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36928f3d25ae4768a42edafcea35fe5c
- **59.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6edd1f4b61c74af69c74f0b3fc879fcc
- **59.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 718d63aa929947019afbf60944fe8574
- **59.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1184; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8dcdc2e0d90844c9bd0f6b1ba97c2619
- **59.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d3ae0984ef84fa282b61dfb36da5e73
- **59.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c6180d4f8cd44305a3d2ac082e5352f0
- **59.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3166ee6026ca4bd69b040d104bf54365
- **59.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1192; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: cc19b7ec189344238df18979ca8589aa
- **59.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1196; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 65414f25a3d3446f9b9dcdad52816696
- **60.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 752ab443970e46249be1b8c3ec0ce8e5
- **60.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ddc628692fbe4fe1867b5992d6f1f5f0
- **60.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 65ee8fdbddcf489193bf8e346b71edf3
- **60.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 8e86113a3d324493b2ffc03f8b5664b8
- **60.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1712ae5804ee4f0097acea6e84e5594a
- **60.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca1f67f61f7242619aa7c85758b746e8
- **60.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7984ffefd514c95baea22a6a52fd963
- **60.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: cef8a20ed2ae44d1b85056fd29f93304
- **60.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 835d8794472746c6bd509cd99c247eb2
- **60.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 04a9cf21a37a40db9fcbd4c2c46e2126
- **61.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b37f0e6336b4f0197f33cdfa5f5c5cf
- **61.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d0bb8ca695b54304b0c657e2f78e2e47
- **61.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b508a0edec264592aee24a3dff228a94
- **61.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ba0bdb8dec4d4c4a800b4f1a42530c07
- **61.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 22e1880c037041bfa39875523244ca14
- **61.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: cbceb211da1b46f2802c1de14490cb89
- **61.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 16c4e43343c640e8805a63f8550bd9e7
- **61.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7dda7b1908844975ae12fdac9238d056
- **61.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ada7b76d5e7e40dca24057d0ec79f7f2
- **61.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 009460d859824c309223163320099aa9
- **62.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 44f8c55b4bd94c068fe5f4658396da3a
- **62.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1f73bc20ae51484dbc44d86424cad055
- **62.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a35ee461fbc54f3a8258fa786250e06b
- **62.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 306c1c32224f4725ae1778b9d9d1af94
- **62.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f5f1c6c879e64069807d99745a0aaf88
- **62.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a678adf34706473a81a24598010945d7
- **62.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5be1fcb172014e67ad6459d202d84be3
- **62.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 741f1ea6c0eb4a9f87cc3025806a3b94
- **62.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 96a2291bfcef47e182c60c2473f0c4c3
- **62.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f6399830d9fb4df0ad6a1cc08e3e939a
- **63.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 246ecb0f5a294fa5880392855ec2ee51
- **63.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 41c53fffc0994314a8e1cfca69f06d2a
- **63.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4a46f3c585914be4b0c72a453e814a76
- **63.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c923fb91a5643d9aa8bf8997a6274ba
- **63.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f32940801ab4ca58d6ffe621650aea2
- **63.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1268; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: ebf9edd54f4a4f84a2c598f980644cec
- **63.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1272; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: ce6232385acf41fbab9c347fe314f929
- **63.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 644c5f5990f54738a4bd7d1a3a7824e6
- **63.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 40863359a26c455daf914f9c98ddce0c
- **64.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af10a3ec0caf4655b548b8b82f7797cf
- **64.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1280; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: f025fb1785114643895ae0894c53d03c
- **64.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6620290fb91640a7815444679904c333
- **64.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c2e6c1f5932e465d9789121ebf0c6b9d
- **64.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2079c734a14f4d64bea4be65fdc1e690
- **64.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1288; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e08a5c93ea544f4a927c6eaaa6a72232
- **64.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ba62ac0bb52b4bb38d8c0f05f4cbbb39
- **64.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2834df5ea07849958492313aa7dd6d2c
- **64.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 154956e7e47041adb2baf6fbfe78dab0
- **64.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1296; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 80789a0c81bc463dbc8531cb762e18d0
- **65.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8b3a86923f3f4cd5a129ab2aa8c472aa
- **65.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c926e0e30804629a490efe3b2fa7f2e
- **65.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 00b34e5e8cc942ae845c1da3732c8610
- **65.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1304; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 36f64c4e5aaa47b8ad4638aadc4c70be
- **65.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 872a04ecdaa344498e616dbe3bfc4303
- **65.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d22e8bf220142ad9babb0be75f956d3
- **65.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 132336c6e22a4efcb124c7a537589440
- **65.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1312; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: c6a932460752458bb02798fca06fbc37
- **65.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f10e8bd736a643b2b13d7b352dabc87e
- **65.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: be35d6ce409b4ae798c710302cb98749
- **66.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c567c836e6d741b0b896aaf29345e71e
- **66.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1320; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 74cd3e254f044507a978f40b254f4696
- **66.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e4495bf4b9284c8ca27f5d91c82aca4c
- **66.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aed367a2c39f4390a311a6b590429d9e
- **66.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9f75914a26134e029a704b5266aee408
- **66.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1328; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 19f629abd11d44339d76994c53a08b14
- **66.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 881d4012384f4e92b9ee43da573a78f4
- **66.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a091b4be90b6412a90250f65111b3d4a
- **66.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7506fcf0ba6442a297e771d084a01372
- **66.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1336; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 976e0e7e51dc4319a11b398cd18ce7b0
- **67.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e6c10d7a62c4048b7bc67dad5e7da62
- **67.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a0b354c32a84461ad250ed9ef5e373e
- **67.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 337c73d0beab45d0bc6638254fbef46a
- **67.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1344; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: befd492455464267a5e2db31a7c0793b
- **67.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f49d1be7696f4879a6a6a938ac8467a9
- **67.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0cd3d31060814ba1b3566ddad1f81db4
- **67.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ed1a43f8d6614ab4aaf28e7872494afa
- **67.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e55b16b383541b0b0e732ca0cad2059
- **67.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: fa1cde1cff084c7f8a7204564ae4d333
- **68.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 956b35937b0b4ede972b11e48aae44a7
- **68.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 530ae5b038284182823ddd7ccd2666a3
- **68.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3967a732f3384cf499b8a9e2713ec926
- **68.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1364; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 76b75770c2864d458851a2a70e9fa4c3
- **68.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 819fa47e05744e59aa59f83c211ea58a
- **68.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d119a47050e24ca1ae47cb25b0fd74a3
- **68.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ba336b35c2941fdbdf275961a457127
- **68.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 2c875f2088dd494a9a781780bebb4ab1
- **68.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2df4096e8ec64e698ec38121ff4d918d
- **68.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 08df475e76c4411b812902059d533d9a
- **69.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 18d3ace18bbe4f2094134bf8f6029311
- **69.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e51c2f3827b94a908028d2ba3c48880d
- **69.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 576aecff21d744b4a0a89d96239ad866
- **69.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e26c7b403c9c4193a1713354bb87de68
- **69.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5ca0c86dfb1645059bdfd0299f74179b
- **69.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: de47c860530f4657b490a1a901e96c7f
- **69.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1bbf415dcb084576bd7d5cc900c0c602
- **69.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d4d9f78a1bfc46788155bbb4ae2853eb
- **69.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb4afa9e90564f6db13ab43120addb07
- **69.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: fc1cde09433e4f86a4c66f2915baa416
- **70.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a3520af03244b29ac4aa0894c966c6e
- **70.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8bc6c6e3433d463fa05a0a97969cae20
- **70.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3d2ab51c0164adb8eee300c7c180d79
- **70.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 3b279ebda26544c0958d5d2904b27dbf
- **70.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: efbc55662cb64118a8afc26d70cb3497
- **70.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cdcbef31a89640a4b9c87aa98db92f67
- **70.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 79f690103e76449385bd313a896ae3af
- **70.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1063ffe9a98844ecb61accffb31e3bdd
- **70.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 14404ed26088484191262d4bf03f841c
- **70.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 434b94d4e25b436996ef8401983973b2
- **71.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6a87638dbaa41b9b95290e7339d4661
- **71.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1420; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 16df6a2e38ee44aaa9185e9b42a16ab5
- **71.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1424; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 325a9102912545faa2d0e8366f2ae4d5
- **71.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d97029e12b2d492f98725337ae7fb0b3
- **71.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 040e67642f084e3084cb540c78d97bfd
- **71.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb9a04c1d1d049a185c721e26f807715
- **71.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1432; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d4750127e4994990b70f42a40d6d8f45
- **71.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 908e59fb360c4a3e916048bb060d2344
- **71.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1436; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 60e19dedb65b4df4a19783d120ea5d22
- **72.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 37f62ed0cfde4a7aace4da08dd82393e
- **72.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1440; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 45122f9e8afc4f8b9811739c2a887d02
- **72.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b07d6e0a039b4b5186372f872f6bc4b1
- **72.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 78c98406b5c84a62b069d1c30925bd00
- **72.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e4e61908c0c24ab1b1317677a12188d8
- **72.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1448; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cffe8db257b24159bc29075eabbcdaf3
- **72.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1dfe863577eb40708e67f555e6bf35bf
- **72.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0e01a1cb6125469faf1cafdd9ca0ebbf
- **72.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 251a5e5efac544f495980f56757f43c3
- **72.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1456; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: a7cd6f66e9624d189c90e610179aadd2
- **73.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39e7f752e9884b63999c9e241f795d4a
- **73.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8523155caa0d425cb80be2d64b08f42a
- **73.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e55e0bad5c1c48839596adcc3d94d0aa
- **73.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1464; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 776e8f1868af40798480df072d50e77f
- **73.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b133838e11084882ad14bc85082142c1
- **73.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b7836f3807044e9ad79cfcab5b3c9f8
- **73.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f947d7c39bc4dfdaaa46457d4f5a655
- **73.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1472; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f6d25d204538458c87dafb1855eb94ae
- **73.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f22888bf8b00444ca680acc34b1c3a04
- **73.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5f480f32a01b48f0bbb242b8154d9872
- **74.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 04feeaa3488c4bb8b33adb7157505c8c
- **74.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1480; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: c033f3f9aa434e678c4320df65c37600
- **74.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6d40cac36f1b4a4b9b8d0a58438fc6a6
- **74.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ea31fdfcf7942f6ad19e68db6acf23f
- **74.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e3ccf6ca59947b995b8b4b140ee50cd
- **74.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1488; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 01adca8c579443e1853ef0de5837d3d6
- **74.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 967c930b6f924912a43fe835a565dd39
- **74.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d61a233c765a4fddb2a1aa5b163bd245
- **74.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6a4a0f4acb844da988760fcb8687609
- **74.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1496; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 991ea30572534a4f972f6c2e11cf3925
- **75.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: fd3b31511f644ddcbfb090c0cf0ee4fa
- **75.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3db96cdce7c641b4bb3a2e07138588ee
- **75.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fadacbaa5ad445fa90249ec2162d3edf
- **75.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e88bd57dcdd4bf4b40a1d751dd835df
- **75.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 36827e0061134ab1a43a40130595a591
- **75.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c36af1a1bb8d416c9fe483c88d955f30
- **75.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c8710c7a115342ffaaca9a95fc516947
- **75.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 96fe84b81a614cb18d8a67a7f8c1ab3b
- **75.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 3c44e578419f40e6a27a3b7e7cea3bf1
- **76.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 814af13940ee4655a548fbaf28cf4947
- **76.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3f980046ff7441e791a768353163a6e3
- **76.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 655c28edc8f141e5b44f59006fbaaab9
- **76.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1524; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 7384ea7617694a6985a79a374c24025f
- **76.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1f71e1d43694ac9ab270f7db9a9376f
- **76.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1bb92592b2f747a68dc29905693d8375
- **76.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1defff307bc34236ab0a3198bf14b44b
- **76.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: cd8786fbd7114693ba90e9a0aea000be
- **76.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b7ffae5908a45358b8674d7d91ae27e
- **76.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 62717cee36f8406cbbdacc762ec91028
- **77.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 59f8595efb4b4496b8997b19d480f17f
- **77.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2485442b209440d29101ecee8289ab2c
- **77.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 364133d2d0504734bbc5a10bda5a3596
- **77.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 31a38de1db9a4b13bf7bce4854b10d39
- **77.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 712ec5893a8f494588cd4c9ae8243acd
- **77.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9fd1fb57a91f48d8bb67270233596449
- **77.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 595483d8dd1b4c408fd6f8dbf339be38
- **77.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0cd1bb8d80224dbaa1263628ca2177c0
- **77.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c144943978941f8b5499a150cabd5fb
- **77.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 4652ce0d55ba4aed8f71d012c5722815
- **78.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 61171fcc5d434199819b25ed62707d35
- **78.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c732a746d73a4bd6bc0fdc9fec4a1315
- **78.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 09a22afbca654aa1a23a9f13fd103d7b
- **78.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 767139437c6a466cafba49063cdff9bc
- **78.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 620d8fe2d92a4cc2aa11b72af9db7950
- **78.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f2fbf7e89f054c8991145d1dbbbed8ae
- **78.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7405802c12241f694dd65382a91eaf7
- **78.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1572; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 3a9c394e72d54188b62f252dc6e80400
- **78.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1576; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 524880bca41f4861abce78b9f921da59
- **79.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e7ae48e73a654f629afc26da09eeedcd
- **79.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1580; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 41ecf7e572a9425490505925254fc066
- **79.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e50096913dd34ee1a2fb3fbc45d1e706
- **79.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1584; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d09c7059b93040ec86c8b00ca9a97c39
- **79.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6983f9f8958b4303866075ad94f54479
- **79.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ba73e7a7c484956b29ebbfc56eb233b
- **79.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f79fd953c84c4b2a800e00bc01f15862
- **79.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1592; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: cdfcb017f6504a31970038ed15778301
- **79.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 95ff852c993d4ea38b3c65cd4f207bd5
- **79.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 475d59ded1344386977d6bf614e73ce5
- **80.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab643f368daf4959b643d1b6055dc4fa
- **80.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1600; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: c23f5f3d37a74628baf9b5c4ad9cc745
- **80.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94cbf1bf647a4f3399c5ef7d3f7332b3
- **80.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 30c4062a73534be09ecac70fd13e5e72
- **80.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84e6ab9405774c4b836a671e48e10bba
- **80.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1608; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5938358d89734c3a8c3a8f5863dd9761
- **80.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c217dc3970b344a4bd79c9590ac24fea
- **80.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 261a240cf5b84d7d894eeab466233237
- **80.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 99c8f3a96f234d24b036a15af8626a45
- **80.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1616; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 29e9affac3974b9d80d6e3a189515244
- **81.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 472ddac4cc1f41d9a927cc9c5400861a
- **81.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a3e496d715504917874157e6ff07ff44
- **81.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ea6e8891b4354e94a44b28f006cd08e8
- **81.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1624; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 77065cfd82254e2483a50dde3c089865
- **81.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 220f5e946c4c4634b3d961df0f265961
- **81.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1628; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1130dbad1ac449be88b365e5c1c1bcd2
- **81.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c5ba62c6b958427cb5d8e2eacde8cf26
- **81.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1632; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: d260f954e6d4415fb1c893fe385df530
- **81.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 219bbd2f0f8a446492309af07868f002
- **81.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1636; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bbf5ad45f32543a9a00f6cbd745b943f
- **82.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9dbbc79bef3d446091c492277fc96824
- **82.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1640; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cf8866b9c3494d24be966ac1e062a58d
- **82.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb2d257f6fd84af4b38a01dece8f6421
- **82.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 481a4c1a5dfb41b6bd61d3bf0d191c52
- **82.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: daf70ab8d4f44e4fbe4307abbd41cd44
- **82.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1648; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 07faf4cb33c5480299167a9b46794e4b
- **82.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 08819a2698c44a3ab0ae67a9ee182b55
- **82.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4192df3fbbc4741a52282d190a52242
- **82.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 53acd518dcca4e4da4b8106543e33107
- **83.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01b10069759a46b7ad080cd811d2a607
- **83.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a94b66f2aa304408afb113152bce7792
- **83.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7bcfe499d1b4dbebb478bd373fb4340
- **83.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b40ea5acb64b4f61b2e2478120bd162b
- **83.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8551870605f44835a54aad19aac4950b
- **83.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: a16bca66218643919816bcbafbdc23e9
- **83.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 01ef9c74f5be4753b6a73afad867d82a
- **83.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4cdf357d4e9c463ba10ced470f9fea96
- **83.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 04b7e01b9e5e440f90fb76ef0f628cb3
- **83.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: cdaeaf4a51b941f784950e199c2b5dcc
- **84.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb0c74e54906470eb54a2fdf4d08928f
- **84.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a24924a6cd945068807391b4b4b3e5b
- **84.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 35f6686768ed443ba6b956aed6d04de1
- **84.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1684; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e916bc30cd3240ac8e47c95a5b532400
- **84.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 266f4ac9278240d2a5b138da2fc18c3a
- **84.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f9e9859ce5424a8f8d2035eac7748f59
- **84.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16a322ab103b4fb592d622438ac23ca7
- **84.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 33cd93f1d9c54c268ea37e5449ba7812
- **84.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f66b79657a314f818afc991049cce027
- **84.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 32d59997bff6486e8d215eac0e6dceb1
- **85.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a0f7ea5ef2e4a5f905dd0b48511778f
- **85.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: bcedcae9d3dc40d0b239f28daf23a89e
- **85.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6fff82bad1a245ac9ea9e629b1042c39
- **85.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 759836a830f4441ba10403ba4839507a
- **85.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92c08274ce0041858732544a3a49b749
- **85.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8313d9d9353f430587e567d980029789
- **85.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 670b8b6f9a1c43b78dd0e9108c3d18a2
- **85.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50ca00f0e0324395af3d6dcbfd7c8198
- **85.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: facc2a0730ec478d8cdf1fd4a22f0236
- **85.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5139772120b341959aa4f0a48f831fc9
- **86.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b70964070c5342209a72e0f6a8b115bd
- **86.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bcd16275d1c54dda82f5d342e0b13606
- **86.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d401bac2df64da2b48421b857d4e727
- **86.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1724; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 165fb4c64eac4d72869ce85e7f0d41dc
- **86.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1728; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: f312286a57a749e0ba1848c87673d514
- **86.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12fc3d48575b49eb8777e17843b92eb4
- **86.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1732; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 62ee58c313184e8eafe8bd0bda40ed25
- **86.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f9020577348a42d4beceac4245c197be
- **86.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1736; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6eef8811bbb04973ad426520899c22be
- **87.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4364c66ea5794bf193c4f36fc5833302
- **87.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7a3752707b8e4031bc47719fbc79ab69
- **87.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e10b0e6e86f4a7f8a2220eca1a84bff
- **87.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1744; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 52b158105d4b4b2bac527ab66abd0e0a
- **87.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65bc291b8a44476b87d73b7fe7b5632b
- **87.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1748; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d6bbdcae972546bfa2ae41e1e0a9f90a
- **87.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d05bbcb5151431dbfa07ea75ff3d74c
- **87.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1752; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a4a83a400eca421ca6304c09a8388dfe
- **87.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cd1270e948e34fcc93faca11d9d8fdf6
- **87.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1756; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8faf0bc6dcfa4342aa36fb95a3b4fbf4
- **88.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ece1213032e644589c7aba7ec60599b7
- **88.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e91fef22948043a69ffa31eee6f55a3a
- **88.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fdf026d840e24a8bbae520ea24fba27c
- **88.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1764; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c383bf5dcaee471bb4a7924bc66ea35f
- **88.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 44c2dfb20c2e45caa81410f593c322fb
- **88.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1768; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: e9ad72a8252b4e73b4ffd4eeab0b7c4c
- **88.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 84d4e5ec876d4d00bc2dc946fceb3559
- **88.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1772; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c9084e1234e43c99009dd2c0da3f5bb
- **88.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d975de93610543399c6803f4c583a6fd
- **88.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1776; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 4be580e9758349c0bdc11ad991d70c07
- **89.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4676deab77b744cd9efe1f949d881bd8
- **89.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1780; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a71ba60f2bff4a91945b3f2efa0b5e00
- **89.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5a3be95afa58458bb2f6007a13c2d397
- **89.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1784; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 95fcc6a2e665408e9ea42fe5ed1b7949
- **89.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f391e0b0b7d4046a7d56ae13e658319
- **89.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9b918d906efc4817b8ce0e20b7bc3a70
- **89.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a4f17ea4f3b40d6b0d275ebfdab574d
- **89.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4ec18b2713234efcb14770b5e6386dc2
- **89.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ca0ca20e365c46caa156ff9ff18eacd7
- **89.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1e26c72a42474cfdb1e8b67e37879d85
- **90.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dac35221886544c4a5bc248bdd1044a3
- **90.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1800; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 63b55487ebe348ffb58dc46da74afbf4
- **90.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9b402758bbea46d185e318f51583f427
- **90.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72b7eb2ec21d455d9e4ac11a336ab41d
- **90.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 02f77856ef284621845b34f4cd60ace7
- **90.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c00845179aaf4323a205274c76ccf380
- **90.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4cc4f1275bb24bf78e569f9659ea8169
- **90.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0619848bef3046a681ba662347a8eb46
- **90.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 430413bd5f5a417e98a1f7cd0934fdf8
- **91.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c507995ed9454bc988b356da78f614ea
- **91.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 1cf421624cd447e684090aa1f60c8a58
- **91.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 378c472a54fb46219787a61a76234837
- **91.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8262663594e64c58991d5f1005d5a742
- **91.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 243723dc983c467a8d1e6f5727206aea
- **91.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1e7dc68dfa1a42d29c053cee86b49412
- **91.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fef7673b61a0401fab047aa7077cb74b
- **91.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 64b18681c2094e8cbfe5d40fd735f981
- **91.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 859b19574360446d9526aef6d79f9a06
- **91.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1d32df2f1b74494d9c57a08222164cd9
- **92.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c95d502da064366ba3d42f8165d1708
- **92.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ab2e17fb30b14618b72b4f22d34ed6ba
- **92.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a50b17002f5c43dea95918942696f25f
- **92.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 30fcf9ae592a4acd943e069daa6e85a8
- **92.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: abf80b3c4189454ba10945af9c67f307
- **92.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec33a1f031774d9e9515efc7ee68ec29
- **92.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc47165a425e4edf88cdf2cc7b148059
- **92.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cb87b1b8d05b422787cfc635762714b2
- **92.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c88ee6d53d484e0e9c12ed9f26ca3722
- **92.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e5e17c14437409ca6063be71aec6f21
- **93.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2917db3f227846798668fa2418a7ee4d
- **93.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 2c3f71600a7a45edaa3a37e7496ddaab
- **93.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c0dff5d1b1c4214a7ec9480200c033d
- **93.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9218dc7082e84338a3be1c687c369ec3
- **93.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c856ba694fd4ec2a9632f8372603884
- **93.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1868; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 6e0f1b9aef8b4e359aa2b52527b8b91b
- **93.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9dd5e63a38a54b78bebf8d35d2e95d86
- **93.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0ce2463ec4de42dd9ba6eb9aa1218ef9
- **93.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d147f998beeb4a1bac53f7747b834bb9
- **93.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1876; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: e8cce702a629462aa0b82f339fd5ac90
- **94.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 8a2d12ed47b0443db9c9c5df2dc661ff
- **94.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 907cb28856cb4d2ba8916532ecc57acb
- **94.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 990a04feeb0249008642bc3873c2b065
- **94.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ecc44b56c83443619cd38ffe5cb45b9f
- **94.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1888; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5f2bf99fcc2f43068a75b0faffdee38f
- **94.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 953514d123ac4737a7175110f8a8c176
- **94.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4a390cd5cf4340ad8d17f5353e56729f
- **94.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a3d619c463544cf1a15044e243a93c15
- **94.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: b4d4405e673c415380a7bc691138377b
- **95.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b1554abdbb44a938c34704a9dd83aec
- **95.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1900; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f57812e1559941c2bc59a7f8435748bc
- **95.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bea23b6d3780443989bd183bce0deb6c
- **95.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1904; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c138abaff85a4ff0be4f0e7ea68b8937
- **95.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bf91bb20083f420787bd08dcf478868e
- **95.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57dd67dba2054d53947da1952ce60383
- **95.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: feb0b86abf1b4aa1874786d838dfc112
- **95.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1912; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 583b62d703664211a9a95e809a13c4fa
- **95.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d98fb1f6bbe5469a836f01b4382ec32a
- **95.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e01360c52054e618faf5f53f2b6971b
- **96.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9716fdb80ac340a393dd33716f8e2a9d
- **96.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1920; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 042b4a1f9d6f4e02a2b3c19716f2d295
- **96.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 48b32ba04f564f3b9775ee106dc05e82
- **96.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1924; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d2daba3715094652ab5cc54033401b7b
- **96.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d83cbf6eb86c4096a0d5a1945134beaf
- **96.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1928; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: a0c07265ac064bd393d9f22336a88244
- **96.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 33f60a6f86084cfb839619d204367b49
- **96.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 841b85764ac440ffb93eb5e7f9ba05f3
- **96.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 11651e903a24431bb03b3c3107d34100
- **96.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1936; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fd447eba17e64bd1b364be36e54b9ab2
- **97.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: df80150b34d24d7b90ae198b125cbd4e
- **97.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 79152d25df50471fbd829162343fa9d8
- **97.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cba175bbe9e9414c8d4758b5fc801281
- **97.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1944; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: d3fcd409274741d4a36a23791904df3f
- **97.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 353b4fda7959412e861dd0363fabda9c
- **97.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1948; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 848cfdb41d1a4e2e982fd27838cbd24f
- **97.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ce03638bbbd3400b8876eb6004abb037
- **97.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1952; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: f4e5376e4581434c97e01f8bb3e8c24f
- **97.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0c04e21ca11d450ea3535065c6ed8463
- **98.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 349e3238fa6f431e8120d3094014e726
- **98.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 81cb59cfbcf74fb0a66a05f3d40804a3
- **98.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 329909db28cb42aeaedb11857de231a0
- **98.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: f24c13231d88461cbfeff3e20b83aa5a
- **98.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e56f6f180654555a3c62bc47b4057e8
- **98.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8da01823d144f449d3565f5dae9f296
- **98.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cdc0856030074b84adce0cb1cdf8e1cb
- **98.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 1c4aebe1d16644c3b4a0c9378cad51c6
- **98.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f14280185974c7893863b20725b8f74
- **98.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0bf0ac2c9ef048cdaa16e92872177e54
- **99.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d4331c8e1ce4b66be6e662604736a82
- **99.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 172761f1b05e498895fe80dec5b726d1
- **99.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69108426e2a84908a7806083b9123de0
- **99.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75876b0f22a644db9b853afd22a1fbcc
- **99.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b1e0f2dca3de4e2496f7007a3e27f20a
- **99.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 86e0bce14b9541889c258a46bf3827ec
- **99.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eed7a4d9760c49b9a89a64bcf36f0360
- **99.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c86bcb83ca1447579b535946f9d897da
- **99.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 714701c0fc374356a077f09e25cd63f0
- **99.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ebaa4a610a964e5797b24de34a22ebea
- **100.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b78f4f5095849948088d048a6b31002
- **100.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2b8126446c6a42ff84db01048b0f5fd3
- **100.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be46f8916b594827a777778232cd437a
- **100.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2004; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 30ffe17ba1cf4bb38d96b0cdfbe08938
- **100.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7ec0af272344504a6bf79d5cadad4bd
- **100.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7b3c2d17ca004f5094bfa738d190096f
- **100.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2fbcfa26a18349d99cc097f291be069d
- **100.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 60d41815aca84a12a52bf946feb68432
- **100.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e763cab5fe1947d78a8af08c0a26be6a
- **100.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f4f25edb37a47f386d7c3c18681d487
- **101.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9983c8066b6044d9b99bd0e79cb80454
- **101.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2020; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 5e6f3a2c07474b1c8ce5291eee0bc2f7
- **101.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2024; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 77cc58ae2e5547c0b3475f352ac62a72
- **101.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ae69e05c5c547e6ac6a9caa8b112a4f
- **101.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2028; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ffcaa2c7e4a418395e25f6a0da5e74f
- **101.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a23fda95cae14950ad7ab40ee100c672
- **101.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2032; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 899ce79abc0f4e9dbba08a69a826dfb8
- **101.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 354ac895b91045a2bf9d3bae4ce165ce
- **101.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2036; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c14062c1403f4211a7f85e93b91005e6
- **102.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e9ed7ec704a438aa667aa6b46fa9885
- **102.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2040; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: c2c42c0c64c546c8971f0034b8ef03a5
- **102.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3fe4350085e04d6daa61899b921e2568
- **102.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2dc785d01eec4408804390f4f7c1c888
- **102.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e1d6a9847ae41d08176bf9b71339277
- **102.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2048; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: f7283b41f06e4cb9a6eb79a5560042bb
- **102.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d9f908a095d4454a76b70f3885ce065
- **102.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2052; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d705f453f13840afb6d4c4c2569a22b1
- **102.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95fd3139f88349b7bdee2325b14cc5a2
- **102.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2056; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 820d6783323e4f1ab36c462bcca23023
- **103.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fba275c527f043c882deb91e88323704
- **103.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9dbcb34653e74f7e8cf98bf5d6fd3abc
- **103.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8cb82d7333174177982d34186b0b8e52
- **103.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2064; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 77da7551d82d446a8f1bcc4d765daf6d
- **103.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6de9d0577a341cc98df87777a15c9ad
- **103.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2068; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 11702acfd4cd4e9bb384aad5f84ddaec
- **103.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d447a996766c4a78a1f840df2f65d457
- **103.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2072; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 63d838de804945b8b05563e176bffcc8
- **103.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 95e91e09984f42e9a88f5240d386c89a
- **103.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b6be6b6eb82e498589e8f842edb5ee20
- **104.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f3f8353d59b46549d8771866074c217
- **104.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 89d7961cdae84309aec3c59357f33042
- **104.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b13da8c029842338d70fea425844a16
- **104.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2084; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5770ff59c5954933b9bfec581c106214
- **104.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b8e0916361846fe866071bc47d03e07
- **104.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2088; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1422654b0eda45c0b91889910fc2c080
- **104.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6795a7e794e44278bf931e6d09053494
- **104.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2092; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1f8be0ccd4b74ce48bd472dff5096cef
- **104.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fd7eef347a35458bb6f0524455703e56
- **104.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2096; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 165e68fb86ec4321b842cffce36a0f55
- **105.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9c8371b8c0cd47e5bb7af819956595bc
- **105.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 396fb87a5d224235bf0aa5c1d576d25c
- **105.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0899bad646294c1ab014d412f0ee2763
- **105.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b95950d93281459db8dfc71a12ab4e77
- **105.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e2696a6370964adeb46b36ce0e9e1da3
- **105.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 40f0a4c1f6a545be9b0468e6d57666fc
- **105.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5436eec9a7524c9db670d963aab823ff
- **105.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7c76da16cca543d08c9f6491e16a0381
- **105.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 8fd275c5b1cf4c30af3c9258f76e5576
- **106.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dd9cd870e6e64009b017c1de4d106ca3
- **106.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0508c98502c94a578fa4fab173c17b8e
- **106.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f0dff724f3a47e1ab27604a4f1c022b
- **106.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 6dc6570cbe0847a3987814da9b62adf7
- **106.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 70b79d9aca7444fab7e098735524b44b
- **106.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 70c4bbee43fa4427aaf71f74b1f0c766
- **106.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 93b7ea8f76924b349606dfcfb15a4684
- **106.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 756a6a8e69c14a69966c40d292879da6
- **106.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 70a80f5e950a4604afe1fa069e64e4c2
- **106.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f8cb4e0e82e14c6297681bd0e0035798
- **107.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b611c270b9c045ffb10d8f315f8555c1
- **107.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f266a8ef11914d69a7458c88f08e6907
- **107.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 05b538350b2240b3ae1ce8eded3ecb76
- **107.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 144ee9d072984605b5606d453d96607d
- **107.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b91964f653047d99976c7923105d84d
- **107.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 13248fe4d3bb4ea0ac2d5dd428483fb3
- **107.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3128691f30245b0900b6dba0e85d4c5
- **107.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c501788e623d4c3ea7eb1cbdadd5f5d4
- **107.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 029d0b69b89844f0b0362f82ad8c024f
- **107.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2a3d0ced37b849988e6ff3b68743044a
- **108.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1eaf8773ff474269bb1bda7ff9b9abe0
- **108.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca928d607ce9472e8bbc31c23ef79ac6
- **108.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e6a968c4a0f4006a7608449aa76e70f
- **108.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2164; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 02f498a96d714ef491f6148e9b8bf9ad
- **108.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2168; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 91bb77179f6b447892b4c032d52ce8d0
- **108.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7969534e43f144abb284aea1e91ae688
- **108.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 30dd7ed4f61f45e58f371ff2e510f463
- **108.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 726736ce9d6a4829af953feb2310d022
- **108.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2176; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 92eb1ab86585487dbee47f404701d3c1
- **109.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ccbddca5b06c4df49f1eafdefca9dcf6
- **109.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03a104a8b77e4525a30bc768dde97854
- **109.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e10b95e45d654c06aeeda1e4f67e3478
- **109.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2184; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: dad57fad25cb4090a2e9daa9f492b2b6
- **109.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3fd34235f3eb473589c690e303bd9c3b
- **109.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0404d29baba44c8fa20ce18b44507004
- **109.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 59cc3e8b92e6440c9a79d447e043ef3d
- **109.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2192; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 5ec49a545c3a447e94a2daccbea14b91
- **109.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90dd8bbe8aff4f758372c628690b58de
- **109.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 218d55bfc83b4292a0361f06a2ec624f
- **110.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 374f0f93ef794b8797f627c01277b889
- **110.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2200; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a2fee0099ecf43b49ae0f6eb6a0d67aa
- **110.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f99c39e2e9a7403cbdefab178a739232
- **110.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 43ab7b387bbb4fe9a67e66dc23bfb292
- **110.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab3559ac6ff3418a911738ebc3b3649a
- **110.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2208; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: c8d9c4a47699449e83aaef42d70bde1d
- **110.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 93882be36a5641f48f53f07ee72f7496
- **110.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4952ee076a764f0daccb0d642ba91f1c
- **110.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ab515ada5ce4e7ebfe63532dea2ce8b
- **110.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2216; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c433eb4e5c1b480b9f0a6f6a1cd6b424
- **111.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67d182d688384d3395eb91630c1a2e3a
- **111.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef62093caf334d72a8c6d812d2344ce9
- **111.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ff38146299a4411ba12532ead21a820
- **111.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2224; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d3be63ed153446f3aeabe36686ae41d9
- **111.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a24193ba4c1848489eee389982ee286f
- **111.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2228; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c8d0dc11eabe4e8295c98b2fad8b7d01
- **111.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ba62716122c4f608cd91a530ff526e6
- **111.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2232; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 8141ff5645344030859d61e54c31eb37
- **111.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9599baaace0645a18d8cb8e85726eb79
- **112.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9330a47957064b5d83bfaa97ac139f90
- **112.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad1082275f444d77be2b2c19fc8985e2
- **112.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a17a1108b015402683f25807ec8c43cc
- **112.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2244; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: ae3b3827000f4c2b8bffa3fbb39a607c
- **112.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2425f863aabd4efdbf3cf9bbc2a1aaab
- **112.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 234a4adc0e414393b0afc2d41ce04094
- **112.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c7f949a06bea40e0a0177a57b888c7c1
- **112.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 664587a2b96a4aaeb5e5a4572142f026
- **112.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fbb9dbf77ba24f518da61f8caa5a6402
- **112.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3fc392e1e96b43c698a93b425ad8ec61
- **113.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fabb7807ca5c4724a3711256aa2b8e97
- **113.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 69d6b9eed1aa40e7abac8f2d9d9102c2
- **113.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 571e27f3adce4abca62f372ecea86fde
- **113.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6525620956804b119ed97f9148877c8f
- **113.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95d8c8bc96a446a58d21edf3118e3a2a
- **113.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cf034dd925b243e6abbe8bc42ad62b2d
- **113.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83b65b3de6bd44258b535d04f8bb9c52
- **113.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8b97e36f2e9846199e76d7c9795347fb
- **113.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f0fb0d01f114963986c92fa29b3407d
- **113.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 873f22f38b88467e901a4debe5fbe097
- **114.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28f6cbc8091b40f2aa44331738853048
- **114.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fa72a38d4fec4113b419f2896ce4d273
- **114.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0fc59add2d684969901644419ea3c902
- **114.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 8d0a8154958f45b6a543011aa7a4328f
- **114.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f0236091d8fe4b9cb12153e32aa52db9
- **114.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1638df89758c42d6b196ac1d14f8e70a
- **114.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c847fbb49f246beb4423b64da83d435
- **114.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 633844987de94909941ac64b29e30cde
- **114.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69855c1cf6d04daeb1afca2335cbd8dd
- **114.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c4da6880e8748c3b3873f7e2eb8c79d
- **115.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ad140a5d36a940e0a5592f37e3f6a65d
- **115.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 85465c61847c4ea285d76eaf2f903155
- **115.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e47a29de44084836a731784a238a4aef
- **115.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9867a11a1c346e79a3fdb74ab643df1
- **115.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1000b539f0f145c1a02f4bc643be87d6
- **115.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2308; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 67a863637ca34f65a5158d8f0411adae
- **115.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2312; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 6e840e7fb4594f578dd35e9ac1e4466d
- **115.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f0435039b7ec4c50afb75244f262df81
- **115.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 81503ec8b8e24adbac6165b64805d319
- **116.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a60b057752e04250a6d3eadcadeb9beb
- **116.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2320; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 279d9e7ecd864534abcfcd17b06bc6f0
- **116.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c8423938cd243d1b23b52443b60170e
- **116.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f78e530941864131896a6683ac1ac078
- **116.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fabfbaea8c8749be8864838d54082c20
- **116.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2328; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2e0a9997fff24046b79299d1ce97bbb1
- **116.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 603f1e1d6d8d47cba8cafe817d61ed73
- **116.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e0ac0f2166d4ed79ba4ea16994a45c7
- **116.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e4a70f6d9d24db28541ac1a752a4622
- **116.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2336; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 910812c9a23f4066ba2337d90f194da4
- **117.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e214f354a9a644b6815cc77be8123c64
- **117.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5d7ec3aa225a48e4a78e1012009125c5
- **117.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71718b6e996d48c99299581be3903b85
- **117.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2344; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: c90de41513c44c7b97a37a987170773a
- **117.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7966326b243f46359918cbc34fe84f76
- **117.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ce4e0b414d7422599b17d4aa85df4fd
- **117.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a2c927b454644b4a2b0a9994a5ab7d2
- **117.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2352; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 91195b70d6a347978e697c909c6e9089
- **117.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d70998ed3b9b47ca8c14ca196b471814
- **117.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 17b543c097ed400eae496be55fe40a3a
- **118.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8da5a2d402ac4ca78209f648e5f8a5c4
- **118.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2360; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 99ed3cf247544673bb501e93cc20deb8
- **118.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c02e8b2e991e43fc85d658cfe9866d41
- **118.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 194882a5fb2a4701b7ebc243a814819c
- **118.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4eec747f33674adcb46a2fb7f60628cb
- **118.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2368; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 36213f827afc422c87cfda0244c7edb7
- **118.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0468ee76d3814068aa99c901f01d559d
- **118.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2372; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ef9067d565d4d52b80506b4e8c230d7
- **118.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f4a386bc98e4ef8a02d0102ad2e9664
- **118.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2376; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 995112c71ee449a595ff8103cfa4b14e
- **119.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a9b3fdbb49f408ca3a6b9695f5f73ee
- **119.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a48fb67586d64b40b7d410192b537c28
- **119.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f41309f0fe54b6784be3de3828a5220
- **119.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2384; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 2d1ba532408b465583915800235f39aa
- **119.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 4661cacceca448338221e3b819477d9e
- **119.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3bb912925fb44e5199da26745e071f2f
- **119.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc48fefc64ba48cd88395752517c7d9f
- **119.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b806837ae2e64f2e82b156a0218ac78d
- **119.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0b396277c30e48f7874ccbcbbd9440bb
- **120.27s | G4** Inputs released during interruption; refs: 91f5cc52ab124ba394592a78857541a5

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 9; Not applicable: 6; Partial: 6; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `51.477s`; investigation duration this resume: `104.695s`; cumulative investigation duration: `104.695s`; per-issue limit: `200s`; new calls: `1`; recorded calls: `1`; reused results: `0`; remaining budget: `1343.648s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| off_line:visual_quality_not_assessed | complete | complete | 104.695 | 200.0 |  |

Codex reported 1 distinct issues and 1 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.
