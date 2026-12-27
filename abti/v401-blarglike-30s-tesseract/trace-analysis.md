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
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v401-blarglike-30s-tesseract_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 1, "samples": [{"classification": "historical_context", "compatible": false, "reference": "V3.5.3-GCA-Starter"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 1355, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 5084, "http_requests": 3, "model_calls": 3, "prompt_tokens": 6694}, "bytes_written": 1596379, "dropped": 0, "dropped_essential": 0, "events": 1324, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00010117003694176674, "instrumentation_overhead_s": 0.070044104475528, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.030633293790742755, "total_instrumentation_overhead_s": 0.070044104475528, "trace_bytes": 1596379, "trace_writer": {"bytes_written": 1596379, "dropped": 0, "dropped_essential": 0, "events": 1324, "flush_complete": true, "flush_duration_s": 0.00010117003694176674, "instrumentation_overhead_s": 0.070044104475528, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.030633293790742755, "total_instrumentation_overhead_s": 0.070044104475528, "trace_bytes": 1596379, "write_errors": 0, "writer_busy_s": 0.10157454246655107, "writer_terminated": true, "written": 1324}, "write_errors": 0, "writer_busy_s": 0.10157454246655107, "writer_terminated": true, "written": 1324}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 142, "mean_s": 0.087235, "p95_s": 0.1113, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 142, "mean_s": 0.06342241253120116, "p95_s": 0.09126854501664639, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 142, "mean_s": 0.172489, "p95_s": 0.2278, "threshold_s": 2.0}`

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
Value: `{"actual_timeouts": 0, "completed_requests": 1, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 1, "post_episode_parse_failures": 0, "submitted_requests": 3, "successful_responses": 1, "valid_empty_actions": 0, "valid_empty_requests": 0}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 1, "samples": [{"episode_id": "v401-blarglike-30s-tesseract_r01_01_blarglike_blarglike", "expected": "response or inference terminal", "id": "0d65e7538f9648b19f926cf0cce79903"}]}, "proposals": 0, "requests": 3, "responses": 2, "unmatched": 1}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4646dd0c066a443091809409d3f8d5f8` at `26.8s`.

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
Value: `{"blarglike": {"decision_count": 142, "lifecycle_owner_samples": 142, "lifecycle_samples": 142, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 1, "samples": [{"completed_actions": 14, "delta": -12, "effective_actions": 2, "game": "blarglike", "issue": "effective action total differs from traced completed actions"}]}, "blarglike": {"completed_actions": 14, "completed_execution_ids": {"count": 2, "samples": ["405ae3a21e0a46cbb296001aeebfec2e", "8c2534cf23754aea8f6761d4f9fe5d15"]}, "completed_programs": 2, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 128, "cpu_suppressed_by_lifecycle": 128, "dispatched_actions": 127, "effective_actions": 2, "effective_minus_traced_completed": -12, "physical_execution_ids": {"count": 127, "samples": ["02e73e7540a3499f86192c6f7a002808", "053550ce070c4add82b510c1ccfa90cb", "0579a408c06d420c8b5a329887071b29", "0c878cd9b6d745a393762c8ff4d00569", "0f3c7b2544cf47dda3820df4b9b955fc"]}, "physical_inputs": 175, "selected_action_decisions": 128, "selected_decisions": 142, "selected_execution_ids": {"count": 128, "samples": ["02e73e7540a3499f86192c6f7a002808", "053550ce070c4add82b510c1ccfa90cb", "0579a408c06d420c8b5a329887071b29", "0c878cd9b6d745a393762c8ff4d00569", "0f3c7b2544cf47dda3820df4b9b955fc"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 2, "started": 128}, "terminal_executions": 2}`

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
Value: `{"deadline_comparisons": 0, "games": {"blarglike": {"count": 2, "median_s": 16.388838669052348, "p95_s": 25.912786433007568}}, "outliers": 0, "threshold_s": null}`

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
Value: `{"episodes": {"v401-blarglike-30s-tesseract_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 142 | 185.242 | 0.06342241253120116 / 0.09126854501664639 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 3 | 3.914 | 16.388838669052348 / 25.912786433007568 | 1 / 1 | 0 / 1 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 1 (33.33%) / 2 (66.67%) |

Physical execution owners (from confirmed action feedback): {"gamescaling": 127}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 142 | 0.06342241253120116 / 0.09126854501664639 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 3 | 16.388838669052348 / 25.912786433007568 | 1 / 1 | 0 / 1 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (33.33%) | 2 (66.67%) |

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
| 0.0–30.0 | 142 | 0 / 0 | 175 | 0 | 1.0 | 0 |
| 30.0–45.99383208504878 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `4953693eba094862b68b3a8777bfdfee` |
| 1.2 | 0 | 0 | 0.0 | 0 | `4ef325649c40452192d7efe07e07f073` |
| 2.2 | 0 | 0 | 0.0 | 0 | `82911e13120944e0b7bc3bedbb8badd9` |
| 3.2 | 0 | 0 | 0.0 | 0 | `522e9239ef2e4b73bd3a462c453881ce` |
| 4.2 | 1 | 1 | 0.0 | 1 | `56bf2d53e25d46aea7bd8a575360c27f` |
| 5.2 | 1 | 1 | 0.0 | 0 | `1ba2e18345864a4dadd104e84fc5325c` |
| 6.2 | 1 | 1 | 0.0 | 0 | `6dee4a33a08645d69dccb85d123a811f` |
| 7.2 | 1 | 1 | 0.0 | 0 | `39d71e9c897b45da98747cfc7e84dffb` |
| 8.2 | 1 | 1 | 0.0 | 0 | `9b49f595d289411fae6f023b77b10a23` |
| 9.2 | 1 | 1 | 0.0 | 0 | `4e7606d1dfc24da6bcf2ff4354fdf063` |
| 10.2 | 1 | 1 | 0.0 | 0 | `9d0ab13fc8674dd182abb355e6b1fd54` |
| 11.2 | 1 | 1 | 0.0 | 0 | `861a44538e834863ab3d68b9b69ac7bd` |
| 12.2 | 1 | 1 | 0.0 | 0 | `f90f889e20bf452ab57c3a6fa2f678ed` |
| 13.2 | 1 | 1 | 0.0 | 0 | `78796a571aee4008bb41327797845d62` |
| 14.2 | 1 | 1 | 0.0 | 0 | `6ef019fb1c1142d5bf28db9ada9b42ef` |
| 15.2 | 0 | 1 | 0.0 | -1 | `4513bfd5fccc4e3ba739b034a5b9e9a8` |
| 16.2 | 1 | 1 | 0.0 | 1 | `0f0acfab1f49415186c8672790c33661` |
| 17.2 | 1 | 1 | 0.0 | 0 | `018eb45c42244c59974afc86ef76dbe2` |
| 18.2 | 1 | 1 | 0.0 | 0 | `90fc6291fabd486b8595f117c14f0362` |
| 19.6 | 1 | 1 | 0.0 | 0 | `1932c807129d46efb4243f2974c07484` |
| 20.6 | 1 | 1 | 0.0 | 0 | `78b0f55094e44ec194855c997065ab69` |
| 21.8 | 1 | 1 | 0.0 | 0 | `d296431b598c4abbbb242a5625a7ce17` |
| 23.2 | 1 | 1 | 0.0 | 0 | `7cc5d5cd5aad471186b7dbf72e04cf87` |
| 24.2 | 1 | 1 | 0.0 | 0 | `069c0f02455b46ca8ed5df27d6fe1c67` |
| 25.2 | 1 | 1 | 0.0 | 0 | `17887b862aac45c79668055aa254fbaa` |
| 26.2 | 1 | 1 | 0.0 | 0 | `26c2938bddff448db83c021efeb3374e` |
| 27.2 | 1 | 1 | 0.0 | 0 | `70184ccabb794537bcbc41bbabba5d9e` |
| 28.6 | 0 | 1 | 0.0 | -1 | `8e1c935599a24aceb97a6a1e0fcd2502` |
| 29.6 | 1 | 1 | 0.0 | 1 | `4b954d9307a6476fa1043965351b36e1` |
| 30.0 | 1 | 1 | 0.0 | 0 | `8e7441ff215b46fab5e03c2e967ccc7f` |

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
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 130 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=130.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v401-blarglike-30s-tesseract_r01_01_blarglike_blarglike

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a0e96f16439f4470b2dc2c71ac7f4d95
- **0.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 74ec4663a2e548a1add5bb422b1be059
- **0.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bcb0fad9fd4145a9ac74ed4bf12b955b
- **0.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:8; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 3c324407156042478842d806090d8133
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75106f3d977c4a52bca64cf9fc360e08
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6ffa99b912b4dd286487268193b2a42
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 7ba5e6e2ddae4cbe935b1e2a227f7572
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b70721e1c734c7dac777a7b43e8e3a0
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:20; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 13 times through 3.4s; refs: 18f18804af54430ab802288664c26301, 72cf494262724ae68e851a479515ba78, d946448369de460ba9f0b24fdc41a27c, +10 trace refs
- **1.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9e4ddadc12da4b299e02d65ac83e7bd3
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6bf5baf5778d4251a761217cea46f0f6
- **3.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6dae88e08004437fa4070f089dcb69e7
- **3.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc882a26f84e488b97850ef4bf7b8fb4
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a37dded5d1fd420ebfb2486c0d77a4df
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 47137ff062f74c5dbd692e74521238d4
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 330c9047c40447069bc3c43bb8ba054b
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: db4fbb59e13b4f2399b235fc33837101
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: f8f7e7d6ec924772b1cf250ba7e1ed5e
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1dd8a70758fa4cb3af721a03ccaf24c6
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: d9e99ecb5d064ea7b02693ca05a52152
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e5908a1d84af4eb0a96716f205f5aa86
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 7a9b164d04c74ee7b1db0c99144a6ab0
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c9b0d9a8090e4282997d68321c1e7393
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f640c5725e344a59b9658fd3a985edcc
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 965acdb2f8174eb39f20448798ad4ee1
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: ce5fa5b9c18f4e3aa9576aefee0616ca
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: efea921ca1b44099ba87337d92494ff9
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 8b629fcf983a467e8086e9aa9eda227e
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e3189f2e42fc4454b327bb8c908be932
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: af8b1236efd9445f81555e10e231e180
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 88cfa8aece7b42dc91119e5496d68c23
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 754ac58d6e19473ab91f6ecfa495edff
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 755ae6e9ba31465fa16929b1d840319f
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0fd69c56b72c4b098f9b4de0ee605796
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: f2069d629e9a44ec989e221f09a6f100
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 2702aaf02b8b43038c273672c6e9b61c
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: d913c923ce2b4670a5f17891db808041
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: df4e56192b84421c9c19d17fdd52992b
- **8.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9c09d6efe065467386ee9180a8d5de4b
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 448bf89c4819420f8b476094fa7978c2
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2f656737c2c84be2aa402b0eb145dc1b
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: ce98289124f7464d9e82703361b1159d
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1988f99dd8cf4a8995660c969e6539ca
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 314303b1e51743e2a94f1786b0a1e925
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: d3d1117355ce4fc5837b7ffb0a084e79
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 7a0beaff95ff46b79f40f01eda54f410
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 71069e57f08c42e685111591730f8474
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 5e709f99e27e41dfb792e705c23f1d47
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9da6f3f58974471c8558670994655c48
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: d804045e0ac947fe897c96049216081e
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e8ac2b1fd4634fbcacd2c66d0e1d613b
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 244e6cee9b5c4d829bf28691aee3101d
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7d2709e937bb44e4b8d18dc167f14088
- **11.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2000870648be4b6fa0809e74ff8bc944
- **12.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: a7d81609c24c440aa02755fdc4033ca4
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 601df32a0ec54861bdb5c39768d3c2e1
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7cc8f02521ba4d23b9e8c29641c91af2
- **12.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: a3b3c6dcaf2341e984b2a17a9d3f4f4f
- **12.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 929bd438c57d4005821f3f0ba6d1968b
- **13.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 2364445fc6a644c3a5d0c7b6e2a1b57a
- **13.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c32253d2b1784970a1d361ad43291506
- **13.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: fa84aff86e8c4eba9e2bfd2bd449d5c3
- **13.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 148f8ca3bde244dc8752b29453fba205
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d22616e6e82c4a87a54834e2119fa686
- **14.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 4e17507ee4334ac3b7fdcf6b71ff3f8b
- **14.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: c6dfbc7ecd0546afaf89639254534fc5
- **14.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: d27e7d1bdbb84ebb984e73fdf5adc616
- **14.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: ff274e4e832644a3bd0a29dabf9eb7d5
- **14.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8720a25b14624756b4822332ce2a6a95
- **15.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 7149f81281cb447b846b672d65c8516d
- **15.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a2745d6762014a4b9e7212872219180d
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 0dd249805ad94fdb8381299f12b591cc
- **15.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 46ed59ea36b44d66a8c744a819005763
- **15.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1523c34fbe8e48f18c2e4d8ef1868aac
- **16.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 0b72fdfba2f24fe8a7c99dc47a0e5791
- **16.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 6fd3abbcf81a458892631ad0329ff77f
- **16.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8840f30d32ce4b178aecf94a4bb9be46
- **16.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: d53cbd8f40874fd1b4eb6d040d66de12
- **16.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9353efce50124654b67980aa1082858d
- **17.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 88a32f2725aa42299ffca959adc47d51
- **17.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d55f59e0485e4afdb6fbc915195c9b67
- **17.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f7356366158b4bb39cbaf768548433cf
- **17.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f1fef0c786624e53841a9c5f89ff1440
- **17.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e2ff17e9e3924309a491144d70c09fd8
- **18.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: d3ba714f1d374010be386521d781ce4e
- **18.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: cc539ac9913b4680b4fd119420e9b0f8
- **18.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 5c61609fa17a40a5bc64f2a21985698e
- **18.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 141a243588d34f6fb65a6926d4cd4ebc
- **18.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 73ffd7857e764af19b1a0fbfc72704d2
- **19.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 36e4ca3bf95d4bfaa0133eada69f1ee7
- **19.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6ade598224934781b61715fc4fdea629
- **19.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: a889f6fdd8ed4b3faab86925234138c0
- **20.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a9e88bf9c1d349d29fee6c0bc80f1052
- **20.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6a6e26274741465ebe7bd33b6800c2ac
- **20.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: d20c6bbd409a4d2d9b36b17e949e9928
- **20.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 554f54c38097495cb0fdd40d4037af46
- **20.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: e1639b8ff8b64c64bc2dbe7667e58212
- **21.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: b0d59c0f5d7f4b55aa49cf9903fb316a
- **21.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4de4bf4599f24c38b3fcfb3451fdc9cb
- **21.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 47562b6b4dcc4c74a0879a2f8721fc37
- **21.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 65ddd551da994783b8fe174ba0beacc3
- **22.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: d34a11aaecab40b9bd05fcda00b422ce
- **22.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 695a8759ec1f49bebd0d1fa3162f3e18
- **22.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cfc203f652044b37acff57dddf2bd032
- **22.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: b2e3eb51afd9465ea527482ee8e62e15
- **23.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 3f21ff8069984b2db6639dccbc57cbeb
- **23.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: e76ab924627a4d39ac355caa71b28859
- **23.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: ca9d1a2f403e438d9787dcd0f1ae2851
- **23.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: da2e712929094758b7eb3644646ed952
- **24.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: f0c22fb6117b4185b18a469ae69130b4
- **24.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cfcca08c9f8e4fdea5eb23953ca249cc
- **24.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f87e698c99a0490f8519888a4cfbba81
- **24.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 00ace13500d64719b4cab3eb26767a26
- **24.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ca27ebb849bb4eeda5d7ec1216460557
- **25.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 476a413b36a44733a0a25c94c640d1ff
- **25.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: c5e0600372724c6ba9e5e8cf917e7d25
- **25.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 84a4bc8276b04d2497d8601a62c9d732
- **25.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 5041b513d75d42dd8044cc4cca84f40c
- **25.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 932c59b3d8d944dbbdbc66ad41f04d2b
- **26.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:520; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 7bbf5591af9e4084b93bd61fe3f3ce86
- **26.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cd02089e0e144eaf8e224b121d168e4b
- **26.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:528; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 3c22c334f04546a1928143f91c7b186f
- **26.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 807bed7973384d0eb3609c6b9463e02f
- **26.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a9e4395a3cc2499e9f75f0e68c44d3b0
- **27.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 03371eb980b94ea19c318e4252713775
- **27.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: bad24c2ae5b548acbf33dcfdd9810eef
- **27.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7e10499e65824c1985a8caa4a49a22dd
- **27.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 99801ac7fb77405893724ef698d6b2cd
- **28.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: dec15f3561494cdcb31b6affa041ae97
- **28.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 4c3151992a394875a3d0c2f616ff5c75
- **28.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bef74959266446f8b04a41e5206295d7
- **28.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f1ef0fe450d34d1a9e1190cecf68dbb8
- **29.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5b61051c297648c482ea4a2ab7c482b0
- **29.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8c87f97a4f334a54a4ec031ea56d61f7
- **29.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["0"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: fa475f7f91da4db0aff324775d99d096
- **29.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 9b2c5bcf791b49428bc5ecdfc7957373
- **29.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 4b7b6cf57acd4b0f9818ce84b8a9208b
- **45.99s | G4** Inputs released during interruption; refs: 489d203361764b67a2deb3fac6b30733

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 2; Not applicable: 6; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 2, "incomplete": 1, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 2, "incomplete": 1, "timed_out": 0}

Classification freshness: `current`; classification duration: `28.857s`; investigation duration this resume: `347.288s`; cumulative investigation duration: `347.288s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1369.331s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| blarglike:lifecycle_uncertainty | failed | failed | 101.711 | 200.0 | ValueError: updated_classification.roadmap_milestone 'V4.0.1 GCA Starter profile' is unresolved or invalid |
| blarglike:action_accounting_mismatch | complete | complete | 85.754 | 200.0 |  |
| blarglike:reusable_behavior_visual_quality_unassessed | incomplete | incomplete | 72.396 | 200.0 |  |
| blarglike:strategic_response_validation_failure | failed | failed | 87.427 | 200.0 | ValueError: updated_classification.roadmap_milestone 'V4.0.1 GCA-Starter' is unresolved or invalid |

Codex reported 4 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


