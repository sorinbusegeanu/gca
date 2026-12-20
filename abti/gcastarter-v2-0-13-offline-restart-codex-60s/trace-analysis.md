# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "gcastarter", "benchmark_version": "V2.0.13-GCA-Starter", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["off_line"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "gcastarter-v2-0-13-offline-restart-codex-60s_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.019206145966709345, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.019206145966709345, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V2.0.13-GCA-Starter"}, {"classification": "historical_context", "compatible": false, "reference": "V2.0.11-GCA-Starter"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 3141, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"agent_kind": "codex_app_server", "model_calls": 1}, "bytes_written": 4673981, "dropped": 0, "dropped_essential": 0, "events": 3079, "finalized": true, "flush_complete": true, "flush_duration_s": 9.124202188104391e-05, "instrumentation_overhead_s": 0.15110759320668876, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 74, "saturation": 0, "serialization_s": 0.047433974919840693, "total_instrumentation_overhead_s": 0.15110759320668876, "trace_bytes": 4673981, "trace_writer": {"bytes_written": 4673981, "dropped": 0, "dropped_essential": 0, "events": 3079, "flush_complete": true, "flush_duration_s": 9.124202188104391e-05, "instrumentation_overhead_s": 0.15110759320668876, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 74, "saturation": 0, "serialization_s": 0.047433974919840693, "total_instrumentation_overhead_s": 0.15110759320668876, "trace_bytes": 4673981, "write_errors": 0, "writer_busy_s": 0.09889060677960515, "writer_terminated": true, "written": 3079}, "write_errors": 0, "writer_busy_s": 0.09889060677960515, "writer_terminated": true, "written": 3079}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.050844, "p95_s": 0.052, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 293, "mean_s": 0.003299768577264654, "p95_s": 0.0037357289693318307, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.059208, "p95_s": 0.0608, "threshold_s": 2.0}`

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
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 0, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 1, "successful_responses": 0, "valid_empty_actions": 0, "valid_empty_requests": 0}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 1, "responses": 1, "unmatched": 0}`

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
Value: `{"off_line": {"decision_count": 293, "lifecycle_owner_samples": 293, "lifecycle_samples": 293, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"completed_actions": 155, "delta": -19, "effective_actions": 136, "game": "off_line", "issue": "effective action total differs from traced completed actions"}, {"completed_actions": 155, "game": "off_line", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 137}]}, "off_line": {"completed_actions": 155, "completed_execution_ids": {"count": 136, "samples": ["00214047363346318e89f94091e0b9bb", "044f12921c45488e8d7bed089d2a40f3", "0537ed2de87d48a0ab6ed5e92fa5cc3e", "07e835eee1a34e2ca80f58dd43374c43", "096d198533a844fe8daf7e464e192cd3"]}, "completed_programs": 136, "completed_without_physical_dispatch": 116, "completed_without_physical_dispatch_ids": {"count": 116, "samples": ["00214047363346318e89f94091e0b9bb", "044f12921c45488e8d7bed089d2a40f3", "0537ed2de87d48a0ab6ed5e92fa5cc3e", "07e835eee1a34e2ca80f58dd43374c43", "096d198533a844fe8daf7e464e192cd3"]}, "cpu_opportunities": 137, "cpu_suppressed_by_lifecycle": 137, "dispatched_actions": 20, "effective_actions": 136, "effective_minus_traced_completed": -19, "physical_execution_ids": {"count": 20, "samples": ["10ffadbc9c43412eb6928f639e8d9547", "2a09c6ecf1c240ce9787feec82916c2e", "2d100329e95c47afb00d9149c236a007", "2ff8eb508f8e40d2b4444ca8ff121956", "332e6cca700f4cf1b391a230ad790220"]}, "physical_inputs": 1056, "selected_action_decisions": 137, "selected_decisions": 293, "selected_execution_ids": {"count": 137, "samples": ["00214047363346318e89f94091e0b9bb", "02596967593848cfabd505f158640e38", "044f12921c45488e8d7bed089d2a40f3", "0537ed2de87d48a0ab6ed5e92fa5cc3e", "07e835eee1a34e2ca80f58dd43374c43"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 136, "started": 137}, "terminal_executions": 136}`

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
Value: `{"deadline_comparisons": 0, "games": {"off_line": {"count": 1, "median_s": 7.2499875240027905, "p95_s": 7.2499875240027905}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: off_line: uncertain/unknown 58.400/58.400s=1.000 > 0.500 (uncertainty branch)
Value: `{"off_line": {"fraction": 1.0, "lifecycle_s": 58.4, "observed_s": 58.4}}`
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"off_line": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 58.4, "observed_s": 0, "program_success_warning": false}}`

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
Value: `{"episodes": {"gcastarter-v2-0-13-offline-restart-codex-60s_r01_01_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 293 | 292.379 | 0.003299768577264654 / 0.0037357289693318307 | 0 / 293 | 293 / 0 | 0 | 0 | 293 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 293 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 1 | 0.998 | 7.2499875240027905 / 7.2499875240027905 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 1 (100.0%) |

Physical execution owners (from confirmed action feedback): {}.

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 293 | 0.003299768577264654 / 0.0037357289693318307 | 0 / 293 | 293 / 0 | 293 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 293 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 1 | 7.2499875240027905 / 7.2499875240027905 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/293 | 0.0% | no attributable action-effect or objective-progress evidence (293) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/1 | 0.0% | no accepted, applicable guidance influence record (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 143 | 0 / 0 | 680 | 0 | 8.0 | 0 |
| 30.0–60.0 | 150 | 0 / 0 | 376 | 0 | 7.0 | 0 |
| 60.0–60.127449907013215 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `c28d6a0edb984165ac7786c96f7ca454` |
| 1.2 | 0 | 0 | 0.0 | 0 | `270465dc9f434cbba7f7faafc470a381` |
| 2.2 | 4 | 4 | 0.005121638924455826 | 4 | `915bbcaef0d541138e5ede9da765ea4d` |
| 3.2 | 10 | 10 | 0.012804097311139564 | 6 | `880d7362574c4373b6d1abeb57139d31` |
| 4.2 | 12 | 12 | 0.015364916773367477 | 2 | `456c0e8552bf44baba9e5256b68e8b7e` |
| 5.2 | 12 | 12 | 0.015364916773367477 | 0 | `27178e0f45f7467b9f34d37c814bf70b` |
| 6.2 | 12 | 12 | 0.015364916773367477 | 0 | `efa9b2fe42b64cf6961a9f5a7409a8c8` |
| 7.2 | 12 | 12 | 0.015364916773367477 | 0 | `272a13065ec243daacb5a5e0b233cfc3` |
| 8.2 | 12 | 12 | 0.015364916773367477 | 0 | `91988a476547478b9a7b7af59b58b1bd` |
| 9.2 | 12 | 12 | 0.015364916773367477 | 0 | `52a7870660dc4ec9a3b1268b134d11bd` |
| 10.2 | 4 | 12 | 0.015364916773367477 | -8 | `f1446187652443d09c3a5a12c671d472` |
| 11.2 | 8 | 12 | 0.015364916773367477 | 4 | `ed313552107746f0a98201c3fd75d184` |
| 12.2 | 8 | 12 | 0.015364916773367477 | 0 | `a2e361729c1e47059978ae53d5c03a1e` |
| 13.2 | 8 | 12 | 0.015364916773367477 | 0 | `9757a5b5bd604014a6c5dd8bd42f1036` |
| 14.2 | 8 | 12 | 0.015364916773367477 | 0 | `0ca2cf937bcd4fb78fc220b67dc46036` |
| 15.2 | 8 | 12 | 0.015364916773367477 | 0 | `236557e423b3418dad3974545aa673d1` |
| 16.2 | 8 | 12 | 0.015364916773367477 | 0 | `0dbcdd89ea4a46e5b7163882c49a1857` |
| 17.2 | 8 | 12 | 0.015364916773367477 | 0 | `0c5ab572de5d42f98fa43d8c312821eb` |
| 18.2 | 8 | 12 | 0.015364916773367477 | 0 | `2f0aed64f33a45829a02ded7c21654ec` |
| 19.2 | 8 | 12 | 0.015364916773367477 | 0 | `02031c5eccf442209d4f88601bff8c8d` |
| 20.2 | 8 | 12 | 0.015364916773367477 | 0 | `01d98a23069c4b7d9f3424e975d5529c` |
| 21.2 | 8 | 12 | 0.015364916773367477 | 0 | `4d0b493df81f43e68fb385c2bce2fb64` |
| 22.2 | 8 | 12 | 0.015364916773367477 | 0 | `98468561ab7f46c68e026f6a27d2175a` |
| 23.2 | 8 | 12 | 0.015364916773367477 | 0 | `becc4d1bb4d04bc09d3604955e28c936` |
| 24.2 | 8 | 12 | 0.015364916773367477 | 0 | `dd03ae6a2b044fd6a55005f740177764` |
| 25.2 | 8 | 12 | 0.015364916773367477 | 0 | `c2f25139064942109cb532925330a16e` |
| 26.2 | 8 | 12 | 0.015364916773367477 | 0 | `c3628db42c844d6ba608dd4409286add` |
| 27.2 | 8 | 12 | 0.015364916773367477 | 0 | `eaf90c4cfe7c470a8bc10bb123768640` |
| 28.2 | 8 | 12 | 0.015364916773367477 | 0 | `fd526454faba456e977585af5f1eeb56` |
| 29.2 | 8 | 12 | 0.015364916773367477 | 0 | `835feda04ecb42e1872d8238050ae199` |
| 30.2 | 8 | 12 | 0.015364916773367477 | 0 | `181e01fc09d64cae9ee58c646404b71e` |
| 31.2 | 8 | 12 | 0.015364916773367477 | 0 | `6d346ac6d5b54208b9eff5fbe1155b1b` |
| 32.2 | 8 | 12 | 0.015364916773367477 | 0 | `11d5ea1e742d41a0a1f6afeb008c5d6f` |
| 33.2 | 8 | 12 | 0.015364916773367477 | 0 | `50c2d2f025054c0fa4003c5508ba543d` |
| 34.2 | 0 | 12 | 0.015364916773367477 | -8 | `4ba88ee548204030938d83ffdd7c4dbc` |
| 35.2 | 6 | 12 | 0.015364916773367477 | 6 | `6e2ad43944c14d45a865a2436ca7d195` |
| 36.2 | 12 | 12 | 0.015364916773367477 | 6 | `c3c5137b47794043ba3dd37362aa9b2a` |
| 37.2 | 15 | 15 | 0.019206145966709345 | 3 | `adc6f9a6765946c19f751965fe064fb1` |
| 38.2 | 15 | 15 | 0.019206145966709345 | 0 | `75d66b085dc943a9a5b574e8841f9f58` |
| 39.2 | 15 | 15 | 0.019206145966709345 | 0 | `68cf2511450f4bb5a0b61692a73590f8` |
| 40.2 | 15 | 15 | 0.019206145966709345 | 0 | `d459cc02db194f23951d2184aaf2fe4e` |
| 41.2 | 15 | 15 | 0.019206145966709345 | 0 | `fb0529db0ba646648f8b56e7f99995e8` |
| 42.2 | 15 | 15 | 0.019206145966709345 | 0 | `0b1867bd82a84470b53b09fe9d2d1a5c` |
| 43.2 | 15 | 15 | 0.019206145966709345 | 0 | `67f10a93f27d4a5eaa079dd4c5d67972` |
| 44.2 | 15 | 15 | 0.019206145966709345 | 0 | `1a2d8f9501a6459b91bd021df572bbb3` |
| 45.2 | 15 | 15 | 0.019206145966709345 | 0 | `bbe572296fbb4d42ac20e572e74e75c3` |
| 46.2 | 15 | 15 | 0.019206145966709345 | 0 | `e95439fb7f354b45aa6423f8d81fd07c` |
| 47.2 | 15 | 15 | 0.019206145966709345 | 0 | `97eb65b94a7e44bb986b8daac3e841c0` |
| 48.2 | 15 | 15 | 0.019206145966709345 | 0 | `23f36ab8ddf04b58ae96834a54a4ca5b` |
| 49.2 | 15 | 15 | 0.019206145966709345 | 0 | `9e5be75d84454b958c820533ed488e0b` |
| 50.2 | 15 | 15 | 0.019206145966709345 | 0 | `b18b2bd6af88422d9a8d1b671d9ee1b6` |
| 51.2 | 15 | 15 | 0.019206145966709345 | 0 | `a2b4d19bd8c242a79236183e9e516e29` |
| 52.2 | 15 | 15 | 0.019206145966709345 | 0 | `efd913c164be4c29a6b686bbb5a8f804` |
| 53.2 | 15 | 15 | 0.019206145966709345 | 0 | `70f941a116094efaace1f2b7e0fadcc6` |
| 54.2 | 15 | 15 | 0.019206145966709345 | 0 | `4e1f68f0ce8242e39d42ac641cb9bacd` |
| 55.2 | 15 | 15 | 0.019206145966709345 | 0 | `a9fbe625d1dc4a71964ac2675a31a216` |
| 56.2 | 15 | 15 | 0.019206145966709345 | 0 | `cfe0decb0aec47f0bd53210877ed166f` |
| 57.2 | 15 | 15 | 0.019206145966709345 | 0 | `90a7bb83fb7d45e4ae625162814aacfc` |
| 58.2 | 15 | 15 | 0.019206145966709345 | 0 | `318d7d63805149908a2fed3908930968` |
| 59.2 | 15 | 15 | 0.019206145966709345 | 0 | `45ba65768b8746e38d002433037f534c` |
| 60.0 | 15 | 15 | 0.019206145966709345 | 0 | `7eb73c50fd9844a19cccc047f92103a4` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=293
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** insufficient_outcome_evidence=1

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
| off_line | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 274 | 0 | 0 |

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=274.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### off_line — gcastarter-v2-0-13-offline-restart-codex-60s_r01_01_off_line_off_line

- **1.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["Space"]}, {"buttons": [], "duration_ms": 33, "keys": ; visual=unclear; refs: 15e9aa18de764704bd0c37944c537c2a
- **1.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["Space"], "release_at_end": false, "; refs: e8c54174d4284a2bb19c377fef7da714
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a8b42695fa447e09b8b5e6268d42865
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:32; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7fdc496b93f747968678ae11b99de316
- **1.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 58de6e62ae364f399d7544bf010a57fa
- **1.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1e4d83bf0848431ba2bfdc5fe69a8001
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f66db7f8eeda41e595e87ef96db09ea2
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:40; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 2.6s; refs: d3ca5cfb6b3046f49893227ebd5261f0, 62baaf710ff543fdb0d8a1cbb8d32b4e, 2a3d0e8b65d9480c9438627aeb83af59, +1 trace refs
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c12c962cb98d4142ae1000f1a0a2bd54
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7c2c9e6b74354499945d4a2ac5f564b6
- **3.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowRight", "ArrowUp"], "release_a; refs: c8108462dd4b49e2bb355a08e9d71eff
- **3.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: baacdae3da6546ecafb22032d71a0ff1
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:60; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 3.2s; refs: 4c37efe23d09481793ea19c8d779018d, 8f4d28336a684be89b9518f3156c8030
- **3.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89a9ddb26d9d468ab93e01a4666cfbab
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 9de9e89690454d31af68536d6cb659bc
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65dde0df9ba84f2b8af43242e8f8ffea
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:72; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 3.8s; refs: 8d021735de0c444c9865110ea6b537c5, 553ea5f2a8cd445b833652d56a9fcfbd
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d1b4231ecff4fffa75755e85ab14c27
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp", "Space"]}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 07f36b7f397c4b969a93f9ece48a1fef
- **4.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b1dbe0237094cf8b4a24ba4f79d4bdd
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:84; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 4.4s; refs: 5c254c16d9774d11876d0117414c4b1b, 8ab21a24006b4b9180cfd6846d100e3f
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 557370313b3a49bf86da89fa0e67377c
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 3c928f9c6d3e49a685b48a720df33957
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 73170ae5d856481090c515e28cc15512
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f74cd36a41e94e018d7a6a87fd503107
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 347292262d0741d4b40aa8410ac49d0e
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: 51add88217a94af29f1572184c4d9b67
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3441fccecdfb406cb3b5786d046695ed
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 21d7fac0f0fa4137a1a64b8d7828c9aa
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c0d9b566e364288a2c819fe9d72ffeb
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 87a9759ae68b41339eff58c846ee3c42
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 520d3ac04a52431daeb3949fde2b856c
- **5.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ed6e1f30867e48e092c07e5179de67c3
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f3608b2a7dd749c093ae88001d8cff13
- **5.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 025972f10d054d399b2604b6d32a58c6
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 58ce2ea8f89c45f69e0886c043ab245b
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b033808343d41c38652a474f3587dcc
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 175a5c53cd0e43f9a0b66b40ea7c3e29
- **6.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c8f7376e0f8746a2b02c2eaf0357954c
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6205dfd5e6af4f08ac247f96189bd68f
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c780c82adf240d186ec90fa10391093
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f6287509423846d4bc5f90add8b53044
- **6.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: bbf4c379962a4885bf939f895976151c
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f2179c520589495c848ba13cb8c3811e
- **6.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 33113584a8c34c1f906bbf16895fb0e7
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89582a3d55e4477ea0a5d3ee2dd760b7
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: fb376b6cda934497904741d258112b38
- **7.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6b7308bdb81b4f9c99e83ca23b070c9a
- **7.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 91d49646178c482389c8c30c14b73de1
- **7.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 02029ea1d19b4a25bb99f124dd14be99
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: bba8272feedc4f128d9f1b2954951511
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9eb54ce2603d4b838f2e9084beea764b
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1d6df393c3054211b33787d69fb549aa
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: afd8ef852a874891b88e447d2de7fc6b
- **7.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: db8b6fe4de6c41a5acea34461467ecff
- **8.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 278e7767feda4041ad102e35e1221bf8
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: de2bcfd1f2f4490eb9b8dafe2488fd71
- **8.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4705ab9e022d4389b529c4aaa198bb9b
- **8.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: fa39c29561db405593e3fda8b7475aa9
- **8.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bfcf3d8cfa914dcaa0a82f528bd9c578
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 15f89dd2ca1c4263a08d8521e33b0f20
- **8.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fb544dfe503847e5894f4bcdeca374df
- **8.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 917ef5bb3b5b4ee4a0e07dbc050f5422
- **8.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8ea6e9cf93c74f96af353c78ddad308a
- **8.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 87b4466c510b4d2cb8e79a50f9c5254e
- **9.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a425426d650b4216bf843d7dc8f3bb6a
- **9.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3d3b6c3f597e4b89ba2552f406eacf2d
- **9.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7843f428c7174e509beff893bd5ee412
- **9.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff3900808803499bafa3c2d6dbd11c4c
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 155dba6f7fdf4dd9bbaf5b6dc2527783
- **9.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["Space; visual=unclear; refs: b69334af7acf40f0a28ee43324594632
- **9.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["Space"], "release_at_end": false, "; refs: 76b9106362cb43fb90a85f5a9fc7b1e3
- **9.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ebdbaac3a134e6f91e8b4b9d4df3949
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 003563988e16452c84c5f65d3a744660
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 90846602aecd4086ada626429178d008
- **9.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0d00181fe25c4f3dab5b34ab70ae00f1
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8cfdfddff1334abc8bc69cd04704cd50
- **10.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:200; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 10.6s; refs: 3c9b1f26c2b24e2d8904969b0a968bd8, 1090b4e8aea548f3a3b60b19cbe92ffb, 0dc21e15a86b48f3b85efb3671721517, +1 trace refs
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 100bd72237a243dd95286518295b7546
- **10.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 7b112b97542a43c087d92f3a75066490
- **11.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowDown", "ArrowLeft"], "release_; refs: 0d6152d221584606890b6031ce1e306c
- **11.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 84ced751476e47098a58bf12abb9004e
- **11.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:220; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 11.2s; refs: 0b2906b9624b40fca9dd5d341987ae2c, 20a7c6045f534165a6ef16ffc20014ec
- **11.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49ac5636edbf48a581c1e910126e792d
- **11.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: fbbd7403a586463c8fefd1f0c626aa18
- **11.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6408de36f593457aa61c19ec5293b141
- **11.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:232; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 11.8s; refs: f8185023146049fc8475b79b692819ee, 7dfd7f0ac9c8431dac5e4a0dc0377436
- **11.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a63cd98534546678bca2e3a3d10052a
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "Space"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 53938287f6f240599e10b70c4822e3cd
- **12.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c29282955ff4bccb7da3fd80e3f2c1a
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:244; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 12.4s; refs: 1b022398ff33423084cf4accb2b03936, 56031ec82a67416e8dc2b91409dbb9ea
- **12.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 54cf29d9f55e4fbea38c26a36d51e769
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: baf67d5e31344afd9622e075cee08e76
- **12.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d82013d806e149b1b344c7deb4ee9a81
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:256; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 13.0s; refs: 3d53658f701e43eea6adb806e6c24085, ea6a95698c784a198a1a929727d8b9c6
- **13.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: faf1157a174c403d9f770842358cb901
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 88a253c9489040fda01aee4cfbbf8c25
- **13.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ffdd5d0d7a654a9fb3fc781b1ef781d5
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a4c23b50467543d68f906c3fada92f92
- **13.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a03146432c9a4c31bc9398ff014fad0d
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 66b9ff1aa6d647699555e0a5cc08ff9b
- **13.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7da8c23f4e7d4cceb199ee1945f4c4b1
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a76a7692383b4cde8ef978c4c5a18178
- **14.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 41183dfbf98f434bb4235907cc92f97f
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 63d2bf29891c4ac0ab9d37cd4de4d78c
- **14.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b48c4e2daa8e4373a85669af6acec26e
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 535a777ce8fd44beabd7c5c61d99052c
- **14.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 424b4a53e0484f128b7130e23cfa3915
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 38b7260e5628414cbf8357cf8c02c04d
- **14.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 041b13bfa09a465b9207ab4c5b453acb
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72d8d7cadd90414d96cb0e9e80684ae4
- **14.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba5d584a4de04ab9b5151c980c7fd1de
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c21647df5786477da2541c0d880d8930
- **15.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2a2d9ef53ddc41b8a0142bea878c6ae5
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1eee17231ad54ddf80e3bb75644937be
- **15.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b762c8daa96343e0a15b50b90cb55f85
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e2fa5020376f4de6b185592970e1b59f
- **15.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f5833ab6d48944dc99778604c12ffb2a
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a97cca2e49294a228dc92a0edf41250b
- **15.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b642fdfd36f046839c54a07fdaa5ff22
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6394f739fa094ca4bfd62aa00f80d740
- **15.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: aef3cd07cd3b409e940f47a379957486
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a33ab481721a44b98ae3b4622e455ec5
- **16.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75eb3a6821ee458ab5855e24f89a73f6
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0e38245730a24decae90cdb1523799fb
- **16.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b0959d3701144a479aa4a3d2f5f56e10
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 79937415f84f458d81498e01b0f1cd0f
- **16.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e9260e73ae9b4c0e8030f2c1e043208c
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e66199d7d75546688610f110449807c3
- **16.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ed01ed42b5d1443280f3e33ac7019331
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f160688b96644fc49dc8435ff03beafa
- **16.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 44aeabc7c73b4e43bf3ec8524f49e787
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 64495f1c3e5744f681ec27f836753eaa
- **17.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 81a32690829940918d0de6afc71b152f
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 846537095eec4ad59bc2ea186bd464ab
- **17.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b3dbf5ad3ed4371abfd7372e378c7a2
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 276fd133ff08476ca653b2b5425f6806
- **17.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 569bca2231374a1fa1c32f744097b65a
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dd3c95c9e1bf4b2fa211b5126ca5bbb1
- **17.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4d4a5a174c674b0489817cf61f8c8234
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8085865cec0944248414b59797681f6f
- **17.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ab79a0936ed74e1fa937e6f4ebf02073
- **17.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03fc0aa9820648ce8fd9cbd15e26db11
- **18.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8a571f0da21b41979e183d37065f1240
- **18.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: b443c329a03b4c80a4d90fda1d29ff04
- **18.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 83355c864e0f479ca12cac1b307bbb38
- **18.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6fe9b9ac6bf4d35abe9e2f908f80e1f
- **18.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4dbce328419f4e7095651c624f9bed00
- **18.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0f099274a23649459d9416e32219ea95
- **18.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a8d0b3f21d1a45309f273f4b378f8fc4
- **18.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:372; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8743d236a42b4f439c48ccab132ae246
- **18.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3e6b6347ee3c4b3a830e87f49e5dbce7
- **18.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0de1f39d1494435590b362459a12a6cf
- **19.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 961fb34476544892b82e1af5a6410218
- **19.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7ea7aa47409043ca9e4ef31447a24a25
- **19.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89440e9fab7c4812bb9f5de72a76310b
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: fbc702a1b42342bdbac273518287f31b
- **19.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: eb31ef7768ff4e39aa4f71c86300b28d
- **19.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef2e6f3a39204316840c6a907121ed14
- **19.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d5b39f87547d40f596784c6ba39f3d9b
- **19.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d00b4c18555a44dcbfe5ce9ad28a8afc
- **19.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 255d88a0c5994e0789fa002594fe1c93
- **19.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f5596420b0f74cc78536b7540057334e
- **20.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01d6ed6d348a4b579aedd2633076c22b
- **20.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d1ef5050168e40d6824e4d2cd5efdd3a
- **20.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b4a6a8d62ef748938a673462e31a05a2
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13fe800f3640495d82f641ffb434bf2b
- **20.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df476742a5a7402f82cfd0674126ecc9
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8bba0fc2e45a49e7b56c8e3e80b0ab9f
- **20.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7f802fa69f134a13a46e297c14ccfe6b
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:412; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cbb8ffded90448e19c05684f5f704e44
- **20.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ed71450fe0644d899f4926b9fbdaafb9
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9a0f251f787547a6bbd1f515f3880019
- **21.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a57f26fe4da14c3ea3693c920c8f9c82
- **21.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:420; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 08fe9d4c786946b6b47a1b945217d58c
- **21.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ffaa4edc4444556ad5acb2feeca3afd
- **21.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d56d5d1209004aefaabb48403cd9633b
- **21.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 629406f6f08842f98187945d85bc7f42
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5820b18b540948a9895c27a9a8894d56
- **21.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2fecd946390149cfbe0e56c7a7ec69d3
- **21.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e616d6c8401c48a6b06974fa3981c72e
- **21.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ae3e9307e8f6446ab53215bf70530ca0
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:436; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6cbb679e136541c9bf61f01da70c66fa
- **22.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4dabbc153eb244e184382a26d3dcf4fc
- **22.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 153cb3fb919d49559c616725258e9559
- **22.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c74dba82c5364554bae703f2b1839d64
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d09f58471c214921b8870f6e48aa2239
- **22.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c74a30b87a7f4a1199370f36a7754086
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c1a4c77a36d248ab986a53c74dca3dde
- **22.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3c6b3bdbf77c4e35aa36259f943d8801
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 269b35569d7e4317881de701d7a90598
- **22.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e9e688d104fb47c6b51b4887c499222b
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8fb98ecf713943c2bbf375ef042c6bfe
- **23.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f9f14f40fc464962b6d8f626341cafbe
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0676363a418142f8be4a133ff0c32d2a
- **23.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a2d64a869d9e4fa29d8e57433a0d67d7
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2f5d2d60b2a9482f9223690df5909253
- **23.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 44f223ff936a45a89a15398e5a07bdfa
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7b713388c804023a513c28387977fc5
- **23.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dcc28cf10aea4987a74aff64c1cfa9fb
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 478c7d56e5f34ad08dc6d788ccfe56af
- **23.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e77bfae532804fa68befc5a51756a1b1
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3722c9deeb03493bb7f1fffa6fb367ff
- **24.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 902ce2b3e6b0470886e6fc476f467b30
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 867270bac7af4c8f81abf3a640b552d0
- **24.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 661d6e10ef174f3b83611ddae129c33b
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9708c291705545f59a263fef53eaa04c
- **24.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4952c8102c40432cab3f2d9f0b9ba2a0
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 75bc6090579946d6abf89c5e474c207f
- **24.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e1ad0d48668a4f6fabb64f9c88213fa5
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 430faf46fdf94cd7a15601c8dc928bee
- **24.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8f71bbeb7b28413f846400c98071fcc4
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ba5e4e26e2b2475c9a010ca194b6f337
- **25.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c780406f2f6f41c185a63c095fdce50c
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e608785f94fb4e4d965a8ef53955012f
- **25.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 086df6fbcac443fd9ca08dbfd6812b0d
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: bc9d6250ebd64a84892c3e8f6230ebe9
- **25.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c5fd7acd8d994578bc5f4a11bcc89afe
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:508; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d14cf48e7e5d4d3382961c34f57b3310
- **25.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45026f676bfa44d9a4724cd50dac0b0b
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9b42f4e94a5447c296673e0e224d768b
- **25.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 462f2a7c7145405896a85be5fea39bd2
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f9ca329854164581806e35cd8eb4e182
- **26.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7fd8fc1a8b0e447ea3a7bbe69f735b4a
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f741f7ef7e834d83bfcde820d6f3e0db
- **26.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9bd51e2ff39c48af970728744f184a9a
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:524; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b2bd7130dd5a46b59654224b82db7cb7
- **26.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 819433455bf44bddb8e7d1d0d985562c
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 395c9849bbb44d9093f64db323eb0b70
- **26.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 369871a8d68f4fb09fc678fb4f124015
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:532; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c82a0d276659477dac3bee4b608c0d87
- **26.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0bd324d7b67347a7a06d3839ed1f113b
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6e9b340f4e98484ca9c78a0eab471781
- **27.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 38a8a67701214d6ea4566cbbc3472c07
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2486310fba3e4702b7d733816c4d5fa4
- **27.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8a9b5286720a4fe098507bea4f44e3dd
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e8765d9ed5a049fbbf3b3aaa4a3b8de2
- **27.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 730dddb9cdfa4814ba0c79964a4b39a2
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 65d69a133380423795d53e7f22d92af6
- **27.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8fa20ffc94774369a67404314e841e7b
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 4d18598722424815a7f8bdc83359ac66
- **27.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1859abd5f8214a2793b6bea7fd350bdc
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:556; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad1069bf94a3463cb142bafe8714ffe5
- **28.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d7e85687b5a4b7c9fc58a46f23ac36e
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f6bb0b238fac471b97ae5b7d10730971
- **28.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f5bf299e47224d19912bc6877a38d8e2
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bd5751d306144ff6b5b0cf588fdd4935
- **28.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 894214b970ed4369a84c00fb0a780f25
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: de239758b62c4dac833a431b5e45e6b1
- **28.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0740779aa9944912888b6f06e539831e
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:572; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 841464b1c47247ff9195a27d00502e16
- **28.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1462b1b163ec44fe961150ac7b3f605e
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c28720c3ca2f4521b276cf649dbc0533
- **29.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 827ebc243a6f4d97948700961533c3e9
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:580; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2b92634eb1f41c3a8ebea2745b5ac6f
- **29.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3581c9d2c4464a3f95d50e58e068fded
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a318168d958e4b1b9d44729054e7b05e
- **29.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a35cb2e1e2f4470b82a646b67b932c04
- **29.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af548492af2a4ae59f89bd273a579701
- **29.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b507aab560a84f2eb3ae4243adfaa1a9
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 7144a6f5041143fca4cd2005cdd75d35
- **29.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6e5d00efaa0e45bc968311fa4202951e
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 640460bd9c344a3eba82e03c5b825df6
- **30.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0aec829df3cf4e3a833db53604c28a9e
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d67e4d0d3c9e4b49919f4647ad4d1eb9
- **30.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 453ee972fabc4ea98f58b6cb0d5ce56f
- **30.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf6d19e5bf6d4f76bb62c041919af861
- **30.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 220061f489214e5492b0d82c6c533d4f
- **30.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 57811abcf0d34ffeadc09391693a09ee
- **30.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ca4b174ce89a424882417400b0b8d040
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7cd8fadd4a0e49d4a1c6bd7e655edfca
- **30.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d41ee8ad69ba444c99f482032cad5e34
- **30.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 686afb52dada4be09227047e7e78abbd
- **31.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9bf4797a4c8d4d56b279c66b3ed0198b
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e3b1181cbc44568a608e83901bf7897
- **31.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95d0b1f678f14720aeeb6c8ff33edc93
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ecbe87b2c9fe4a8b8ff13ae67cc98054
- **31.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0308b138404a468da11bb7b613b6d576
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:628; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0c65da7aa9cb4cf99c83f6b945cbc927
- **31.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a081046eb0474dd9aabfe11ac192de2a
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2a93ff4b0e114baaa871b199fb766b12
- **31.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 51fd8b44d5894068a1d41a223a388c93
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:636; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee874bd7a4954dc0b63cf10deacccf34
- **32.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c989e06ea756411a8d71c51c476e7d19
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9a38a0e495274b18a90df78a907fd9d9
- **32.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2a2b9ce6813748a4b8fe39c074b88f3d
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b29c241b9b5942eaaf320f051284e144
- **32.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 58c9eaf1855f46cba91fd75f8111e5ba
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 61d2b72c8118413491256ebd891aa322
- **32.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 467b3438fe1a404896099aad1f4fc580
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ced2095559f54ee3992c8e2c8286e0cc
- **32.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d7c94ca67ff487ea5bcd16d75ed71fb
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a911ae708ab94573947c610f330bd86d
- **33.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0590d27c960d4f06a5e615606a6348f4
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e4420cbd760499aac157a410fa57c56
- **33.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 79a1ffb393fe4f58b1c5a520763d6fa9
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3d9d4136dea048dda2f3f37438401a9f
- **33.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: af8321fc826d42cb9b71d16a90374750
- **33.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 40fbbbb7856d4d88a456d09e140b57fa
- **33.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6eb09cb9f48467081a33ab16a41333e
- **33.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 5092427ec6174653ab97008c99512208
- **33.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7fe78e7c7c0142c19ceeed34928d9759
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:676; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eb6b0b5c0b504a79bc0f97fb29ac150f
- **34.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d649af7f92d4c808e8097bc7ce0aa3a
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["Space; visual=unclear; refs: 149627ea628247a6a270ed9e9b40eb63
- **34.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["Space"], "release_at_end": false, "; refs: e4c5069d2c0b45b2b7f1ccbbf828d1e6
- **34.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2185f47eeb474e2fa8e874dfb9d8bfa0
- **34.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 30c2f47c4bee4c4cb3c8f2292942c467
- **34.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 21ee42c02c374c86aae8c220b424a504
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 4d2b488f119e44aa858b86d9f8037a1c
- **34.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e3707b596ea24d4ab749f44432b8d6c6
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:692; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 35.2s; refs: c793ad6baffc47bc830a28a80ff592b3, ae04cdc12d694d82b5227dc79cf9996d, 1bd5cfbc2402475bb833bdbbaea846e1, +1 trace refs
- **34.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3c8e0c5d1fff4521af6a36ef4df249cf
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 7ed8be0666384840ad3b07448143ca81
- **35.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a9fdf63b50c8446eaf61fc13f8de7b47
- **35.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:712; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 35.8s; refs: 7ed2a7ed5a4e4687a67e8bd6e13419dc, 6c5306669c9845f680af970d08ac2e58
- **35.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 408f005b3396487f9bb5025a9285549a
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 67a6bfb0d6164a0890f41ef8ecd3eec7
- **36.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowDown"], "release_at_end": fals; refs: a4e1786332d746118a63dfd0f4749444
- **36.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f157571aba54dd8a02e0992a52ebba7
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:724; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 36.4s; refs: fb5921f5d025414cb98c7bb1e7405175, dbc9b12934004d4ca5b45134d2427ed3
- **36.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75bacd71b3324d95957403fa4e8b0772
- **36.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: 1d4b8a54fa864d0790309e0d1508a43c
- **36.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 705002c31675469cb29b14730b0a606a
- **36.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:736; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 37.0s; refs: 91e684c7ffea42ba8d5125ca79d79439, ecc6fca7c27c41e59c7bc760e9054a6a
- **37.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 777054b63e7145449a453f5d581c647e
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c18887d33c3a4eee97f3c84534782f91
- **37.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2e570e7d4bb94f3eac399391539425ec
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:748; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 961dcdcac41e4bbea85cfe67c3aa6ee3
- **37.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 249c0646ecdc47f48119c9c7e2f77e02
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: f7d4fe13142645f0baa64f0c357d39a9
- **37.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowRight", "ArrowUp"], "release_a; refs: a59c25ec05334c92ac1ff91f7547ce02
- **37.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c9d344d57f374d0e89b78cecd162be38
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:756; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bebe61ff69ba4a88a811dd0d9498ebf8
- **38.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 735d0d45228d48f5baeaeb9be91da158
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 969816939b724c958536ee4866f16e90
- **38.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62cc8082b93d4885ad4a6f15b65866dc
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:764; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 670c941f4f074ef099c5a4177363e51a
- **38.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6c04c39859e644a494950253bbb96eaa
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: 0408f754d8b6485a956909dc8eb65002
- **38.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1329afd623c14bbb9c428f0d596cbe06
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:772; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aeba0703cd9f4522bad6c9f4322c14f4
- **38.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a34c7bee00034e6f9e3946443881a05c
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: 9c7d1959a3484210937d32f2baf1b7ea
- **39.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b99c90d118346ef8db03270d84d12fa
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:780; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 323fca5d44384bf8a6514a076c43d870
- **39.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 00b23a3e13cd4f56aaaec031c1f867f4
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: f687f7695c244cfab03735406b0ccfaf
- **39.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0fc4bdc3970e4450bb9cfc7fe9db0706
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf826d024b1346bb81ee3d0a316a2f0e
- **39.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 25072f775b804c07b65bc776a7b2cc6a
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: cf585b2c0acb44ba977c013b24a9ee53
- **39.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f6180148f7344a0182cb31a3f891f01d
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6a23c7b5d6114ab8b9872f5b624667e7
- **40.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3405e6b0821d4d698622cc3e2458f035
- **40.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 020547b1a2874c4597dae7b7007102bc
- **40.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: acca98351ef94814a77ad575f993bf58
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:804; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a8d955d21c0458e865be476b695b181
- **40.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 459f00f8fffe4e058fcecc4f82d02c24
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 969a64db7c644429a89e31a580b18a39
- **40.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0b52996d5f284a478a9cb41d8c8c140d
- **40.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:812; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 85c85619370b41eb84f887454181a9a8
- **40.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47002d3c708548929a4cfe1dfd52776d
- **40.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 7bdbe06b9efc473b916a0878f7fdd966
- **41.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 72ee0f2cdc34497c9dd232f71d7c2445
- **41.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:820; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a221394f68344e658db08301d683d091
- **41.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9418ed01acb94cf9b0139b1cc488a425
- **41.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: cefccec5e3f5430c9019bfddf221246c
- **41.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3eac8bdd1c224925ae7e0cab7b64351b
- **41.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:828; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8d0dbd67f59f4c59bd10ff79241aa96f
- **41.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5191cc2397fb4b91b8349f1d19b4200a
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 597c1de9596b4a619a6ef6bfb4388978
- **41.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a8e1b1561b0f45d2977dd248fc409e06
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:836; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7406a8da0a5244a68880c3d414699e8a
- **42.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6c51bebba97a4490a0d386e420447ecd
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 35a4dd3febf649e9b48d8dcc3a31e5c7
- **42.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ed4741ef892542e38f8f5977730cf47b
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: beecf2f0300a4f948a1a66a006ed7916
- **42.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 48afb03d5fb2482492b8e7f2bba5d08a
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6427bd54d7884945b202dc47bd6efe6a
- **42.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d219aaa73f224d3db34527b459e37352
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f11de9837d9c4cbc88821dc7fe7b24d3
- **42.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9aa9ad331b5c40aa92c996a206a1f30f
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 50855e7d9dcd4d9a8e07bed73f6a0a3b
- **43.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 69abea82de994adfaa3ddaf60f353710
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ed3d147f3a444aceb70b3cb98971d92d
- **43.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ba1519430e2499b9cca87dfcc0320ae
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: aa3c8b45f4f44d5ca60807281e00b2ea
- **43.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2fa161f8f4ad4e1a9702c15dcdd1f963
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4355cd2a0dc4449e88032ae9b459595d
- **43.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b5e5469532ed4405a694d4b960e35660
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 20032315e35248f8a62e7bd7740edc88
- **43.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cbba5370b11347c2b61c2039ea338240
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:876; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fff2a328c7e7403f9f728841ea90736a
- **44.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f717de54444a4fceafada4f506431d8e
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: cf3243dbccf942679851a2081094137a
- **44.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3a743e30ca544a86812f348004cc2797
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f0e3128087a347a18704f4c7a25e4f15
- **44.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d824939bd19e42d7bc208315dfe90d71
- **44.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 749a13fb689441daa558365db13e0ff4
- **44.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 894940f5cd4a4062ae63ca61b80e360f
- **44.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2ffb2d9c606482e91e884f208344506
- **44.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c1ce88988d824b70be6da66ddbf08cb7
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 718e14156f9b4328b1495e723a085a9c
- **45.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b30fa991650e4097b9fb83814ddd10c5
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:900; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a8e160f8a174eee85af78d3fc6f32e6
- **45.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 021ca9fdc4f34dc1a7b853a9855168c7
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 7f634734a50940648410df26309eb095
- **45.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 82892bd763e5481fb383b257cfe2867e
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 127ab83483b04c938e57752e8a6fc797
- **45.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6265dfb4d604b5c9eea7b0f1d0bfa5d
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 758140f8d3c64992ab2dcb79e7ecc128
- **45.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2c356db058434de5a39b0cad81b37ca7
- **45.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9b425d6af7b94abd8176e3bd0b8b50f9
- **46.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8bb3e9b2f361486190d11bdf03b6e719
- **46.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 52d12dcbd4824e46b85068b5057c37e3
- **46.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 119f30ff8bf443b4acedc8d11265d7de
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:924; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d77d21bf3d07498ebdd783faf8807ae4
- **46.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f56f220a0ee474c955900a74613c91c
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: db60b8a00cfb43688dd0fb3b569f3a5d
- **46.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5db21b5153b6409f8c97ed2f6f9288af
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 979dbfa9f1cd40118d8ed7b1aa9163c2
- **46.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33242b1b642a4651bc4745f770c5cfa4
- **46.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 857025e5445a467eb2c4171d858a3fc8
- **47.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6450fa6decdc484caedf33b1ea2610f7
- **47.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d92b23beaf52416e869e58f4eb643dc9
- **47.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b1984eff7576497f8238cad94f399270
- **47.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: bc0aa70839a749bba4c9524b0b89134b
- **47.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2cb629a393bc405c9150f11723bf90e7
- **47.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:948; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6c413556f4eb4068ae274547f5cdd672
- **47.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 15cf4b5006ed462b933f185cc179c7a0
- **47.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 5b7c51be172f4f91a860ead2182ededb
- **47.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b4b9d9186e7f4f87a60b154072f786ba
- **47.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:956; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a06877859f74467b82435e1b7322a0d
- **48.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f87c94ab1a94190b6c2de60d415252c
- **48.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 08c2b797561a4d9a87b381c531cca6d8
- **48.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5dec9d63d2e04eb1badab8fe3bf807bb
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:964; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f6575aad02d6443fa06f5116891e1495
- **48.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac3bdf6e0b3845329c584707ba84ca08
- **48.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: b89efea5c6c74e5faa1b5c5357bec1a9
- **48.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4267ff951263481cbdc0c55a26183c94
- **48.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:972; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 271589493891489dbd3b33e38d9e572d
- **48.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d79c2b403baf4a70985e4469c07d99e2
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9c45992b18bb43048849b16509464c60
- **49.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 190c800deb50455293dbd0e4b055140e
- **49.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4964cf84593347e98c22306a74ce24da
- **49.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2978b22bddac40b2a9e2c25709474fd8
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 4199ccc3421b49f8ade2e33e4bcbf8b6
- **49.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 817f817e9dc9446cbe06776f743c67c6
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:988; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a902cc34dfbf4216833e6a9ff4f3cc0a
- **49.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da716bc378d64617a5594968f3cf051c
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: b04cbc40e6634d2c801dc4bafc30ed5f
- **49.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 81b9f896292144bf89d46ee388456c2f
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:996; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3227887439a42838d34258efafad254
- **50.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f4b691b6cc7447828138d36c3f5c2f4a
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 24c06c781e89443eb0a08f70dc5f249d
- **50.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: eb21e1c8358e4f39ab490fdd3d908b57
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: afe26cc6f52e47a8add5cc872ee2019b
- **50.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c1640991f5c64831a95e403fb23be67c
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a763baef8c8f4506b2ebb379f6d5e21b
- **50.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 486867e3681a434e9254d5043cfef547
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1012; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1120b8a6a1ee48f0b37fa539781a0e26
- **50.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d342dcad2fd247ccb41794a335b11a58
- **50.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 16e76344bcfb4ed9b774a7ae60711c79
- **51.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b4a8a101b811497aa2b5f90d0a477ecd
- **51.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1020; action={"params": {}, "tool": "skip"}; visual=unclear; refs: afb5d1f048f641b9adb35ab98a269abf
- **51.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1bdf3bcc9a4c4ad8a1576174c7648a97
- **51.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2b03573448b14f2db12d2ccb49f554f2
- **51.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 944d4733df704a55a2e72d3956797287
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1028; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c60fb53c364a4b16b636139e36bbc776
- **51.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d65fb6987b0043018a65b395a93ca30b
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 79d06d3a60e3415f9eecf2def61f98c7
- **51.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c5b93696e06b40fc8f7f6873d4890de8
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1036; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5a552c9254ab4b86acb18a05f2179693
- **52.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee99dfd5ce154b80978e79190605ab89
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d84c8794fef346ef84d836fb0090a574
- **52.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fc375f23899b4039bb3c87062853096f
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92776138afa843aea69b7a513a5f698f
- **52.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c908bb651b97446797fffc35fecfee53
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d4e8f965b4aa4cfab82fc6bf0aa1b9a9
- **52.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3ee365b9764c43caafda70b1b9def519
- **52.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1052; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 51706baaac8d4e9cb42845677c3c7763
- **52.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a0a6a3b8cbb844b887cac63abaaed51a
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: b2aad7bc767349df99011dfaf98eaca1
- **53.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 70ea72ba218f4c03970fe707a324e7af
- **53.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee156a1204984573abd3167695c1ce6f
- **53.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de48ad44869d43cdaddc0d27b03b7f14
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 325abc2b53434f53802fb3cb55100f43
- **53.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 363f1afe286d4fc8a8d8820c9db9e4da
- **53.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1068; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f5c5fc75af14c0cab14eb31fcaa5f72
- **53.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 21dd8138bc6044b189d2f26dceb263d2
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 7d92367afe564322b7137b5c1e9e8dd8
- **53.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 289e95aa36cb4f4586aba29f417e294c
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09cf1b16142a4ac0bae44244434e58b1
- **54.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e463acb1e04c4dc68bed8149c28f02da
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: bdfd056fb0a74c24b6acb7f7b0e32b08
- **54.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3b37ba9eb19548e588826aa86324cc6a
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1084; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c03011c22ce48d7b9615cd92fffcacb
- **54.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 827aaff8334341b580a247e390df9380
- **54.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8744be6e09814ee28602be3c5c7ff422
- **54.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4ecb6e338f2447b88858ce3defb2efdc
- **54.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1092; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 521e03ed524448a698686c5532088665
- **54.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 617e9d972b944e4eb85730f6b6b06490
- **54.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 322389ea10c7468aa89065750d000e08
- **55.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3f02890071644ef9870f7efca4ec25b3
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3530885a82b434c90aed7a10f6e374a
- **55.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 65495b5644914e72af5003df041ff56b
- **55.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ab3cf871d5c44f79a28dcd7522599746
- **55.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6b9d77968fb349d1a79e3575b23222db
- **55.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e4ff644c57d2484cb991f59cfe847de4
- **55.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 365fc75702ad49659066c32be3700a84
- **55.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 99677ac93ed04a14a7fd597c814f9a1f
- **55.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 179955c62f3d413baf272884ab3481d6
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 52deae6697c1478aae2726f43c89199a
- **56.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71f282effbfd400dacd26948dc8e2a0f
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 235bc6ea74be442498a94b8001875267
- **56.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6db9fd1de43241acb1d56494cf4c14fe
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f2204c90b5054923ac951c77bd900778
- **56.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91e8862ffd764b1187f94e4f74f1d62f
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 34652d5b775543bdab84fddc75a8c000
- **56.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6ad6ae3f6a4b467581e4fee114afe811
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f55d496c7544430a441fb2b8cdde4c0
- **56.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 754eedcc54984ccb847a058a0ea76e55
- **56.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 62a9ac2068be4f48acf97492c3dc7bb5
- **57.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e3bce23a66994e61b8635f9ee390532a
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 65d8f758227c41b89f432129f8a52af5
- **57.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 102affb163cf4b8db1676cf07fc54aaa
- **57.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6b92f67f0e4b4aa4bc5832f19bc79425
- **57.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bf9d3cbebf1a4067a9050b67136adef3
- **57.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5d7cfec4ce7742b4a83a8b5cb1ddcfad
- **57.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 632e0f9ed782418183f6d7f3048120fd
- **57.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c96bd33a5ead4e8d96bb8092c2fab923
- **57.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6048c51c714740feb7302fbada8f84af
- **57.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1156; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0b690a5608d3481d81c36d385ff3ad1f
- **58.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2258f312d964ac79ec501fc98802de7
- **58.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9631a53cdd254de89812f1664a99de2b
- **58.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3abdb961ec8a446ab182dca0f65c1274
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4a87c99325af495c9c48198cc751460f
- **58.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 48c169e1475b4ad59e94bad779cdd17a
- **58.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6593be2e4dc0414aae0ba913856b39e1
- **58.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8d7dd7f192bc4c5b9cbe715bd7109916
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 46869c3d4a9d46b7bcb7576872e2747f
- **58.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d81110d972446ea87ececd3304df8b4
- **58.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 72e6b424720d4a85a506ff4f79b01da6
- **59.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2a00ff40f5374720bf8316cf30df215a
- **59.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 869d970d503842dcafa2645ac3d6ecf6
- **59.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a44d2dfae7e745b8a2917921da8a8210
- **59.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: cd581c04b1304da5b74c75c008d53248
- **59.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 08d0cfb2ddf34b8eb940bb1955ce85b9
- **59.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 959a2a5bf8e54ec3937282544c4f3e16
- **59.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8f74e3b45dc94826a44cb352fff33fd6
- **59.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d797faaf72954977b69d0c259d4f8c0d
- **59.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: eb459d4704e443ca87192337b424ce58
- **59.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e9c80f708d74bd89db947261f737ea7
- **60.13s | G4** Inputs released during interruption; refs: a5b8d3dbe5a1435f99228536c895e133

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 4; Not applicable: 6; Partial: 9; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `38.321s`; investigation duration this resume: `331.632s`; cumulative investigation duration: `331.632s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1362.757s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| GCA-V2013-02 | incomplete | incomplete | 98.658 | 200.0 |  |
| GCA-V2013-01 | incomplete | incomplete | 85.025 | 200.0 |  |
| GCA-V2013-04 | incomplete | incomplete | 73.52 | 200.0 |  |
| GCA-V2013-03 | incomplete | incomplete | 74.429 | 200.0 |  |

Codex reported 4 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


