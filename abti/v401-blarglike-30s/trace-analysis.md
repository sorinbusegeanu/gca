# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "gcastarter", "benchmark_version": "V4.0.1-GCA-Starter", "duration_override_s": 30.0, "duration_s_per_game": 30.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "qwen4-35b-a3b-compact", "reasoning_effort": "off", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v401-blarglike-30s_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.003329633740288568, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.003329633740288568, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 1, "samples": [{"classification": "historical_context", "compatible": false, "reference": "V3.5.3-GCA-Starter"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 1487, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 5528, "http_requests": 3, "model_calls": 3, "prompt_tokens": 11400}, "bytes_written": 1771729, "dropped": 0, "dropped_essential": 0, "events": 1455, "finalized": true, "flush_complete": true, "flush_duration_s": 8.471892215311527e-05, "instrumentation_overhead_s": 0.07762682461179793, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.03142863558605313, "total_instrumentation_overhead_s": 0.07762682461179793, "trace_bytes": 1771729, "trace_writer": {"bytes_written": 1771729, "dropped": 0, "dropped_essential": 0, "events": 1455, "flush_complete": true, "flush_duration_s": 8.471892215311527e-05, "instrumentation_overhead_s": 0.07762682461179793, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.03142863558605313, "total_instrumentation_overhead_s": 0.07762682461179793, "trace_bytes": 1771729, "write_errors": 0, "writer_busy_s": 0.09974600584246218, "writer_terminated": true, "written": 1455}, "write_errors": 0, "writer_busy_s": 0.09974600584246218, "writer_terminated": true, "written": 1455}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.089664, "p95_s": 0.117, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.04067953730520836, "p95_s": 0.07921729795634747, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.154229, "p95_s": 0.2034, "threshold_s": 2.0}`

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
Value: `{"actual_timeouts": 0, "completed_requests": 2, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 3, "successful_responses": 2, "valid_empty_actions": 0, "valid_empty_requests": 0}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 3, "responses": 3, "unmatched": 0}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 0, "completed_execution_ids": {"count": 0, "samples": []}, "completed_programs": 0, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 149, "cpu_suppressed_by_lifecycle": 149, "dispatched_actions": 148, "effective_actions": 0, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 148, "samples": ["0052c15ca0f44836a540bca08029d33b", "01abb15242814ca09edd9cc8b4ff3aa1", "01ca5bee05db4e9aaaaf2ed75f6358db", "0651750ffab24b6a86316cae394a2b3a", "0652093fd8d348aaa9c480f53cd63677"]}, "physical_inputs": 207, "selected_action_decisions": 149, "selected_decisions": 149, "selected_execution_ids": {"count": 149, "samples": ["0052c15ca0f44836a540bca08029d33b", "01abb15242814ca09edd9cc8b4ff3aa1", "01ca5bee05db4e9aaaaf2ed75f6358db", "0651750ffab24b6a86316cae394a2b3a", "0652093fd8d348aaa9c480f53cd63677"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

### R-13 — Action persistence and cancellation: INSUFFICIENT_EVIDENCE
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: No terminal action execution evidence was available.
Value: `{"cancelled_fraction": null, "execution_states": {"started": 149}, "terminal_executions": 0}`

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
Value: `{"deadline_comparisons": 0, "games": {"blarglike": {"count": 3, "median_s": 13.792682692874223, "p95_s": 15.490612402092665}}, "outliers": 0, "threshold_s": null}`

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
Value: `{"episodes": {"v401-blarglike-30s_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 149 | 186.244 | 0.04067953730520836 / 0.07921729795634747 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 3 | 3.75 | 12.329056612293547 / 15.490612402092665 | 2 / 1 | 0 / 1 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 1 (33.33%) / 2 (66.67%) |

Physical execution owners (from confirmed action feedback): {"gamescaling": 148}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 149 | 0.04067953730520836 / 0.07921729795634747 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 3 | 12.329056612293547 / 15.490612402092665 | 2 / 1 | 0 / 1 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (33.33%) | 2 (66.67%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 1/3 | 33.3% | no accepted, applicable guidance influence record (2) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 149 | 0 / 0 | 207 | 0 | 4.0 | 0 |
| 30.0–48.00165403005667 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `9a4b6a5c45c24b46a7729fd23888be17` |
| 1.2 | 0 | 0 | 0.0 | 0 | `20ded669e04f40c68a38e9a95f687ba1` |
| 2.2 | 1 | 1 | 0.0 | 1 | `13d2e7cf7e58438fa302dd1e36debade` |
| 3.2 | 1 | 1 | 0.0 | 0 | `277a50d8cdc149c18ace909728214d18` |
| 4.2 | 1 | 1 | 0.0 | 0 | `8d04eff52d34428ebe3430d8c7317f94` |
| 5.2 | 1 | 1 | 0.0 | 0 | `725471d6f4f44d059a1df6847bd0bc96` |
| 6.2 | 1 | 1 | 0.0 | 0 | `e5d73bafe4c84abc848176ea6828e199` |
| 7.2 | 1 | 1 | 0.0 | 0 | `9f8527c4a14d40a6a2c04b8c8f75ac6e` |
| 8.2 | 1 | 1 | 0.0 | 0 | `d9fe4a65098f42f4b2a485782c192799` |
| 9.2 | 1 | 1 | 0.0 | 0 | `696338ff778048e29a7395b48d008b8d` |
| 10.2 | 1 | 1 | 0.0 | 0 | `d2e2592da6644907902db648b87904c4` |
| 11.2 | 1 | 1 | 0.0 | 0 | `80c974fab1c9474891f8dad8e45a40a5` |
| 12.2 | 1 | 1 | 0.0 | 0 | `c33d249cdcc64cd88c26a61e5c8f0c54` |
| 13.2 | 1 | 1 | 0.0 | 0 | `a261d135d1f5459ca9535cf16cfe219c` |
| 14.2 | 0 | 1 | 0.0 | -1 | `96aaf602c13043f3a4318e2e4db87887` |
| 15.2 | 1 | 1 | 0.0 | 1 | `b08a86e52d3042bc8cb8fd1f179b88fd` |
| 16.2 | 1 | 1 | 0.0 | 0 | `cfc15fc1af6648f0a758570e3a0b02f5` |
| 17.2 | 1 | 1 | 0.0 | 0 | `c10cc0f327694dba965f469bae685abf` |
| 18.2 | 1 | 1 | 0.0 | 0 | `800b22d34b4d4a62b23e990a275dc7e3` |
| 19.2 | 1 | 1 | 0.0 | 0 | `bc18b4be5e834ba9b8a4a42aa8196cad` |
| 20.2 | 1 | 1 | 0.0 | 0 | `d42d9d0035734b56b83c46bb56f3f04b` |
| 21.2 | 1 | 1 | 0.0 | 0 | `0890da94e51647b8a31f17cfb0590f6e` |
| 22.2 | 1 | 1 | 0.0 | 0 | `6fd2cd51ba83435289a59121f9159c26` |
| 23.2 | 1 | 1 | 0.0 | 0 | `3470616f73524ab0a41639b2a3f3d1a7` |
| 24.2 | 1 | 1 | 0.0 | 0 | `11487abe314947598b337d98bf0d2e90` |
| 25.2 | 1 | 1 | 0.0 | 0 | `cd9cfe4ab03f40feb84ef94fa3c6bd91` |
| 26.2 | 1 | 1 | 0.0 | 0 | `73aa851bc6e4442a803a495e582dd821` |
| 27.2 | 1 | 1 | 0.0 | 0 | `fe6c75a5c267411dba7df6ff5840ffb8` |
| 28.2 | 2 | 2 | 0.0011098779134295228 | 1 | `8e909826878340eda89e7ec90a8ae8f4` |
| 29.2 | 4 | 4 | 0.003329633740288568 | 2 | `b5ba2adb603947de8585f7ae979ff774` |
| 30.0 | 4 | 4 | 0.003329633740288568 | 0 | `d18eaf2e8e434a63b782fba4320b5077` |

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
- **Strategic LLM:** insufficient_outcome_evidence=2, invalid_or_erroneous_recommendation=1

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
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 142 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_returned_unclear=1; not_sampled_within_assessment_budget=141.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v401-blarglike-30s_r01_01_blarglike_blarglike

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e69db145bc934562adb0b7f8cc226917
- **0.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 539c2143ca3d47b4946ce4d7dfdfa88a
- **0.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af251a9c432d4591a9c73d5d1e2e2901
- **0.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:8; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 8cc92a8dcc61403092448540156617e5
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 89b6661dde5f4b3e8a5ff9d783ff9517
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d1e33797a4a448169be84075c916869b
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 9bf0c8bf63af4094b333fd4c04a5145a
- **1.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:24; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: adb9d12747ad4ed7b299d6a43012cb8b
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 47b9d32789c94c38ab625d93d9826741
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:32; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 6c67b9293f6440b0bc866a88198ba2bd
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8b2980f3c7194924be53d5caea296b5b
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:40; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 554108e5cbbb40a1bd3e09abf27434b1
- **2.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9ce7b7ca13b746d9a64a347213dea220
- **2.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:48; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 390eab42f93e438f95b27975aadfaa62
- **2.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4a3866de2b914109b0f8dcd37036720f
- **2.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7385e7b36e2a45398efde8556257c9a3
- **3.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 9e11fbd2253144ebb20a7a3105424a75
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: bfcd7970d70b4c60b8720a5f09bf94e4
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: fb5894d2124f4f5da7190dec50fece59
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: c33b6caade5640c7a3ae181fde17f97c
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c0233326736446a69a3fc1ece4531c7d
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 8afd077346294bd498b5d1b7dff9b003
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4edf62a1e13d41aead5db8dfe233a7ee
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f6a4a2da9eab4dc297720337943eb056
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 112eb025c5da4c3ca75c4a00b2f0e6d9
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1f1fe687a3304954a94e303045702d37
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: c26e2b6ba52046e5aadad32323eccb7e
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 3e92c01d7bab4abd975629cb1a103554
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7fecc19d70254dc3959c2bc79a0dd02f
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: d03e6840e64e4f4193670a61e6475855
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6c6a90a38ec4439f89b36b5225402d1e
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: a3c41b9a7a9d428fbfa6ea170929c74b
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3e3508997d684f49a7d3bea58ab6ee34
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 54cdba7e1662479091cbc271589d57fd
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4996b19601ec4944929539dadbd4c47f
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6005f2d6b4d64a658defd92e9d52b805
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 3934d4a2279d4a5d91111c04a456e094
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 20ec8d8fa58743a98ce90a7871683bc3
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 49ebfa73aabe464e95a923c779eff720
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 2454c40f93d24b79a12ec52e77ec41c7
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 70e300fd068240579dbbc8fe464756da
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 5164a8df1cc044e6b0be8e77a2ef086b
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0990ecaabb274c1b931453fc2ab0b4d2
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: bf66f64695ed475cabdaaf37a1adc782
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6257847ee8d94326bcb76c8fad6e58ac
- **8.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b2d96756239e4cd1a16500e991a41e02
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 039732934bd64e77b92c2d4f3f9030d4
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 2bbf92f1c2d04d9a90950ff2b52dfdcf
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: e817f76a4bb94bb78c27ef22962960e0
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 3e261ff4fb7b4d22a56661744d6e3cd9
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9b135f77a259478cb32ba41a8674c47a
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: ca9791669a76461eb46fab5b6b62e03a
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a33e6607fecc4297895e1a40453cacda
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 1acfb9eb22f84ad891d0550e641d1ed8
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e1f520be48a14196ac7728c507e3a36f
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cc83ef38c3db42ea9a997490b3b43a03
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: bc982b2663cd4476b606e4616d14b117
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: e83214d67d384cd5822e8bf46cfcfe28
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: b0d884ab7e5c4f70a940392a40af134b
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 2c6ea8fb35e14c1ea1fc339e27208527
- **11.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 64fe3105e5a645e7b3f057c8bf8ada81
- **12.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: b5594c311fcc4de5ba261fccd2188591
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7b238b650bc7493694c47d37afcb2fe6
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 7c21f50b5c004b0b9aa1b55f7ae580ef
- **12.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 300c553c11474b9b921893ccd01eff0e
- **12.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ec556a3a2d4846968f400ac1e2e57407
- **13.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 1ef8df39489a4a03b6808acf2b76d35b
- **13.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 816a4a5e380d4b958ddefec3cfad8663
- **13.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 245107de63a840bdb6e9fb89664ad5c6
- **13.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 6e2d73f5b62e4639b31332a48b090388
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 989f48e2badc43fa8ccbda8293e3edac
- **14.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 21922e3c96c846bfa735c5ebb7f0bdf2
- **14.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 40bb826a945f4a359f16a90be766eee1
- **14.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 3890cc8447544bcab9f43b91f103bde1
- **14.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 16df5d3dbc1c4262a0cec55919438502
- **14.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f6973d3042f9449f9d0cb1f9f7567192
- **15.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: c1286824bde44d3887c9ff75df02c29c
- **15.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 6312568b2c8844578a42c33d8341893e
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8a3a4ad1320c4b4abb93142f349796a0
- **15.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 39280a4b662040e59a29bf1b3e4aa1ca
- **15.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0304d73bbae64103ad5a22dc1011015c
- **16.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 2a2d8940e12f4c95af779684275c9745
- **16.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a8f90b538e654c1f843b1d689b0e8b5d
- **16.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 8f5295a97b974d44bdd0aef7eb8d71a9
- **16.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6c041dbd42e74233886b9be2380875bb
- **16.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 009e401963cf4ec08fb5a8e5524659c1
- **17.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 32ccdeb2cdb041258ed6b0fc74ec6653
- **17.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 32c94cc742c044ebae78a36b1204d2d5
- **17.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 647f5b94e1974bd29689fc238422d2f9
- **17.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 7db7149e176d4d61934357665f6f6681
- **17.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1c113ac164ca4b8397353f86b0427a60
- **18.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: c49132a5291b469b8e2d07b9f2fa448d
- **18.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f43334f3723b4cfeab68005820189806
- **18.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 213640e24f2b49f3afd4147e45d2fe0d
- **18.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4e5cbf6985e3480b9948d328b6dca931
- **18.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0a011d04e7e14dbc82db97222febfedd
- **19.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 4d2f6562277049539e86f8cf7965b40e
- **19.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 49374a2f3ef345b0a35a325438fe8753
- **19.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 47e58fecf38b43d08a00d410e4c548cc
- **19.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 2d54ce92e1654cffbef70c53bd16403a
- **19.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7406bac9c1cc402682012cc7d61cf114
- **20.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 4641dc4985d14087af7880b9271659fd
- **20.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6cfe7c87792a4e3fb8c68e50585473b5
- **20.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 15d1c0ed005f495d9db45464e6ec51fd
- **20.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 84661513a89f4e2fba83abd74b1f5efe
- **20.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 991e2104be904b7d858c08f1f288dbf6
- **21.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 7081dd01bf724aa4ad0893fb8d8f7203
- **21.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 3ac5c63ab7374465ab81f713550dbab6
- **21.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 8e753f643e2941799c71a171f6f1280a
- **21.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 79a03056a33641ac867c140dc0159015
- **21.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1794fcc2b8f24512a581d68193896753
- **22.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ef47556a15894632ac26072e20f5356e
- **22.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 08b5fe5bf7b74b5f945055085a40b516
- **22.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: ac5e0d2594b04329b2898178ef119a50
- **22.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 78a4eac80ed64c7c99bec9401caa7a5d
- **22.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 07958861da334b1780b21ae6c039c1d3
- **23.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 921bf503b94f41218a737080be59002c
- **23.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 3ce9fb6a41ed440586385702642e940c
- **23.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3a4e098ee76b4c8a86f42a7824b5db9a
- **23.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2a5d74e7d4bf49198abd599b31586233
- **23.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 20ceb845344445db9f55d9cf038d4400
- **24.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 48cb2c68140d4008b422512bd3f4c3a6
- **24.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3457cce4bef54c9ca92b30d5a1abff1c
- **24.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b9b24e08f5394cd494f9e6712948e77b
- **24.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 2 times through 24.8s; refs: dff07b27d03d4413a1a4f043ec22f8cf, 2dac65dff1c74e238245e69c9638761b
- **25.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 85ad9f9a699b48ceb305f8e063096639
- **25.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 137156d498984c5d88808b562d39ff0d
- **25.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c7dd2b8a47344e8886acb70bcb01997e
- **25.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 2d653e40af7845ce90946c6256ee7fb3
- **25.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 9b650ab315eb4b7cb9f40270dddc0745
- **26.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:520; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 2 times through 26.2s; refs: 802dbfb0f4284551a1b680c0f862c1b9, 804c751073f141e79b1e3f1d1987a1f7
- **26.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:528; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 8607ed49c6954fdbba287be218f0fb5a
- **26.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 265bb5df407c45578bffb05af0289abd
- **26.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 649775cc9c06427cb69480e21a420009
- **27.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 262a5356818c479db5ff5ebf754fae11
- **27.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; repeated 2 times through 27.4s; refs: 6fb23f61c83b45cd92223d259f78eefb, 75c28652be984dacbecd39fba2d805e3
- **27.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: da5d8dd7760a4058a486ea734feee7b0
- **27.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: a2bf44fa058c4322a8057b641407d1bf
- **28.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 2 times through 28.2s; refs: 14303ab0cf1b432393f84c429bc50798, 8eb0c732b0f44746858a498cb3f24aff
- **28.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 830f6741bf4d4a6196e81e75e3d36aae
- **28.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9915403d64d24f96bdbab642d0ae4bae
- **28.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 4d4020c8cd8e4a0e8aac670dad31b584
- **29.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; repeated 2 times through 29.2s; refs: 8f2653076a124d57bc955fc696b6dc9c, 6f40d90ca51c4c5b8da827dbd49b88c2
- **29.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; repeated 3 times through 29.8s; refs: 838a46f4b0ff4bcb9373105cde1239fd, cbd7b95a7c284e96b537614f1796194e, 8b4bdcbaa57a4f4daf7e02a324ae2a30
- **48.00s | G4** Inputs released during interruption; refs: 7eab0be9804844caa36e96e3d6460877

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | strategic_llm | 1 | 0 | 0 | 1 | 0 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | strategic_llm | unclear | erroneous | 0.75 | unresolved | `f6a4a2da9eab4dc297720337943eb056` / `gga-1:blarglike:88` | The supplied action_screenshot_pair has no pre-action or post-action image; missing reason: confirmed_execution_not_linked_to_decision. The action cannot be judged against the actual game state. | f6a4a2da9eab4dc297720337943eb056, c28b1023627c4aa1a00fd6154de3de27, gga-1:blarglike:88 |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 2; Not applicable: 6; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `47.87s`; investigation duration this resume: `220.454s`; cumulative investigation duration: `220.453s`; per-issue limit: `200s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `1312.095s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 80.482 | 200.0 |  |
| V401-01 | incomplete | incomplete | 139.971 | 200.0 |  |

Codex reported 2 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


