# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "gcastarter", "benchmark_version": "V4.5.133-GCA-Starter", "duration_override_s": 30.0, "duration_s_per_game": 30.0, "games": {"count": 1, "samples": ["asteroid_capitalist"]}, "headless": true, "model": "qwen4-35b-a3b-compact", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["asteroid_capitalist"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261231T222230Z_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V4.5.128-GCA-Starter"}, {"classification": "historical_context", "compatible": false, "reference": "V4.5.52-GCA-Starter"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 1864, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 990, "http_requests": 2, "model_calls": 2, "prompt_tokens": 17015}, "bytes_written": 3475594, "dropped": 0, "dropped_essential": 0, "events": 1839, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0001005090307444334, "instrumentation_overhead_s": 0.1489222072996199, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.04568106681108475, "total_instrumentation_overhead_s": 0.1489222072996199, "trace_bytes": 3475594, "trace_writer": {"bytes_written": 3475594, "dropped": 0, "dropped_essential": 0, "events": 1839, "flush_complete": true, "flush_duration_s": 0.0001005090307444334, "instrumentation_overhead_s": 0.1489222072996199, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.04568106681108475, "total_instrumentation_overhead_s": 0.1489222072996199, "trace_bytes": 3475594, "write_errors": 0, "writer_busy_s": 0.1515047682914883, "writer_terminated": true, "written": 1839}, "write_errors": 0, "writer_busy_s": 0.1515047682914883, "writer_terminated": true, "written": 1839}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 111, "mean_s": 0.050553, "p95_s": 0.0541, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 70, "mean_s": 0.0364273055090702, "p95_s": 0.05860461900010705, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 111, "mean_s": 0.153133, "p95_s": 0.2655, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 37, "trace_errors": 37}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `67888e2591df4f10b7d7472b80f92441` at `0.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `64ab9df6715b466ab972581a3b69a80b` at `14.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a0741b96949c4405b3d84f87aff19981` at `16.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `8506d27fc98145ec948f182f78b40679` at `16.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `4b0ff8a4c0f047a8879d470d6244d9bf` at `16.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `0096a3e3e78246f4adfd6f636f2ccb63` at `17.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `93b4e7c467634a2e97b9d17a2568bc5e` at `17.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `46e150ba6c4e422081be127ff38783ae` at `18.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `ce61cc70bab74147bb5414c96981c300` at `18.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `cb562343c24446c5862d12e6d9ab3e2f` at `18.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `82ec62dcd2314b64bce0ae2d792013de` at `19.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `24ffb740878c4ca3ab34422478527663` at `19.6s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 2, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 2, "successful_responses": 2, "valid_empty_actions": 0, "valid_empty_requests": 0}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 2, "responses": 2, "unmatched": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 70, "lifecycle_owner_samples": 70, "lifecycle_samples": 70, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "asteroid_capitalist": {"completed_actions": 23, "completed_execution_ids": {"count": 23, "samples": ["1f8a07db7e3049d59ee1e9e53bbc8872", "24dfbc0de97a4c36bb42f45db8e4b671", "27734c6e5cf7401c848e8af9f45a9aa2", "28e60c41c265499b90cbe0224ec315d6", "3ade5b34298a438485433fe796634bfa"]}, "completed_programs": 23, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 27, "cpu_suppressed_by_lifecycle": 27, "dispatched_actions": 27, "effective_actions": 23, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 27, "samples": ["0b2bca3b81eb42b59242c60cdef296af", "1791a291c6ac4a09b37d1a287e8d180b", "1f8a07db7e3049d59ee1e9e53bbc8872", "24dfbc0de97a4c36bb42f45db8e4b671", "27734c6e5cf7401c848e8af9f45a9aa2"]}, "physical_inputs": 43, "selected_action_decisions": 27, "selected_decisions": 70, "selected_execution_ids": {"count": 27, "samples": ["0b2bca3b81eb42b59242c60cdef296af", "1791a291c6ac4a09b37d1a287e8d180b", "1f8a07db7e3049d59ee1e9e53bbc8872", "24dfbc0de97a4c36bb42f45db8e4b671", "27734c6e5cf7401c848e8af9f45a9aa2"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 23, "started": 23}, "terminal_executions": 23}`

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
Value: `{"deadline_comparisons": 0, "games": {"asteroid_capitalist": {"count": 2, "median_s": 4.6489704174455255, "p95_s": 5.193884745007381}}, "outliers": 0, "threshold_s": null}`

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
Value: `{"asteroid_capitalist": {"fraction": 0.07142857142857142, "lifecycle_s": 14.0, "observed_s": 1.0}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 14.0, "observed_s": 0, "program_success_warning": false}}`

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
Value: `{"episodes": {"20261231T222230Z_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 70 | 137.603 | 0.0364273055090702 / 0.05860461900010705 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 2 | 3.932 | 4.6489704174455255 / 5.193884745007381 | 2 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 2 (100.0%) |

Physical execution owners (from confirmed action feedback): {"gamescaling": 4}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 70 | 0.0364273055090702 / 0.05860461900010705 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 2 | 4.6489704174455255 / 5.193884745007381 | 2 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/2 | 0.0% | no accepted, applicable guidance influence record (2) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 70 | 0 / 0 | 43 | 0 | 0.0 | 0 |
| 30.0–30.522499823011458 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `b9ae8953bdd043fa9c0ba6ea89cdc2d2` |
| 1.4 | 0 | 0 | 0.0 | 0 | `282446f692814531a8e1a73e45de8cac` |
| 2.6 | 0 | 0 | 0.0 | 0 | `3092e52688bd4141801ec64283b2dab1` |
| 3.6 | 0 | 0 | 0.0 | 0 | `dff1c17219f548539fb55596b7a47ced` |
| 4.6 | 0 | 0 | 0.0 | 0 | `68956dc6c6ac40a9a644bfc7248960c7` |
| 5.6 | 0 | 0 | 0.0 | 0 | `666f1838985c42378f814d2917ce764f` |
| 6.6 | 0 | 0 | 0.0 | 0 | `4a71756649194ef8ac27d008ccd03f68` |
| 7.6 | 0 | 0 | 0.0 | 0 | `f757b3b3b700455c92bc59f1ca6e0e57` |
| 8.6 | 0 | 0 | 0.0 | 0 | `71d9c078d248435db5d8bc7a706ebc21` |
| 9.6 | 0 | 0 | 0.0 | 0 | `daf1dc31eb474dad8e8dc36dae7b563b` |
| 10.6 | 0 | 0 | 0.0 | 0 | `6b5a38adc0734a489e30bf3943948bde` |
| 11.6 | 0 | 0 | 0.0 | 0 | `c07b50a2b5804313afa9f6bd1f9f70d0` |
| 12.6 | 0 | 0 | 0.0 | 0 | `82e175c0fed4452380885433051cf744` |
| 13.6 | 0 | 0 | 0.0 | 0 | `6d9cfaaa7f124ba0a99f70d575e13f7f` |
| 14.6 | 0 | 0 | 0.0 | 0 | `79e4aa62e7514de48bb573c822c7916a` |
| 15.8 | 0 | 0 | 0.0 | 0 | `42d93474729440448442abfc2dc6e6a0` |
| 17.6 | 0 | 0 | 0.0 | 0 | `8ec89bd6aa544804b95b89019dcf0849` |
| 19.6 | 0 | 0 | 0.0 | 0 | `5442ccb42a53449580dfaa72a67d680c` |
| 21.6 | 0 | 0 | 0.0 | 0 | `dae652ceb31d4fbf8b9930ddad10d770` |
| 23.6 | 0 | 0 | 0.0 | 0 | `68052dde74e948cebd8ca441dfe359ad` |
| 25.6 | 0 | 0 | 0.0 | 0 | `6b82867f1e324305b21fe61aaa3fffca` |
| 27.6 | 0 | 0 | 0.0 | 0 | `59c402582f3246e9a8f94337313422a9` |
| 29.6 | 0 | 0 | 0.0 | 0 | `b903ab85f89844c1882e1b8b15840f98` |
| 30.0 | 0 | 0 | 0.0 | 0 | `f88384b937c04ac4ac1ba543c5fedf4a` |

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
- **Strategic LLM:** insufficient_outcome_evidence=2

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
| asteroid_capitalist | 62 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 53 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=53.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — 20261231T222230Z_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.60s | G4** Action execution cancelled; refs: fa0ec4a20dd741cb91284205ecdb4325
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 09fb04bf88064e39887fa41956c607d1
- **0.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0d17595b6f6841bda2663c2a2d4d377f
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8567c7bf66a94af18ef857b33a924a1b
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:16; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2dfdf7cc16f34cbbb46342a92a58181d
- **1.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4bf6a4a6c7d84efdb505208448c4a76e
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: bb6bb1510b3943c38fd729631d28ceab
- **1.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9bb894d365764700a46aaa3e7ead883b
- **1.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:24; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b7d66046cbc043288dc249eec9dd74e5
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 803330cbb0c145279118c3441db8d37d
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: bb8ba7060d09425a8c17f234cd2e9dcd
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c07498afa3714133a257a8907407fc64
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:32; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 33f4cbfb842b4fc687ae4e9985198d68
- **1.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d030cb0084b748c69b776b1793b6447a
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:36; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: 25597f4432524fdbae067fd7dd799056
- **2.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: eaa760506a564ac4b356407de470804d
- **2.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 324a33d462e04662acef5ab7363b6e90
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:40; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 6 times through 3.2s; refs: 1c23f90bd8fd48aca2ea36f0ce618880, 9982db768b1d41569c80ada7481a89c5, 0b24467c5059421fbe4e5fb11f1652e3, +3 trace refs
- **2.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c0c200247fc0407a882f459c66d5ce31
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 31fa85b527c04d6cbdfe0b7ed14e2601
- **3.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 550e761c216241a4a76174404dacea78
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72cb3f91cde84fda9aa23bd4ca9f34eb
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f307436f46fc440faac168356bf00325
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ffa425e55059487fa1ca1e90884567b8
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 8181f80aef664a4e838620187e28897c
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53b9e92ca5ff4760a6cde0ad6561e4aa
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c02b9be82a34a90b0b97823986bc39e
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 82241f63d14d416481513df1ec327400
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: c34976e46d724bb9a84eaa27f72d1ca2
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60b1eb0f649a440685c9368ca765bbe3
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 02b9c88bd06146febe4306355d776cdc
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9c3ccf16d2f84232be250af116c04eb5
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: f97299ad89ec4c2bb8efc06ef5097eee
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58eef464b1b54fb882a6a0405db26b0a
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c0da8879986c4a25a9039c86b81418fa
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b88f1b82ab0b4e4ea8323cee74f985c1
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ebfad6ecc9e44dfea233d6a54a21345b
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2157ca99b5924d5f9d6951290067c34c
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a2036e39b864b9cb7433c57774672ff
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49dc85cf80ff48e486a0316390e3e473
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 3b916d9b4a404a929206140476606b81
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8109d3aa9ca94a32ba5a7e423e76c205
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9cfe319d10434b0882f61e26b24796b4
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d395fc7a0b404763a943b50bde713d50
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "a"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: aedb8348bfd649baa60423e8e0e79cb6
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f2b757545d5c4d43bd7d6592373a443c
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 629f51b25bac46a4ba82252a02de28d2
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8a691738443e4f2d8089a25b10af384e
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "d"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 3679d6e721aa4657bbe38598f76f4e21
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: abf12400977344349ed50e73131e446a
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0aed27e331f941eabf7dbf736f55d8e7
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f492e621587425cad82ae0a90a81663
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: b8cc84a849614b71899f35d17208780a
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e5b9bd0078149998d0b025f22d7841b
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6fa89fefa7134098b83661d4ec091f75
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7feb53ed48d7490caa137cb014ef5765
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "s"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 529e192cd7154da0adfbd12d454b54b4
- **7.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bbab05fbf6464f0caf388d58d3e4a94c
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 33e3f3eca2eb4f29943cc2cc002484b1
- **7.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 40aafd00d3b549849b83ff15b0bae7bc
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "w"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 87c46cc03a9e43a8b59414867e953080
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dcedd1f8ada04233a2c1f1b23fadefb8
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9dd763d9f3e642ce8e1a13167b9bd134
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5cef850244444f529910e73b6e8c0693
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9fb73c2ab9e94cf094029157f4c1fbd7
- **8.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 23cba117d16b40e080979df13e27c04a
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9e6398f8cde44e35a94514aad3c999c2
- **8.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5bfad4e2b2f44304a16d21ed1518524f
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "s"]}, {"buttons": [], "duration_ms": 0; visual=unclear; refs: 0879bda3b32149bebbb616e191e41ff9
- **8.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 00e257ddaabf4ab7b1d3888af6de6687
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 514ed82e0c884f2a9ddf1a060b63e8f1
- **8.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ae6bf65839c942199d7af880130be921
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "w"]}, {"buttons": [], "duration_ms": 0; visual=unclear; refs: 0bdc3a48062e4ee8ac82c1c99c7508b5
- **8.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68b12172122a448da3658c5f99f50be5
- **8.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c2995b73a3243acbb48b14cd6c9bd4f
- **9.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 286b6d00de284c3b8e533c1c73576a08
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp", "a"]}, {"buttons": [], "duration_ms": 0, "; visual=unclear; refs: d5a1027fadfb4aebac24b4e343c97da8
- **9.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1cee99dd0f344aea8911e1b6c132aac2
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2b35c030cea44b7bb713c66741e6e2d1
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49bd5995f50f47a1829f23890e244102
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp", "d"]}, {"buttons": [], "duration_ms": 0, "; visual=unclear; refs: 00f4867d7f1c46f4afbfc1efdca50fdb
- **9.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b955a9ebb28c4fdead0e197c1b41b0cc
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7b1db34da3e949bdabb6e73f4fdf3013
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc9f8f1518be4e43967c548fd4e5296d
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a", "s"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: f435f1431cb5492ca16271ce54e49b4d
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b3830f1abc34058a3cf6f52f576158f
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b52abaa65dc84394b7f1ff11c61c87e8
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec8796266b354f599710d613bbc67e19
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a", "w"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: 1a0e4231c96f4a3a808f2947a954227a
- **10.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0bf476eb3ab4c2ab617e7170fbc6e94
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3419adbcec148c59825141adb65e9db
- **10.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca20503726fb433387cc832b03396778
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d", "s"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: 49e11bb3532849f78f66871243be4215
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 13e7b4a69113444d9b76e5dcb623c3b2
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c11ed36e08244e58c293f94bd7399bd
- **11.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8bee6ec40ac6467d9919a2f75b645da5
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d", "w"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: fc1a2c7a3d7b4cca858827f526e9aa77
- **11.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 06e03a5d0bc3438295d68c842962c079
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 252dd31752f4422cb2d30c37cf738949
- **11.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc4d4b07977f482c9e19e2d2f4a2cce1
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:228; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 200, "y2": 200}, "tool": "drag"}; visual=unclear; refs: a1b11ae0fee046b7b93c9b272d696966
- **11.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 200}; refs: cb793afcb8184d3083f19cbbb38a6c6f
- **11.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: c090c3a7eed34f089d462c7d676c4c3f
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:232; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 12.8s; refs: 593c13958e7445cebf16b02cae98159c, 2c15498aef4b4678a2072d4ba6a45831, 0f603d7851a74da8a18e592ec18c4904, +4 trace refs
- **11.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 18f15d505e8e4b58bb7b6625fb461741
- **13.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:260; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 400, "y2": 400}, "tool": "drag"}; visual=unclear; refs: 60acebb8e360406cb50986b1f04cc475
- **13.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 400}; refs: 28ab025626784c709aa1bce6aae95356
- **13.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 51615d39368c417d8bad111c8d5f2f00
- **13.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:264; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 14.4s; refs: 7a462023ea8c4f40a69f8221a0a1af82, bd3390004fe3456d8f742a19b6fee680, b7694cb6fba849eab4d6811284ef022b, +4 trace refs
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0aeb37e0bf074f0781127cc87156cd09
- **14.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:292; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 600, "y2": 600}, "tool": "drag"}; visual=unclear; refs: 3182f6e5c11740a9817fc6d3919fb978
- **14.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 600}; refs: 42bfec03bcc14157b53ca5f21683561f
- **14.80s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 03a7b9220e3a4deaa43413b9d3a36aeb
- **16.80s | G4** Action execution cancelled; refs: 0a90d6b61ac84913886b16388e9eec72
- **17.20s | G4** Action execution cancelled; refs: a724eac43f6342d1aa65d13d579dbe18
- **17.60s | G4** Action execution cancelled; refs: 99c7cebed9304d7b9ad9fd2e1d1b9ead
- **18.00s | G4** Action execution cancelled; refs: b33aa2a2dcba4a9eba1b49ce6168d91d
- **18.40s | G4** Action execution cancelled; refs: 73d9a5a8120948049029f53c2a676d85
- **18.80s | G4** Action execution cancelled; refs: d658695e6110481cb2f8b443523579ae
- **19.20s | G4** Action execution cancelled; refs: 3154afadc6a94b0998d232246b8f6f02
- **19.60s | G4** Action execution cancelled; refs: dc799ba80fb543a6b832ad7c95050f92
- **20.00s | G4** Action execution cancelled; refs: 76d3a598d79a4c53bb902a14e66084ed
- **20.40s | G4** Action execution cancelled; refs: 1078d1753d874c0bb11fe5e61987422e
- **20.80s | G4** Action execution cancelled; refs: 77ea93cf6fe8489cabc89948627c8524
- **21.20s | G4** Action execution cancelled; refs: a43586c5ddc24af9a9b4f48707360493
- **21.60s | G4** Action execution cancelled; refs: c1c5a0a9b53f46a4940044f543256cbb
- **22.00s | G4** Action execution cancelled; refs: 442dcf0716334a0e9e4f3e00129db511
- **22.40s | G4** Action execution cancelled; refs: 40c993d94f7743d5b013cd753f23e1f7
- **22.80s | G4** Action execution cancelled; refs: 4eb735421ed9454e96b40bc7d12dae51
- **23.20s | G4** Action execution cancelled; refs: 1a5ab1e298f4401a9935de725774b8e9
- **23.60s | G4** Action execution cancelled; refs: 81f4a685d5ab4a9e865dde517bd98816
- **24.00s | G4** Action execution cancelled; refs: de656ee83ce04170be9755a0aa79bd92
- **24.40s | G4** Action execution cancelled; refs: e7bd9c87408b471784150253d7a48062
- **24.80s | G4** Action execution cancelled; refs: 27f21618bc7349c09ef8f9d64eb82d2c
- **25.20s | G4** Action execution cancelled; refs: 3778c5d91c504e8eb5e7ae393449a4e3
- **25.60s | G4** Action execution cancelled; refs: 2b0fa86e4e2c4220b6a5a34f7567b870
- **26.00s | G4** Action execution cancelled; refs: 8d6ed17211e44372b516ce60d88dbefd
- **26.40s | G4** Action execution cancelled; refs: 354cca4aee454d71a9669333ead2bd0b
- **26.80s | G4** Action execution cancelled; refs: 0c722857963849bd8ead8960f21556dc
- **27.20s | G4** Action execution cancelled; refs: b09bcbfcd7d242c18c57543471c5e67d
- **27.60s | G4** Action execution cancelled; refs: e81706e405e440208cf080a17712400d
- **28.00s | G4** Action execution cancelled; refs: 8046643be28a4f4cb876301669cc1926
- **28.40s | G4** Action execution cancelled; refs: 700945f7fb5f4fda99fa8e0f5c57b7df
- **28.80s | G4** Action execution cancelled; refs: 86438e8dfaad49f1bebfce345d524556
- **29.20s | G4** Action execution cancelled; refs: e19c01a3f8d149c9bd4a6c06c0a268c0
- **29.60s | G4** Action execution cancelled; refs: d85b107c16fa47499c5ca491841c8f0f
- **30.52s | G4** Inputs released during interruption; refs: 09ac0c516e4c4a63a57c0371fc4ae945

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 2; Not applicable: 6; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `unavailable`; classification duration: `30.316s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `20s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `49.682s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|

Codex reported 0 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


