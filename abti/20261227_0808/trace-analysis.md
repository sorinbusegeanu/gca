# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: FAIL
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Benchmark configuration does not match the declared profile or its duration is invalid.
Value: `{"count": 1, "samples": [{"actual": "qwen4-35b-a3b-compact", "expected": "gpt-6-luna", "field": "model"}]}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261227_0808_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V3.7.6-GCA-Starter"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V3.3.121-GCA-Starter"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 4790, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 362, "http_requests": 1, "model_calls": 1, "prompt_tokens": 2298}, "bytes_written": 2165513, "dropped": 0, "dropped_essential": 0, "events": 4488, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00010225200094282627, "instrumentation_overhead_s": 0.17223797808401287, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 3, "saturation": 0, "serialization_s": 0.1109094307757914, "total_instrumentation_overhead_s": 0.17223797808401287, "trace_bytes": 2165513, "trace_writer": {"bytes_written": 2165513, "dropped": 0, "dropped_essential": 0, "events": 4488, "flush_complete": true, "flush_duration_s": 0.00010225200094282627, "instrumentation_overhead_s": 0.17223797808401287, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 3, "saturation": 0, "serialization_s": 0.1109094307757914, "total_instrumentation_overhead_s": 0.17223797808401287, "trace_bytes": 2165513, "write_errors": 0, "writer_busy_s": 0.37355464161373675, "writer_terminated": true, "written": 4488}, "write_errors": 0, "writer_busy_s": 0.37355464161373675, "writer_terminated": true, "written": 4488}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1499, "mean_s": 0.083925, "p95_s": 0.1272, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1, "mean_s": 0.04296875209547579, "p95_s": 0.04296875209547579, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1499, "mean_s": 0.105905, "p95_s": 0.1572, "threshold_s": 2.0}`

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
Observed: 1 inference request(s) have explicit pending states and no terminal response yet.
Value: `{"actual_timeouts": 0, "completed_requests": 0, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 1, "post_episode_parse_failures": 0, "submitted_requests": 1, "successful_responses": 0, "valid_empty_actions": 0, "valid_empty_requests": 0}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 1, "samples": [{"episode_id": "20261227_0808_r01_01_blarglike_blarglike", "expected": "response or inference terminal", "id": "ba204ea15e7a4adfabc465b2e3b1c42b"}]}, "proposals": 0, "requests": 1, "responses": 0, "unmatched": 1}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e477f5bdb1e440e386ba924f502cb5ac` at `2.6s`.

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
Value: `{"blarglike": {"decision_count": 1, "lifecycle_owner_samples": 1, "lifecycle_samples": 1, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 0, "completed_execution_ids": {"count": 0, "samples": []}, "completed_programs": 0, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 1, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 1, "effective_actions": 0, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 1, "samples": ["31a823b91c8a4795abae311ff1baf74a"]}, "physical_inputs": 1, "selected_action_decisions": 1, "selected_decisions": 1, "selected_execution_ids": {"count": 1, "samples": ["31a823b91c8a4795abae311ff1baf74a"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

### R-13 — Action persistence and cancellation: INSUFFICIENT_EVIDENCE
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: No terminal action execution evidence was available.
Value: `{"cancelled_fraction": null, "execution_states": {"started": 1}, "terminal_executions": 0}`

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
Value: `{"episodes": {"20261227_0808_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 1 | 0.135 | 0.04296875209547579 / 0.04296875209547579 | 0 / 1 | 1 / 0 | 0 | 0 | 1 / 0 | 1 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 1 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 1 | 0.135 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 1 (100.0%) |

Physical execution owners (from confirmed action feedback): {"gcastarter_cpu": 1}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1 | 0.04296875209547579 / 0.04296875209547579 | 0 / 1 | 1 / 0 | 1 / 0 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 1 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/1 | 0.0% | no attributable action-effect or objective-progress evidence (1) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/1 | 0.0% | no accepted, applicable guidance influence record (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 1 | 0 / 0 | 1 | 0 | 0.0 | 0 |
| 30.0–60.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 60.0–90.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 90.0–120.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 120.0–150.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 150.0–180.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 180.0–210.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 210.0–240.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 240.0–270.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 270.0–300.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 330.0–360.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 360.0–390.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 390.0–420.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 420.0–445.53760908311233 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `ab1c3f219cae4cc2bf6f9466b2e490fa` |
| 1.2 | 0 | 0 | 0.0 | 0 | `547c4bba6d5d47d899460898566c8dcf` |
| 2.2 | 0 | 0 | 0.0 | 0 | `a37f6d1d70cb4d02a072a18ec3218bba` |
| 3.2 | 0 | 0 | 0.0 | 0 | `e894b66870df44e1bb3355bf0d7377a5` |
| 4.2 | 0 | 0 | 0.0 | 0 | `eabb0f09ba7f461b8c331320b1a45b9b` |
| 5.2 | 0 | 0 | 0.0 | 0 | `bfaefa24222b41f4993c3315dfca546f` |
| 6.2 | 0 | 0 | 0.0 | 0 | `508d8b815eea4dba8f8fe96b2821c890` |
| 7.2 | 0 | 0 | 0.0 | 0 | `2ecb9d694dc2499391651a5e00935f64` |
| 8.2 | 0 | 0 | 0.0 | 0 | `b202f90b9092420693cb2a19b57d99d2` |
| 9.2 | 0 | 0 | 0.0 | 0 | `5eeab3a897724b468575738b17c73998` |
| 10.2 | 0 | 0 | 0.0 | 0 | `d1d70a87a05948fcaa6cd25c01a210fc` |
| 11.2 | 0 | 0 | 0.0 | 0 | `617ac34bff964085be6d5b8c2bf8f93d` |
| 12.2 | 0 | 0 | 0.0 | 0 | `8b5574401bcb45f399d43ad96c51d9c4` |
| 13.2 | 0 | 0 | 0.0 | 0 | `b9644ade46eb4e6994e403ce07dada61` |
| 14.2 | 0 | 0 | 0.0 | 0 | `00b0ae0fa9614a6ebd58837eb91f08dd` |
| 15.2 | 0 | 0 | 0.0 | 0 | `28a9cbd940a74f27a60bee4d8d5c210c` |
| 16.2 | 0 | 0 | 0.0 | 0 | `f6fc7d2dfb314176a7ee5a5ff4b4b6f0` |
| 17.2 | 0 | 0 | 0.0 | 0 | `56af2d3604e446fb84252f4100fd9d6e` |
| 18.2 | 0 | 0 | 0.0 | 0 | `fc14a2d2bd1145dca26c8843515944a6` |
| 19.2 | 0 | 0 | 0.0 | 0 | `8063e1c93072440db5685df31fe2d9a4` |
| 20.2 | 0 | 0 | 0.0 | 0 | `b807b6b5e29a4fb2a02934df5a5a8497` |
| 21.2 | 0 | 0 | 0.0 | 0 | `b39645b4e1094473bb80b1c53238256a` |
| 22.2 | 0 | 0 | 0.0 | 0 | `d6ac48a406614ce1a633dcb6dcae81f8` |
| 23.2 | 0 | 0 | 0.0 | 0 | `3bdffc7a7a2b48a6831364c9411ea7aa` |
| 24.2 | 0 | 0 | 0.0 | 0 | `c82282845f824064b9d2280b6d717550` |
| 25.2 | 0 | 0 | 0.0 | 0 | `b8f4ee3bbe8441bfbfba2fb86b1aa466` |
| 26.2 | 0 | 0 | 0.0 | 0 | `9f03bc4b230c4f8b848418245c53c290` |
| 27.2 | 0 | 0 | 0.0 | 0 | `d7e7af1b32eb4bda9a253320292b2023` |
| 28.2 | 0 | 0 | 0.0 | 0 | `231fb3dbf973442c90de0fc3f946fd77` |
| 29.2 | 0 | 0 | 0.0 | 0 | `fc129ff4d8ab439382d84998fdce30a8` |
| 30.2 | 0 | 0 | 0.0 | 0 | `288852d8e4dc47ce8c1601accb1f0aa4` |
| 31.2 | 0 | 0 | 0.0 | 0 | `b6bf666a6b754a0d9996a794c2af2ba5` |
| 32.2 | 0 | 0 | 0.0 | 0 | `4c7b70dc68d74e1b94fc345a6ddd0c7c` |
| 33.2 | 0 | 0 | 0.0 | 0 | `8cbe9c9f5713417695ffd05338eccec2` |
| 34.2 | 0 | 0 | 0.0 | 0 | `09bbf2fccda84ce8888111cd94b3ba18` |
| 35.2 | 0 | 0 | 0.0 | 0 | `9d0aacadebe94a0b8eaefed610313b98` |
| 36.2 | 0 | 0 | 0.0 | 0 | `f1310f44ed5546fcb7b790f63b6548fc` |
| 37.2 | 0 | 0 | 0.0 | 0 | `c3d58f3032f646f18ef302287e0901bb` |
| 38.2 | 0 | 0 | 0.0 | 0 | `adda42bf7cdc4e53bb211531ca547153` |
| 39.2 | 0 | 0 | 0.0 | 0 | `fd03436ff83f4499bc0de0a52b8f0f70` |
| 40.2 | 0 | 0 | 0.0 | 0 | `399da76086d445ec91460d916757ae49` |
| 41.2 | 0 | 0 | 0.0 | 0 | `855d2c0585064adf90559dd21640960e` |
| 42.2 | 0 | 0 | 0.0 | 0 | `2145e6d410fd441a8cd5e04f55b2ef49` |
| 43.2 | 0 | 0 | 0.0 | 0 | `a8d6c1d59a784adc9e70810f989f4f20` |
| 44.2 | 0 | 0 | 0.0 | 0 | `3544806327a04b94b57ed18085ef4235` |
| 45.2 | 0 | 0 | 0.0 | 0 | `95391747a8394c0db8033445e95de1a7` |
| 46.2 | 0 | 0 | 0.0 | 0 | `fa54ac625a044948b9398a0d96e42dfb` |
| 47.2 | 0 | 0 | 0.0 | 0 | `3832dc9293b64370818bba2ab8f2134e` |
| 48.2 | 0 | 0 | 0.0 | 0 | `3ce5d4ef92404980b0fb8d2e8b0181f4` |
| 49.2 | 0 | 0 | 0.0 | 0 | `9fd3fe8c3d5848439839a97dde3cac5b` |
| 50.2 | 0 | 0 | 0.0 | 0 | `7f8576a399d04c1c9c17f194aba02ad7` |
| 51.2 | 0 | 0 | 0.0 | 0 | `5fc9b77e952e47919e1ea169001151f0` |
| 52.2 | 0 | 0 | 0.0 | 0 | `3d4c6c0ec4674a43989d8db35101a8d7` |
| 53.2 | 0 | 0 | 0.0 | 0 | `97fcc45adfbe43479db15e231fc3eec0` |
| 54.2 | 0 | 0 | 0.0 | 0 | `6e41dabb2bb444e9a44ade728024865e` |
| 55.2 | 0 | 0 | 0.0 | 0 | `a141c4422b69454db539dfd6ee63e4d5` |
| 56.2 | 0 | 0 | 0.0 | 0 | `7e42b6493fef442c92ebbc1d9876b0c2` |
| 57.2 | 0 | 0 | 0.0 | 0 | `973ccc502ef649eb811a4251766fb966` |
| 58.2 | 0 | 0 | 0.0 | 0 | `ec837606c3df43fb84611105000ca587` |
| 59.2 | 0 | 0 | 0.0 | 0 | `420ec2918bca49b19702ee2b06aa204a` |
| 60.2 | 0 | 0 | 0.0 | 0 | `b470783997e24b3487bbe76849e663bf` |
| 61.2 | 0 | 0 | 0.0 | 0 | `c71e0726f74b43d2bc0964d94196c2b6` |
| 62.2 | 0 | 0 | 0.0 | 0 | `8cbbe06cc59b4e7ebad01e328660ed57` |
| 63.2 | 0 | 0 | 0.0 | 0 | `752a7e18542d4a43b29d8c7a7d8dd30e` |
| 64.2 | 0 | 0 | 0.0 | 0 | `0fbba9ead90041309ade8185e5340393` |
| 65.2 | 0 | 0 | 0.0 | 0 | `9f819b97677644d98c3dca7a99efa88b` |
| 66.2 | 0 | 0 | 0.0 | 0 | `1252f123258a4421ba6765ed64a9a380` |
| 67.2 | 0 | 0 | 0.0 | 0 | `963f09a00649463d980971cf44a789d4` |
| 68.2 | 0 | 0 | 0.0 | 0 | `27d9c1b8e3dc459c8fabce3cc4763e64` |
| 69.2 | 0 | 0 | 0.0 | 0 | `6989871a26a84ee695f8e1983b970dd4` |
| 70.2 | 0 | 0 | 0.0 | 0 | `b3219f7959944b8584062934eb61c65c` |
| 71.2 | 0 | 0 | 0.0 | 0 | `8c126f0874ba45fb9c1327cfe6e36f50` |
| 72.2 | 0 | 0 | 0.0 | 0 | `b2e8e461cba9453fadab863e22b02d0c` |
| 73.2 | 0 | 0 | 0.0 | 0 | `4dbe09e5b0e84bd39a68fdd9a2d74331` |
| 74.2 | 0 | 0 | 0.0 | 0 | `1e412383dc89400586e69f2dfbb3b606` |
| 75.2 | 0 | 0 | 0.0 | 0 | `b69be2bec132403a8b5b5b70d295c0e6` |
| 76.2 | 0 | 0 | 0.0 | 0 | `a49f87260aa64f25b3f48e898a95dc52` |
| 77.2 | 0 | 0 | 0.0 | 0 | `4d5976324abb45c7a219a128beba32c3` |
| 78.2 | 0 | 0 | 0.0 | 0 | `db299a269d6342ddacff5a9f89607b34` |
| 79.2 | 0 | 0 | 0.0 | 0 | `c34c69e00ad046fabdcfd4c9bcbe42d4` |
| 80.2 | 0 | 0 | 0.0 | 0 | `bc8629ce7e1e4e95912f549674627a65` |
| 81.2 | 0 | 0 | 0.0 | 0 | `fb2694f2be694df0b37758cffacb894b` |
| 82.2 | 0 | 0 | 0.0 | 0 | `f18c546fe5d64f23a3a18182e8a84694` |
| 83.2 | 0 | 0 | 0.0 | 0 | `7e8f47bce96d4f9abe622217f3ca22b7` |
| 84.2 | 0 | 0 | 0.0 | 0 | `ca2cf2a0c3ec428986c01c667da4daf7` |
| 85.2 | 0 | 0 | 0.0 | 0 | `b47b1c82c6de4b5cae89c5c680bf826e` |
| 86.2 | 0 | 0 | 0.0 | 0 | `e71b6138c16044ff937670fe83e862d1` |
| 87.2 | 0 | 0 | 0.0 | 0 | `7e0244f6185548e183dd7fc2c7b95f15` |
| 88.2 | 0 | 0 | 0.0 | 0 | `fb077eb1ff9e4b5ab0d43b9a9cbed9f1` |
| 89.2 | 0 | 0 | 0.0 | 0 | `213d02e1d6e2408195b200c31d0959a9` |
| 90.2 | 0 | 0 | 0.0 | 0 | `cfa46e7b532f497c82cb0ed327e4a6d9` |
| 91.2 | 0 | 0 | 0.0 | 0 | `1bb67ea04b334a0db3e90b160970ac7f` |
| 92.2 | 0 | 0 | 0.0 | 0 | `11e6d2b9986e406a9666c4119dfdcc5f` |
| 93.2 | 0 | 0 | 0.0 | 0 | `6993583eb76e4483981997f8aa2af594` |
| 94.2 | 0 | 0 | 0.0 | 0 | `b7d727b402454bc084e2985d2abc52ba` |
| 95.2 | 0 | 0 | 0.0 | 0 | `551003314eda4420aeb18d85c44dfd62` |
| 96.2 | 0 | 0 | 0.0 | 0 | `685a9248fe2346ec9d71fcaf7fdcc0ac` |
| 97.2 | 0 | 0 | 0.0 | 0 | `8d4f8df6a98741b7bbbe17fe87768d19` |
| 98.2 | 0 | 0 | 0.0 | 0 | `5e2d81521e524d9eb687036053300a27` |
| 99.2 | 0 | 0 | 0.0 | 0 | `9a184d28ccee46059077ccd7883d544d` |
| 100.2 | 0 | 0 | 0.0 | 0 | `c2748fdcc13c4d28823cf016669242de` |
| 101.2 | 0 | 0 | 0.0 | 0 | `4802097691af4649b095959f28e7c832` |
| 102.2 | 0 | 0 | 0.0 | 0 | `5c5b968233414604976c17dadf2243da` |
| 103.2 | 0 | 0 | 0.0 | 0 | `6089aad3d8bf438b8d421e63166f16a8` |
| 104.2 | 0 | 0 | 0.0 | 0 | `4f8f60c4e3bf49b39760137ecde136d6` |
| 105.2 | 0 | 0 | 0.0 | 0 | `ef2860e0f5cc4ce6be8adafa6ae08e51` |
| 106.2 | 0 | 0 | 0.0 | 0 | `a0546f5cfb9846a99b34cd887ef4014f` |
| 107.2 | 0 | 0 | 0.0 | 0 | `1feaa05c8e1945738e687b4c87ea202f` |
| 108.2 | 0 | 0 | 0.0 | 0 | `1beb21672ab64e0d9617a8535ddfc18b` |
| 109.2 | 0 | 0 | 0.0 | 0 | `970ff769c19949a5930c893beec61c09` |
| 110.2 | 0 | 0 | 0.0 | 0 | `28e6392de4fd430bb89b0e8ad7e46bff` |
| 111.2 | 0 | 0 | 0.0 | 0 | `95f337b910624d9691b0e860117e4e00` |
| 112.2 | 0 | 0 | 0.0 | 0 | `0cd00e1ffed847258123ab0b71211c4a` |
| 113.2 | 0 | 0 | 0.0 | 0 | `5198239d7ce3468288e48129de78cac3` |
| 114.2 | 0 | 0 | 0.0 | 0 | `4c56c35afadb4f2f846416bb1558b6e4` |
| 115.2 | 0 | 0 | 0.0 | 0 | `7a5f2e25ea7c49c4a9a6790388ece766` |
| 116.2 | 0 | 0 | 0.0 | 0 | `670e42b2df7d43c4880bd27935082a13` |
| 117.2 | 0 | 0 | 0.0 | 0 | `e90823a18be348279d569e1aec213bbd` |
| 118.2 | 0 | 0 | 0.0 | 0 | `f2ea1f1a78d6475eb6689e38a7bd5e45` |
| 119.2 | 0 | 0 | 0.0 | 0 | `b3ee8c1fe7b149d09f1942116c367b6f` |
| 120.2 | 0 | 0 | 0.0 | 0 | `bae777ae28d34f4bbd1210d6f978d7ee` |
| 121.2 | 0 | 0 | 0.0 | 0 | `3d3ff4db6754419c9878f6ba70a6e33a` |
| 122.2 | 0 | 0 | 0.0 | 0 | `0bcd7a32289c49cfa1e154edbe0d6c4b` |
| 123.2 | 0 | 0 | 0.0 | 0 | `136ee1310c6042f2ba6510de1474c3d5` |
| 124.2 | 0 | 0 | 0.0 | 0 | `cdf13e75e1c646a2a8bf64f548874b64` |
| 125.2 | 0 | 0 | 0.0 | 0 | `c969f98bae534fcebb13ccf36afac57b` |
| 126.2 | 0 | 0 | 0.0 | 0 | `a6229bdf1ce241f28533e635cc51aa57` |
| 127.2 | 0 | 0 | 0.0 | 0 | `88dc8f8f090f41ecadf5ca2d487d22e9` |
| 128.2 | 0 | 0 | 0.0 | 0 | `9cdcbe739dcc47ea825eba87b9451dbc` |
| 129.2 | 0 | 0 | 0.0 | 0 | `3e259fc1693e4be1b7e4abfc678f2a74` |
| 130.2 | 0 | 0 | 0.0 | 0 | `3fc7d8f3370b40b991e6096f921229a5` |
| 131.2 | 0 | 0 | 0.0 | 0 | `69e7263511d442c68d55460c38aab979` |
| 132.2 | 0 | 0 | 0.0 | 0 | `27e65fb9279249c2b8c4f86ffccd3097` |
| 133.2 | 0 | 0 | 0.0 | 0 | `3b4f4743594e45d1af29b607e174b83c` |
| 134.2 | 0 | 0 | 0.0 | 0 | `bc508f290d724bbd8505e1f075c0147f` |
| 135.2 | 0 | 0 | 0.0 | 0 | `0f0f9debe6274d019ac668d5df313517` |
| 136.2 | 0 | 0 | 0.0 | 0 | `8886d90432de44e990932a30f08c8d86` |
| 137.2 | 0 | 0 | 0.0 | 0 | `7bedb224854c40a58421dac9b9bc57f5` |
| 138.2 | 0 | 0 | 0.0 | 0 | `5c9d98abf2e842ec9352e3264a985a7f` |
| 139.2 | 0 | 0 | 0.0 | 0 | `af263e2b9b954ba8a3d65c9b4320f57c` |
| 140.2 | 0 | 0 | 0.0 | 0 | `36432d7fd6fb483aa67de21edc8139a9` |
| 141.2 | 0 | 0 | 0.0 | 0 | `9c92f11cddca45b9a1fb405e31b2e516` |
| 142.2 | 0 | 0 | 0.0 | 0 | `db10f3e3ef5a46f98ec9da58fd5a5085` |
| 143.2 | 0 | 0 | 0.0 | 0 | `9b7bc5d9b0a34d36be14b2819a3359ae` |
| 144.2 | 0 | 0 | 0.0 | 0 | `231640478a56443ea8a405ff87f31846` |
| 145.2 | 0 | 0 | 0.0 | 0 | `9af76c33f3454565852b294fbcdc82f8` |
| 146.2 | 0 | 0 | 0.0 | 0 | `2162e33f67cf414cb4ef7281b2c4dbb6` |
| 147.2 | 0 | 0 | 0.0 | 0 | `f42c8bc08d204facaeeb0efd197f6448` |
| 148.2 | 0 | 0 | 0.0 | 0 | `0cf3855726b449fdbf237c0bea970f42` |
| 149.2 | 0 | 0 | 0.0 | 0 | `dc8d17e6ce9e48e9b3e973bad7f70dd9` |
| 150.2 | 0 | 0 | 0.0 | 0 | `46e6cfacc1f34b98bfedb42434e5e9a7` |
| 151.2 | 0 | 0 | 0.0 | 0 | `1a07defb90774c9ea108fbfce0bb44f9` |
| 152.2 | 0 | 0 | 0.0 | 0 | `468947e3d8a7441283b8423d93c59a18` |
| 153.2 | 0 | 0 | 0.0 | 0 | `67c5c49254b84d24af1e7216a9b5d853` |
| 154.2 | 0 | 0 | 0.0 | 0 | `2ed2b4d482ab4f7e8538835f7e456e6b` |
| 155.2 | 0 | 0 | 0.0 | 0 | `96e5f9ae4b8447ec8173c0e021220957` |
| 156.2 | 0 | 0 | 0.0 | 0 | `8a4ab8d135fa42a59efd3d21b248901b` |
| 157.2 | 0 | 0 | 0.0 | 0 | `b065d453758c48d68805853690176cd8` |
| 158.2 | 0 | 0 | 0.0 | 0 | `d6cd3a9a88ec4abbad6f34b383b0a344` |
| 159.2 | 0 | 0 | 0.0 | 0 | `16fa7ef91a6d44ce9c96aaff23cfb949` |
| 160.2 | 0 | 0 | 0.0 | 0 | `458a1512097c4eba83ac698adf459991` |
| 161.2 | 0 | 0 | 0.0 | 0 | `f7f6cab22c5a45d68e07f82052ecfde7` |
| 162.2 | 0 | 0 | 0.0 | 0 | `aee80f5a85fe4d149a4b6abe72a41e35` |
| 163.2 | 0 | 0 | 0.0 | 0 | `3848af51213d4bdfbc8ee6152e91e74a` |
| 164.2 | 0 | 0 | 0.0 | 0 | `50575359ec794fbab5c02ab491e97dd2` |
| 165.2 | 0 | 0 | 0.0 | 0 | `205af0f6691a46e0bfe2bcb94ef6345a` |
| 166.2 | 0 | 0 | 0.0 | 0 | `4275bce2fd184659b37276a422827cc3` |
| 167.2 | 0 | 0 | 0.0 | 0 | `2bab4910c6f44409a20cb4d330d4576f` |
| 168.2 | 0 | 0 | 0.0 | 0 | `b9b1a0eb7a1949e682e46bae8cc711c8` |
| 169.2 | 0 | 0 | 0.0 | 0 | `844ff191a1124651b2c9f1e6bc855ade` |
| 170.2 | 0 | 0 | 0.0 | 0 | `dc8639d054d6454896e5dc4089c2bdba` |
| 171.2 | 0 | 0 | 0.0 | 0 | `0c254619e1224abc88e349484d45cf51` |
| 172.2 | 0 | 0 | 0.0 | 0 | `af2d07dea2da4f80b263e739a91d9836` |
| 173.2 | 0 | 0 | 0.0 | 0 | `4fdeaa2adfe141ceaa8321a50a287ea4` |
| 174.2 | 0 | 0 | 0.0 | 0 | `146e53a750be45438db77dc2e5a55fbe` |
| 175.2 | 0 | 0 | 0.0 | 0 | `9792037056bb430cb3e04670e8cb7ad0` |
| 176.2 | 0 | 0 | 0.0 | 0 | `644caa3642df43cab21cfdc896eb8eb3` |
| 177.2 | 0 | 0 | 0.0 | 0 | `048c629c755c4f018d1827900008a5d7` |
| 178.2 | 0 | 0 | 0.0 | 0 | `fc34694f2b994ae89987887733fcec77` |
| 179.2 | 0 | 0 | 0.0 | 0 | `59e74f2ef1044c498cd5e496b6d03822` |
| 180.2 | 0 | 0 | 0.0 | 0 | `71df4a7ae61f403189f99af53951b94d` |
| 181.2 | 0 | 0 | 0.0 | 0 | `e24ff19ce47c40e19f9c764e36b494ad` |
| 182.2 | 0 | 0 | 0.0 | 0 | `29e5c5381acd4bcc9bf6be8c300a192f` |
| 183.2 | 0 | 0 | 0.0 | 0 | `8566f712b37e4156b6b2b5130f1a9626` |
| 184.2 | 0 | 0 | 0.0 | 0 | `409d8be4bc9d4e92986735704aa729e6` |
| 185.2 | 0 | 0 | 0.0 | 0 | `ca1792dfe42b463eacba0e8817aa76fd` |
| 186.2 | 0 | 0 | 0.0 | 0 | `7a07327d156a429186db4cc65fe9bb10` |
| 187.2 | 0 | 0 | 0.0 | 0 | `58e5bd0028f94365bcf8f8eafceead2f` |
| 188.2 | 0 | 0 | 0.0 | 0 | `9ac7e7f6fc7e4501be68e6bac2452114` |
| 189.2 | 0 | 0 | 0.0 | 0 | `01d6c2ee575d473585873b13434001c6` |
| 190.2 | 0 | 0 | 0.0 | 0 | `3f2fa45bdd0846dea38f05ca5bab81d2` |
| 191.2 | 0 | 0 | 0.0 | 0 | `53697fd7a8f7452d8def33da040c94d2` |
| 192.2 | 0 | 0 | 0.0 | 0 | `a71226626f6749f4aaa1e8251455359e` |
| 193.2 | 0 | 0 | 0.0 | 0 | `81217a18bc98406ab5ef72e0e50bd035` |
| 194.2 | 0 | 0 | 0.0 | 0 | `8c4a3bd6c97c4b0d9d2a2ebcc7163dbb` |
| 195.2 | 0 | 0 | 0.0 | 0 | `2912bdaaa1904a7fb0d9150116f9b5e5` |
| 196.2 | 0 | 0 | 0.0 | 0 | `bb47ebc0033847b3b9fd15e91f804462` |
| 197.2 | 0 | 0 | 0.0 | 0 | `125e7a361b6c4c7ebf300fef59d15fc3` |
| 198.2 | 0 | 0 | 0.0 | 0 | `8e55262a4b934d5882deeeaf8cf1e5cb` |
| 199.2 | 0 | 0 | 0.0 | 0 | `1b84d9d9439c4bc9a72b5d052a67b8da` |
| 200.2 | 0 | 0 | 0.0 | 0 | `91c87a2328ac4389b93b4f872eac2d1c` |
| 201.2 | 0 | 0 | 0.0 | 0 | `7168ce27c5a74e74adb36350160e9706` |
| 202.2 | 0 | 0 | 0.0 | 0 | `7bfed22f2c89442aae4e1df0d51e27e2` |
| 203.2 | 0 | 0 | 0.0 | 0 | `565e72e3df0548a2afee605f720d8628` |
| 204.2 | 0 | 0 | 0.0 | 0 | `3224acf083ac41c5ad7ca085eacf0cf4` |
| 205.2 | 0 | 0 | 0.0 | 0 | `29c186aebd414ad1991b4635cf4a33a2` |
| 206.2 | 0 | 0 | 0.0 | 0 | `2f2041d90bef4e668855000de09bcbed` |
| 207.2 | 0 | 0 | 0.0 | 0 | `c9ac1983bf4145ca80d93c20f8c1d3ef` |
| 208.2 | 0 | 0 | 0.0 | 0 | `d5e4b74c74b5482db7ac8444426155b1` |
| 209.2 | 0 | 0 | 0.0 | 0 | `b21737ccc65f421b862d742389f849b9` |
| 210.2 | 0 | 0 | 0.0 | 0 | `bf8e99bb391e4636880e447e49b29184` |
| 211.2 | 0 | 0 | 0.0 | 0 | `08354cd46d3045bfa077e28f9ca4abd5` |
| 212.2 | 0 | 0 | 0.0 | 0 | `101a99169f6c4d9bb116e5a061dff1e3` |
| 213.2 | 0 | 0 | 0.0 | 0 | `0426e47b947c4ad6b02d7d4adcb7966f` |
| 214.2 | 0 | 0 | 0.0 | 0 | `6cff9b0642ef479b8b902ec9ada0a841` |
| 215.2 | 0 | 0 | 0.0 | 0 | `fd741324ca09491382295a0943118563` |
| 216.2 | 0 | 0 | 0.0 | 0 | `8b106b0c60cc4c618946561cace1e443` |
| 217.2 | 0 | 0 | 0.0 | 0 | `bfc8e72f7dd44ca3a2bd4915332452ac` |
| 218.2 | 0 | 0 | 0.0 | 0 | `8c01dd5b622f462a8044b94f11793c96` |
| 219.2 | 0 | 0 | 0.0 | 0 | `e458fdc2ae914213829666a86a44c891` |
| 220.2 | 0 | 0 | 0.0 | 0 | `c80ad37b2bf14ba7b41304361f101ac1` |
| 221.2 | 0 | 0 | 0.0 | 0 | `97256c21205746c69d66017350e7dd7d` |
| 222.2 | 0 | 0 | 0.0 | 0 | `d8649acc9a04488fa76e33fec689167e` |
| 223.2 | 0 | 0 | 0.0 | 0 | `9e18826d20ab45f182850df4337aedf0` |
| 224.2 | 0 | 0 | 0.0 | 0 | `479f3f7036ef44019cd080e6a936a814` |
| 225.2 | 0 | 0 | 0.0 | 0 | `1da55f9311b644e087a05b6b08fb3bcc` |
| 226.2 | 0 | 0 | 0.0 | 0 | `57c19ff6a67049b5906df18e1b6754db` |
| 227.2 | 0 | 0 | 0.0 | 0 | `5ac97efe5005493d90c56b37675b2397` |
| 228.2 | 0 | 0 | 0.0 | 0 | `2d9fc6222a05401e8ab1b94a5c1aceab` |
| 229.2 | 0 | 0 | 0.0 | 0 | `758d50f45bf34c0b8ccc70bfc18d288c` |
| 230.2 | 0 | 0 | 0.0 | 0 | `90c0fa9b4859472e8b256e40d5794cdf` |
| 231.2 | 0 | 0 | 0.0 | 0 | `89ebdb4474c548828f6554a1e33292fe` |
| 232.2 | 0 | 0 | 0.0 | 0 | `1a35ab5648d94e279bdcb305f7cf4ea5` |
| 233.2 | 0 | 0 | 0.0 | 0 | `74d85a0303f844aab567ee8220180ee4` |
| 234.2 | 0 | 0 | 0.0 | 0 | `3e481a7e23294ded83ac79b42d574ec6` |
| 235.2 | 0 | 0 | 0.0 | 0 | `1233ea0e1f304b12b533fedeae83ce1d` |
| 236.2 | 0 | 0 | 0.0 | 0 | `15f85f22d87547b29eab9579a3fa4f00` |
| 237.2 | 0 | 0 | 0.0 | 0 | `53467f0793634faa8c7b3a60d3e1c7eb` |
| 238.2 | 0 | 0 | 0.0 | 0 | `aa725a4b54c547dd9a5442bdd296687b` |
| 239.2 | 0 | 0 | 0.0 | 0 | `8f3fcb31048a4799a9fd309fb47f41fa` |
| 240.2 | 0 | 0 | 0.0 | 0 | `e3a30fd3432b49f5a1ccdb2341183043` |
| 241.2 | 0 | 0 | 0.0 | 0 | `76c3d83bc752451b9cbc53084267f48e` |
| 242.2 | 0 | 0 | 0.0 | 0 | `97faa57704b0441f9314eb618531706e` |
| 243.2 | 0 | 0 | 0.0 | 0 | `78f7a7abfa0245e29a04f2b162f9e1b1` |
| 244.2 | 0 | 0 | 0.0 | 0 | `b57afea6ccb64b87bd2e884a5a40f604` |
| 245.2 | 0 | 0 | 0.0 | 0 | `99038adf1c04491c80bd028173886268` |
| 246.2 | 0 | 0 | 0.0 | 0 | `5bf21b29ddc148b88f3177da46b6df08` |
| 247.2 | 0 | 0 | 0.0 | 0 | `7e186f1e16064622b47645a0af4baed4` |
| 248.2 | 0 | 0 | 0.0 | 0 | `54d0d830a0844c919d7d234118c4224d` |
| 249.2 | 0 | 0 | 0.0 | 0 | `59bf1b13fb7646d59bb675f17dda0178` |
| 250.2 | 0 | 0 | 0.0 | 0 | `ee872cf8086b4e7a935301259f6bccce` |
| 251.2 | 0 | 0 | 0.0 | 0 | `476a9aed8bf441f794985d798b3f6dbb` |
| 252.2 | 0 | 0 | 0.0 | 0 | `bdbd5d918a3d4a3e9d90fcb11ba655be` |
| 253.2 | 0 | 0 | 0.0 | 0 | `74aff89101ab45c78242acc22c6617e2` |
| 254.2 | 0 | 0 | 0.0 | 0 | `ae36cb1f61954d10a5a37e04872b384f` |
| 255.2 | 0 | 0 | 0.0 | 0 | `175ebc4f4da2424abeca7d4607976791` |
| 256.2 | 0 | 0 | 0.0 | 0 | `5d4bb21e11c742f38dc03574d188e09e` |
| 257.2 | 0 | 0 | 0.0 | 0 | `8daea3b7afe94b7484fc5a3aa1979fdd` |
| 258.2 | 0 | 0 | 0.0 | 0 | `90982fc0c383428090ae69cff1aae948` |
| 259.2 | 0 | 0 | 0.0 | 0 | `ef17878706e54585a23494324dbf21e5` |
| 260.2 | 0 | 0 | 0.0 | 0 | `35f76519ff8942da853fe0fcc9bf0db1` |
| 261.2 | 0 | 0 | 0.0 | 0 | `1ed9ccab2a5f430ea4201ce97ceef98f` |
| 262.2 | 0 | 0 | 0.0 | 0 | `ef9d672e2f6f4a9a924d55124e4fd13c` |
| 263.2 | 0 | 0 | 0.0 | 0 | `2cc6308e15494472b861288071b79fe8` |
| 264.2 | 0 | 0 | 0.0 | 0 | `18e1bb0d93d84d8f9b91407f55c1b8de` |
| 265.2 | 0 | 0 | 0.0 | 0 | `8ee63e0a311f4d46aeae5f7b3d9e673e` |
| 266.2 | 0 | 0 | 0.0 | 0 | `1ea8a7bd3eb24fc7bb8ebdbe2b02fc21` |
| 267.2 | 0 | 0 | 0.0 | 0 | `fbbb69656d7a449d8e9c18b362953a8e` |
| 268.2 | 0 | 0 | 0.0 | 0 | `2e70c4d08e7a43db962b40913b76506f` |
| 269.2 | 0 | 0 | 0.0 | 0 | `58c2eb10aef14eed9619f52f7dad7b0c` |
| 270.2 | 0 | 0 | 0.0 | 0 | `3d7fc753ca744df68f28415bdf1012ca` |
| 271.2 | 0 | 0 | 0.0 | 0 | `4c60e69ce11246589a987beeca8f2d92` |
| 272.2 | 0 | 0 | 0.0 | 0 | `84b7230c144e41c58e7091a6ac6e1a3e` |
| 273.2 | 0 | 0 | 0.0 | 0 | `fc4615d6f378450fbc00fbdb726b7b66` |
| 274.2 | 0 | 0 | 0.0 | 0 | `31ccb1db562e42dca135b595b988a036` |
| 275.2 | 0 | 0 | 0.0 | 0 | `4a37b7109bdc4f05bd48a54915a9416c` |
| 276.2 | 0 | 0 | 0.0 | 0 | `b9efa5f0893e4bf8b79145e819d60016` |
| 277.2 | 0 | 0 | 0.0 | 0 | `e47f32248c28470e9c2805cd883f54e6` |
| 278.2 | 0 | 0 | 0.0 | 0 | `e93cdfadb59b4301aa016ce663a3716f` |
| 279.2 | 0 | 0 | 0.0 | 0 | `fdb15de3dcb142fc9a0ca935c3bdf129` |
| 280.2 | 0 | 0 | 0.0 | 0 | `3b24bd043c3641ab89bbf844363e3bc0` |
| 281.2 | 0 | 0 | 0.0 | 0 | `270cda93e8f847a0a368c171d8205cad` |
| 282.2 | 0 | 0 | 0.0 | 0 | `7b3f371323744e18b18960b02ccbef6d` |
| 283.2 | 0 | 0 | 0.0 | 0 | `9f512415ea984fb1879a5f2755440a42` |
| 284.2 | 0 | 0 | 0.0 | 0 | `53246282619b4a66a4caeddfc82f1792` |
| 285.2 | 0 | 0 | 0.0 | 0 | `fa8e5c8895f346fdb3403c6931815c5b` |
| 286.2 | 0 | 0 | 0.0 | 0 | `a369e5b95a1b421b8dc8119949280b56` |
| 287.2 | 0 | 0 | 0.0 | 0 | `c43564dbd2ca4182b5db19c2d6aa1a63` |
| 288.2 | 0 | 0 | 0.0 | 0 | `a6e0f045828c4059ada4fbbda3dd12de` |
| 289.2 | 0 | 0 | 0.0 | 0 | `e5f6f74d08004f0f9c0c63c0f86ae92b` |
| 290.2 | 0 | 0 | 0.0 | 0 | `1dc53d4306374a5cbcbbf32e092f74df` |
| 291.2 | 0 | 0 | 0.0 | 0 | `8f8e4160f091415795aaa83c1d6031b9` |
| 292.2 | 0 | 0 | 0.0 | 0 | `dd554bb264d74a8b83fefb37d6ab8293` |
| 293.2 | 0 | 0 | 0.0 | 0 | `e64452e5a89c4a43b573f52b09296143` |
| 294.2 | 0 | 0 | 0.0 | 0 | `1ba949b1968a42319b624261799cdc92` |
| 295.2 | 0 | 0 | 0.0 | 0 | `3601f2bb160842ef908c3983928a7bc8` |
| 296.2 | 0 | 0 | 0.0 | 0 | `6a832ab8728c478ab6913f5c2c76a380` |
| 297.2 | 0 | 0 | 0.0 | 0 | `8fe82d2fae3c4850b4af179f606a6c2f` |
| 298.2 | 0 | 0 | 0.0 | 0 | `1800d5946c9644cea57dd08824e3c94c` |
| 299.2 | 0 | 0 | 0.0 | 0 | `a13bdae3e3154ace9ae5fde84b17e810` |
| 300.0 | 0 | 0 | 0.0 | 0 | `3d6cfc9023fe436da228f20d8d42002a` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=1
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** insufficient_outcome_evidence=1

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
| blarglike | 0 | 0 | 0 | 0 | 0 | 1 / 1 | 0 | 0 |

### blarglike evidence details


## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261227_0808_r01_01_blarglike_blarglike

- **2.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=appropriate; refs: 900028b61c714a87b46408967d88369c
- **2.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b93eec12f6cb4a61aa98427ec63b63b0
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f2626253f7042dfa18af002f262accc
- **445.54s | G4** Inputs released during interruption; refs: 9ee983b2c8664474b8a3ee990e4a1640

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 1 | 0 | 1 | 0 | 0 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | ineffective | 0.68 | unresolved | `900028b61c714a87b46408967d88369c` / `gga-1:blarglike:52` | The pre-action frame displays “ASCEND!” over the playfield, which is consistent with an upward input. The post-action frame appears unchanged, so the screenshots support the direction as plausible but do not show a visible effect or prove the control mapping. | event 900028b61c714a87b46408967d88369c, event b4e705692c5b40379eb12804e2c1f793, event a29ae74e94a8421a9526aafa8af769ad, event b93eec12f6cb4a61aa98427ec63b63b0, event 5f2626253f7042dfa18af002f262accc, observation gga-1:blarglike:52, observation gga-1:blarglike:56, data/experiments/V4.0.0-GCA-Starter/20261227_0808/episodes/20261227_0808_r01_01_blarglike_blarglike/screenshots/frame-000000052.jpg, data/experiments/V4.0.0-GCA-Starter/20261227_0808/episodes/20261227_0808_r01_01_blarglike_blarglike/screenshots/frame-000000056.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 13; Missing evidence: 5; Not applicable: 6; Partial: 9; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 1}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `85.347s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `1414.651s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|

Codex reported 1 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.
