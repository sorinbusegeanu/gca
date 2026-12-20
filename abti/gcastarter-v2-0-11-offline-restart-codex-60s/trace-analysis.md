# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "gcastarter", "benchmark_version": "V2.0.11-GCA-Starter", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["off_line"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "gcastarter-v2-0-11-offline-restart-codex-60s_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.058898847631242, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.058898847631242, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V2.0.11-GCA-Starter"}, {"classification": "historical_context", "compatible": false, "reference": "V2.0.11-GCA-Starter"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 2460, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"agent_kind": "codex_app_server", "model_calls": 1}, "bytes_written": 3013337, "dropped": 0, "dropped_essential": 0, "events": 2398, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00010287301847711205, "instrumentation_overhead_s": 0.11035638966131955, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 74, "saturation": 0, "serialization_s": 0.03796725097345188, "total_instrumentation_overhead_s": 0.11035638966131955, "trace_bytes": 3013337, "trace_writer": {"bytes_written": 3013337, "dropped": 0, "dropped_essential": 0, "events": 2398, "flush_complete": true, "flush_duration_s": 0.00010287301847711205, "instrumentation_overhead_s": 0.11035638966131955, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 74, "saturation": 0, "serialization_s": 0.03796725097345188, "total_instrumentation_overhead_s": 0.11035638966131955, "trace_bytes": 3013337, "write_errors": 0, "writer_busy_s": 0.08227205008734018, "writer_terminated": true, "written": 2398}, "write_errors": 0, "writer_busy_s": 0.08227205008734018, "writer_terminated": true, "written": 2398}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.051108, "p95_s": 0.052, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 292, "mean_s": 0.0032807213550494116, "p95_s": 0.003691466001328081, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.059269, "p95_s": 0.0607, "threshold_s": 2.0}`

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
Value: `{"off_line": {"decision_count": 292, "lifecycle_owner_samples": 292, "lifecycle_samples": 292, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"completed_actions": 149, "delta": -7, "effective_actions": 142, "game": "off_line", "issue": "effective action total differs from traced completed actions"}, {"completed_actions": 149, "game": "off_line", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 143}]}, "off_line": {"completed_actions": 149, "completed_execution_ids": {"count": 142, "samples": ["058542198bda45c1b94d511011f98f30", "0767afe683be4496b43aebc65fb4a0f5", "09e90b7d2f37466f8edb34f4a060f9be", "0b291d2c5c864ebd967170daa9fe0bf1", "0bad4475b7dc4feba4066a968ff3cf09"]}, "completed_programs": 142, "completed_without_physical_dispatch": 134, "completed_without_physical_dispatch_ids": {"count": 134, "samples": ["058542198bda45c1b94d511011f98f30", "0767afe683be4496b43aebc65fb4a0f5", "09e90b7d2f37466f8edb34f4a060f9be", "0b291d2c5c864ebd967170daa9fe0bf1", "0bad4475b7dc4feba4066a968ff3cf09"]}, "cpu_opportunities": 143, "cpu_suppressed_by_lifecycle": 143, "dispatched_actions": 8, "effective_actions": 142, "effective_minus_traced_completed": -7, "physical_execution_ids": {"count": 8, "samples": ["2235b80c3cb04cb1aefa0519f0a9fcd5", "3ad132b2b52f4c869a793c7e5f3107a0", "5329eff04a0c40b1a1bb545af55a1552", "8992b5f02ab14602af04d3f98db1c817", "9aa5f4c190544823ad58581646a0996b"]}, "physical_inputs": 356, "selected_action_decisions": 143, "selected_decisions": 292, "selected_execution_ids": {"count": 143, "samples": ["058542198bda45c1b94d511011f98f30", "0767afe683be4496b43aebc65fb4a0f5", "09e90b7d2f37466f8edb34f4a060f9be", "0b291d2c5c864ebd967170daa9fe0bf1", "0bad4475b7dc4feba4066a968ff3cf09"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 142, "started": 143}, "terminal_executions": 142}`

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
Value: `{"deadline_comparisons": 0, "games": {"off_line": {"count": 1, "median_s": 4.3127027319860645, "p95_s": 4.3127027319860645}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: off_line: uncertain/unknown 58.200/58.200s=1.000 > 0.500 (uncertainty branch)
Value: `{"off_line": {"fraction": 1.0, "lifecycle_s": 58.199999999999996, "observed_s": 58.199999999999996}}`
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"off_line": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 58.199999999999996, "observed_s": 0, "program_success_warning": false}}`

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
Value: `{"episodes": {"gcastarter-v2-0-11-offline-restart-codex-60s_r01_01_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 292 | 291.553 | 0.0032807213550494116 / 0.003691466001328081 | 0 / 292 | 292 / 0 | 0 | 0 | 292 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 292 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 1 | 0.998 | 4.3127027319860645 / 4.3127027319860645 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 1 (100.0%) |

Physical execution owners (from confirmed action feedback): {}.

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 292 | 0.0032807213550494116 / 0.003691466001328081 | 0 / 292 | 292 / 0 | 292 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 292 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 1 | 4.3127027319860645 / 4.3127027319860645 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/292 | 0.0% | no attributable action-effect or objective-progress evidence (292) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/1 | 0.0% | no accepted, applicable guidance influence record (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 142 | 0 / 0 | 16 | 0 | 46.0 | 0 |
| 30.0–60.0 | 150 | 0 / 0 | 340 | 0 | -25.0 | 0 |
| 60.0–60.09194216603646 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `5a36a895d2d44e46a16a4dc654dee508` |
| 1.2 | 0 | 0 | 0.0 | 0 | `b368d82da0c6460fa19bed753c9dc9df` |
| 2.2 | 3 | 3 | 0.0038412291933418692 | 3 | `7a7e9ebdc186485b8fa4604460516505` |
| 3.2 | 9 | 9 | 0.011523687580025609 | 6 | `b359e8a238f7463d869147fd2587f4e8` |
| 4.2 | 15 | 15 | 0.019206145966709345 | 6 | `336b6318c7e4497fb806709db3de6b7d` |
| 5.2 | 21 | 21 | 0.026888604353393086 | 6 | `9de1299337aa4936881b8ff42c703de4` |
| 6.2 | 27 | 27 | 0.034571062740076826 | 6 | `3d56623a7d394d5b8ef0f412161d07ca` |
| 7.2 | 33 | 33 | 0.04225352112676056 | 6 | `2779a342f4b0439b9160728aa8aeb72b` |
| 8.2 | 39 | 39 | 0.0499359795134443 | 6 | `68987b8d68394b73b2510e82c8a945d4` |
| 9.2 | 45 | 45 | 0.05761843790012804 | 6 | `9707a3fc5fcc430aa11bde00f3dae797` |
| 10.2 | 46 | 46 | 0.058898847631242 | 1 | `94f2a79e26314bf6928852b7dd534731` |
| 11.2 | 46 | 46 | 0.058898847631242 | 0 | `2c351279dd814b0f8ceda1fbf6a635e1` |
| 12.2 | 46 | 46 | 0.058898847631242 | 0 | `ba135c913e394ee182732d40f1af5334` |
| 13.2 | 46 | 46 | 0.058898847631242 | 0 | `cbca4b8e9fb140d9afa4e4fbf411ed85` |
| 14.2 | 46 | 46 | 0.058898847631242 | 0 | `4e9ee678c1f34702832d892074906154` |
| 15.2 | 46 | 46 | 0.058898847631242 | 0 | `13549e4e248744c092d14cf5defdd89c` |
| 16.2 | 46 | 46 | 0.058898847631242 | 0 | `eaec270b6a314dd295020691b4a85ee2` |
| 17.2 | 46 | 46 | 0.058898847631242 | 0 | `a4d18f1d0f52440c8ecf796bed843921` |
| 18.2 | 46 | 46 | 0.058898847631242 | 0 | `ae3c0b77939f4b7480980af288d5e6b6` |
| 19.2 | 46 | 46 | 0.058898847631242 | 0 | `fe503e5bbb104b1f9d5246758f87fd4e` |
| 20.2 | 46 | 46 | 0.058898847631242 | 0 | `22eb7458e47f477bad0b36fc1c0aaeb6` |
| 21.2 | 46 | 46 | 0.058898847631242 | 0 | `c43bb2cec4bb4cc687de2661a1aeebd7` |
| 22.2 | 46 | 46 | 0.058898847631242 | 0 | `de097defffbe4a43b0b478141b111890` |
| 23.2 | 46 | 46 | 0.058898847631242 | 0 | `83bbd452363b432397ec3c79e0d8633c` |
| 24.2 | 46 | 46 | 0.058898847631242 | 0 | `f29d1a2767a549e6963798f74cfa1bc4` |
| 25.2 | 46 | 46 | 0.058898847631242 | 0 | `2189c2685a9a45eea76801e1d34bb213` |
| 26.2 | 46 | 46 | 0.058898847631242 | 0 | `39698bc4f52f477e8c91242cc3db82c0` |
| 27.2 | 46 | 46 | 0.058898847631242 | 0 | `e961d27137f5459797317808b4c54fb9` |
| 28.2 | 46 | 46 | 0.058898847631242 | 0 | `3ab6f3d164c342d28c71625fd5a6849b` |
| 29.2 | 46 | 46 | 0.058898847631242 | 0 | `b529d625eacb4aba924e33d290498d2f` |
| 30.2 | 46 | 46 | 0.058898847631242 | 0 | `d3c40a9e648f4df0a869ae8ac9e56ce0` |
| 31.2 | 46 | 46 | 0.058898847631242 | 0 | `0ca5cb9175484574882e6063b023232f` |
| 32.2 | 46 | 46 | 0.058898847631242 | 0 | `998c43a077854ed59acb7c33c226f4dc` |
| 33.2 | 46 | 46 | 0.058898847631242 | 0 | `fdbebcb2604648e09685a188d1a67714` |
| 34.2 | 0 | 46 | 0.058898847631242 | -46 | `3a672df34bc94e7d9c8cfe04507bd4f8` |
| 35.2 | 6 | 46 | 0.058898847631242 | 6 | `5d3ad914549e4b359fc04d09dc91f16a` |
| 36.2 | 12 | 46 | 0.058898847631242 | 6 | `0d8fd4cfb6024845b0809ea44af47c9f` |
| 37.2 | 18 | 46 | 0.058898847631242 | 6 | `af60e97ef43a4aba89213073f1c3e139` |
| 38.2 | 21 | 46 | 0.058898847631242 | 3 | `b1e951198fad440f8ad3d20d76102665` |
| 39.2 | 21 | 46 | 0.058898847631242 | 0 | `5913abb8a6404057b8d84ae7bd4dffeb` |
| 40.2 | 21 | 46 | 0.058898847631242 | 0 | `ba06b4ed28f242058ed6848321dfb15b` |
| 41.2 | 21 | 46 | 0.058898847631242 | 0 | `6ae502223da34a4c85b0a556b43d7d13` |
| 42.2 | 21 | 46 | 0.058898847631242 | 0 | `d706d6801dfd48b9867f61bab8047596` |
| 43.2 | 21 | 46 | 0.058898847631242 | 0 | `ea4f9be4ef4a474da2b3db23aafcc773` |
| 44.2 | 21 | 46 | 0.058898847631242 | 0 | `7a84ad7c09374d5eb8ff24d440858bc1` |
| 45.2 | 21 | 46 | 0.058898847631242 | 0 | `aa2b85b68ea546c3af03539ca20d0f6e` |
| 46.2 | 21 | 46 | 0.058898847631242 | 0 | `f9c569142d784ef39a63cc2587fe461e` |
| 47.2 | 21 | 46 | 0.058898847631242 | 0 | `634702f958fa48009c928d43329da613` |
| 48.2 | 21 | 46 | 0.058898847631242 | 0 | `f6d972d7291e4c9b9d6746380d243781` |
| 49.2 | 21 | 46 | 0.058898847631242 | 0 | `84d0882b928648dcbd6c9898a9fb8101` |
| 50.2 | 21 | 46 | 0.058898847631242 | 0 | `8ff3268fdd624d37b2da74764b2e765d` |
| 51.2 | 21 | 46 | 0.058898847631242 | 0 | `c934ba29f3664f7989bc1561d88966d3` |
| 52.2 | 21 | 46 | 0.058898847631242 | 0 | `051be4920baa4fd8b9a76ca04c233ec3` |
| 53.2 | 21 | 46 | 0.058898847631242 | 0 | `0cbd813fcb3f479fbafc9098e0897a6b` |
| 54.2 | 21 | 46 | 0.058898847631242 | 0 | `31027c66891e4ed6b1c546261934345c` |
| 55.2 | 21 | 46 | 0.058898847631242 | 0 | `19cf212d3c3e4648a007d97f856e0c01` |
| 56.2 | 21 | 46 | 0.058898847631242 | 0 | `93ca0ab0c5bd42d88203730a91ef07bf` |
| 57.2 | 21 | 46 | 0.058898847631242 | 0 | `d84151a332294c19a117bd08983e543c` |
| 58.2 | 21 | 46 | 0.058898847631242 | 0 | `d3a389e921b944a69a88f9814775867d` |
| 59.2 | 21 | 46 | 0.058898847631242 | 0 | `6077c3c959884633a0c9cd93bfb3c15e` |
| 60.0 | 21 | 46 | 0.058898847631242 | 0 | `1047a3c5f5564ef0bc157a66d2239a2d` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=292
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
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 285 | 0 | 0 |

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=285.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### off_line — gcastarter-v2-0-11-offline-restart-codex-60s_r01_01_off_line_off_line

- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:32; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["Space"]}, {"buttons": [], "duration_ms": 33, "keys": ; visual=unclear; refs: 0b92da4332f74e47813468c3bcbd3698
- **1.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["Space"], "release_at_end": false, "; refs: d7cde8995fce455b99c0d65c1496fbf7
- **1.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eee936bf676a455eb8c587c363a70da7
- **1.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:36; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13155076ebd9459fb7b88205c8119ec2
- **2.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9bc2c91a3f9c47e98a4a2ce8a555a80b
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:40; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 76500dfb90cd4dbb948ff392489b52f2
- **2.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 10a1562077b146328ecf5b086a96b11c
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:44; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d57005dc201e49c8abddd3a81bad9a15
- **2.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 85555d21e132418c89cac6f585937111
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:48; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 89b0d0c1a713488baf02251e865e49cc
- **2.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6fa99f7b313e4037926d57570f3d938e
- **2.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:52; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c84b3bfbfa084814bef1057c4b3170e3
- **2.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 279055dfb95c43df9a1d89ab7a233426
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 59a2659769cd45b8a46c7a199ce6ddb5
- **3.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f822e39291e34c2aada69e4cb13b3fd5
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:60; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ed461e600fef45bfac35999788224c5f
- **3.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: adde4ca13c29410b8da21e2f25945c6c
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1f7f48d12a404e3a83a3f8efdbbe61b1
- **3.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d5e3d7225e8540e180af671e53545cf5
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:68; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 86e604b3f806414da6a4d0b30d4c8f8e
- **3.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b05fa47bc00f4a4a87609cda4b453fdd
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 99aa949cc2bc458d9d71d5b8037dc0c8
- **3.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 58fcd0d1c6e14b4b927b17650f8a9543
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:76; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1e696b0892f8490589ba6760dbfe4f2f
- **4.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e166d6c1452419bbfcbd9330dacb6b8
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 032f7dfc05d34d02aa557707e15f0825
- **4.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ef050376acf14e22a24d4d7a55b44ff1
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:84; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f8d0aa1731874e2591d3dc5ce7ec763d
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2941e15ef21444a7ab90c5f471dda997
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 81d4e00d3c594059bd32d29d568e5f51
- **4.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0fd3ce44a52148c8afedc067e85ce9d0
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:92; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2b666ca974034f1fb732b22c3e7ba2d5
- **4.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fa93f3e4799a4458a9c064f7d375067a
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 70acc62e3b3841a9a9dbfae12d493511
- **5.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8aa1238cfcd94ce7bc2c5eafa1a77f1e
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9c9283e583f46778ff215c0c82cdd6e
- **5.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 93edcdba9faf4b18966279e2b0f85273
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: b923f07c20f54140984809aa76fa0206
- **5.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 041e21f345e64ec1acc7d95b257930e6
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3555a6411fd49a58a260659c4793c2e
- **5.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 44caf8ea770342baab25bc62c004cfe6
- **5.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: aa09eddd8dc7463eaff000ff4e22c3c5
- **5.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 467663e0f9df49608761aa52321f5534
- **5.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3e0b66100e54e6b9b387ef76aa90f47
- **6.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9719d49bf4c245748a2fc3dcaa2125ce
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0978577924c24f268386d1a423297d10
- **6.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 32e25250a7dc49d299996812d610ae45
- **6.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 53144d02393549498be67974fbe0e2bd
- **6.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c00ee3463a349b1ae35e4857e67c85d
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e8da3ac1ffba4cbe95522ca2af09f974
- **6.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e35b99ccfa02495c86ee2d856276417f
- **6.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7cfbdd3f2fd54285943f7b9bb3510aa7
- **6.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b50b45f266d6482caf2b339cac2b50e4
- **6.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3a90b70b8b9149679acf15fa3480eb63
- **7.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 639e4d58f70e49eba2673853f8bb09dd
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: da9769d024d04f219198e8869fcccea2
- **7.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d64ed9784204cfd943ac2c9fb5e24da
- **7.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1ac1dad465284074955b937b404baa08
- **7.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 278d2dca21824ece80328aaa0deb82a0
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c9f375675064b16baae2cff238360bc
- **7.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd0a0b04e2da4edaad84d75ab2fa3115
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 22a8241e818c4879a6b74a81872c8841
- **7.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 718162ed7ef2481f9a4c93e00f3978bf
- **7.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:156; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e24160580f04ed9b4c2623439e03704
- **8.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3e0585cf8fe48fcb10e26c1f4201c12
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: de88c3c7adee4b5cbc077ea8b4f2505a
- **8.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a89f695c71134e9fbb9de2ab8d3355bb
- **8.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8138fa48d3764e5b9af22b61c156a785
- **8.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 79137de185a044c798b794342b30d5db
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 264cc8e29b624ef7b7ef9be3398555bf
- **8.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9c0450d7cc7c4abaa5771a7a29e3fead
- **8.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4a165df6e085401daffde31502c66af6
- **8.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 21ed9c56a7e14461aaee6ed1bd369fb5
- **8.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ce641efc7cc846cb83b6eaa5c4ab26a6
- **9.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e683b7b558934959b57f6dc70216935d
- **9.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a7f178a25404946bdd2927ccfa38d09
- **9.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e0bc321774c646d8998d326aea11a136
- **9.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 7816a35e99cb4d3fb85f324ce5187522
- **9.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6d1faec181eb4c6ea57085fa7d883e1a
- **9.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b67713af5a1f4747bad0a418650dda1c
- **9.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 966c217096c5429f95f67b240962b681
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 51db8e4b3651438bbfbdffa0dcd6181a
- **9.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 82506a0b62464314af74ae74dec7046d
- **9.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9f9f5dffd268432da9ba52e28b90f7e3
- **10.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab5a25a49773408984adb09dbddf4d0e
- **10.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a8b4419fb406449190c25bf7f95d8528
- **10.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 79a61769b79e4173a8e1126a6b0235eb
- **10.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5f14dbac9502444fac7f219a5ea0e962
- **10.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f01865ad73af409b818924b06204ae2c
- **10.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 4b28355a706e4956bf3c81a376101865
- **10.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f431051cc7214eb886ca78844fb2b0b7
- **10.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13216aaa4383467a9a4889df9ced085c
- **10.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31b1fd3efa84441ca63afd7ded981c99
- **10.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2ac5857407384a839c8eebce87c5cca7
- **11.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8e4effd351f24df7a722ba3388f8cd04
- **11.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f771f4988bb64de2b835a0eccb107fb4
- **11.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 90ce89753323425284319a84d353139b
- **11.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f9168eaa2eac4bab8b0441bcfe95fc19
- **11.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4e2de2de0eb844d380b72123a7acae92
- **11.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:228; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bb61fe82165c4838ae141527bc223c06
- **11.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 50656a694a4c4f98859078b8e4dd47b4
- **11.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 26f2e2a55cb146039b68df5cb6419f45
- **11.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 21797e0105ac49899a8c9585a84f294c
- **11.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 91cbb66b85204854af9e6b54c8228150
- **12.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a5768b01b22b4f678f12c655e91fe854
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d6c7e49303d246f4bbcb9e3046a72a45
- **12.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 975ee902031c4318bef6280d15711fb3
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ede193ead5e24af89fdd25adbfe4717d
- **12.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eae117a4afd74eec97a61a326aa8f5d0
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8b92a5ebdb4148af85b67a01f66ac8ac
- **12.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8a558c47a3c8401ea4c041914fc90a21
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 389a6b62b6244c2eb40d26880ab7f62e
- **12.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d3beb714de6487abae27b01e1fc9c60
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 965b6c0280f5474085e90421113e4b36
- **13.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e7c0c04f4e9042709c5862dab1f93faa
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 67dd8be3b3d749fa9a0dc3ccefbf6c13
- **13.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 53660b7010bb47f1a651d96e05127cf4
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2dcab4fe487549a8ab8c9c65a3c4ba42
- **13.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 942b48c7f53342a3af0b99050a7e420b
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c0350ed699a0423a918da95e92235749
- **13.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94ed5885a27a4f5188031aef5a7da020
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 7aa8e8e7c8fa441bbc376bb7affcb80c
- **13.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8f5ff1ed85d741429955a7fea7f2b9df
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef0cd03fcf214ded8e4d061e9416497e
- **14.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 10efd3740b654841a849c2b328ae3d6b
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2cef3b3023f34f68a564d90c6f3d2541
- **14.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: abf285da8e5746408d32c89831a6d217
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b742bef88634453295ace523d90b4c81
- **14.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 692d6206357a409687aadf869e4bb071
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a8e2d80693aa4b8baf175eddf19ce061
- **14.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1df875e21e7a4afdbd1971640a1bfefd
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1ccdc99e73004c548ba2f3e7bb548cd4
- **14.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fca7cf9e77294454850c7a8743f13ce6
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3e6a386a9b6e498fa0251cd4a87a6e2c
- **15.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 07940dbe9d314c1eb33e391baeeaed82
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 62b7508e4c7941ed99dee40919ebcae4
- **15.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 603f9605ffa043e787d18c9b2a9539e9
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3a0e579e7c064460a8a34a76bee510ca
- **15.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f533825b5ef04d1aacc8262ecae20830
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 472f0795bb384c149c8eee5dc1c49089
- **15.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a2a711c9dc84282812b88b1b9cc497b
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 03584ab0c1de41bf9052dd64e6862598
- **15.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b6f02e727c3c4f1687662d4200d22397
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e781a412c5d45f486d7e9e810e8fdaa
- **16.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ad457e24c434daa8d1bf86692946e35
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2be5ecbc9bde46378882643cd9482b08
- **16.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c8ab4ff9024b41429a56738926b96356
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6becbe1671c74e3c9dd2455706a6bd1c
- **16.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2cf379cd3a7d45958bbe6f91242e23cd
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e848556809f4402ab17bec3ea3bcb9b2
- **16.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d9dc3c8439f34923a1aac6cf8a854cb6
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ab72cf7ba04d474684b6362e824d0459
- **16.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86de2d4fd955401d8ad28f94954ee239
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 066a9cd8801e4fd2ab0788028f470418
- **17.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 711e490bbba44866855261c6e822ec19
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7f85d511da5646579f5bf829026546c8
- **17.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6827587f03934e19be74459e2fd6705a
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9fa2c616ad0549aeb26923d2fc34c733
- **17.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9401bd56a79c400f8335f2ccf166b8fa
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b40ba1ac1214f41b3f8ba65a3f53461
- **17.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d4c72a3f26d4281af010ba12467dc89
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: b0723f0659ac4af8a3dba5d926e2a3c6
- **17.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 676a30099e69413a9f8b9b49a7a7e774
- **17.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3cb55e18df64d1b9ab96498375f6e7b
- **18.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ded54c6e6784d828cd845364b0afbf6
- **18.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: fda8e124e55341b7940cdd87662a0cdf
- **18.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 40960991109c431aad93c2df6b465b48
- **18.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 99f68e38942d47c6b7df0576ce453e69
- **18.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ff46aaed691476cafb3d9d0da9ff98e
- **18.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: eba1d758340844c79e2262787d0472d6
- **18.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fd073e02802749da83767c364984364e
- **18.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:372; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3cdfb2458e3b49179c3811989a3e4cb2
- **18.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ad1b001acbd34653bb8eeb58d29d87dd
- **18.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8f2f4bdb227c4d94a09335e792e7347b
- **19.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: eeee8058a6f64d6f8c9db28e0db7b94f
- **19.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9fa1b3b4a0bc4820a7772d4bbcefd74c
- **19.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ae74bcbc45874eca8f9105ff1162e997
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a174c8363bae45259b73d5303aa2c031
- **19.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2cbbed554c3b478bb437a509ae1d07fc
- **19.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 18ce65cca4ad4a4c973c12674d9bf52e
- **19.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e01da20ecb22400296015ae4330f7b3b
- **19.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 749a31a3a1eb42d1acb737d409d7441e
- **19.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2e53f88dfce840d29d6466d67cff8bcf
- **19.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4829d0ed8e074a06aa876c4cdfbc521f
- **20.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0277fbaf058e4ffebb39f8c5d0daf22c
- **20.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d769d94ff042463d840628e9427beb51
- **20.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fb325d27c2e24b36930dede164584cf7
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2477b53bc590461588aad3dcfb99f209
- **20.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d7c48cc94b14ba68f05fc2a41aba3a0
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1a6a133f948144df8406f1765eb3ad78
- **20.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 04acf568f4464ad891295bcc4638bbc3
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:412; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 36a1641be17645e188c49bdb538ada32
- **20.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cdac9b924fab427996f53b396c8c10c0
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9cf8ce6553cc403ea4518fe0229c564e
- **21.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 901a42a2b2e14f5ca761557018320045
- **21.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:420; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 80f8f37c45b346bba20e245b8d1d52d4
- **21.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7fe706114e18447e985d307b01db24da
- **21.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 5fa0841f4f4a45e09e58859b7f969f8d
- **21.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6b0f681506f949aeaf4bd58f492891b0
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 80795c935d7a4f239c61db04dbfe3d5c
- **21.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d41f787ce2ee400b8d8ffec02403c18c
- **21.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1d3d15a706154a07bfb59067c3b36bef
- **21.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 87cc28ac6d9a4761bd1c32a5b5ee1bd8
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:436; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7da1fce2d72d4577abaf587c2887be2b
- **22.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e03db7408d054ac0bf38a7c072e9dc6d
- **22.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 72ff7ec61f244acaad7383fa44ae03fb
- **22.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 14533abe769c48b8a4756cc544c33e7d
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2418421664de4b1396ddb52e5f0d17f7
- **22.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c5f7f0a3ac5649a699b198cd59ff4c3a
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c320ebfb886e4d8c84b7a4b3aea32f82
- **22.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4b94b1a965684e96b1702ae5a5ba75af
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 104ae5972d454bb3bb38a97b3192171a
- **22.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 333afcaedff64cbbaaac803c557f751c
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9f394c7bbc26450ea89aa8f0513da67d
- **23.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cfb79e0f53bd4766be5f1566236441ff
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d0328a65d71946cba394f9245cd269d9
- **23.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5721e36576564baeb572b9eefc6b7c6e
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d3ec0cdf2d204a80a2f57b85cf49c789
- **23.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3082b0bcd29a45f9a062c182b512ef0e
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 32b8f117865d456a8aee18b84cb9666a
- **23.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9e269702dcc5408db0f695f862605960
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 723f41f95222490ca261073e19685376
- **23.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c723ff8b8f14432e93a0edb75f3715bf
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: de851f9fd7774e889ec10dc8f8a2bec5
- **24.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1021bf3bbfc9446ebf35787a78de5196
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: b49841697eba4a0dbed5b695563b1555
- **24.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e1878cd3cd00476280a511010058242d
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c21feb6531c149c8a73e841ef3ecf96c
- **24.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2aa0b1b4f3b1467487553f389bf90516
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 834de2f9a2004ce69d1b6a1a97f8085d
- **24.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 558b42d7b7cb47cf9111464258eca80e
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 657ab63a92f144f48945c6af6c003985
- **24.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a85d2d56b70b42b2bda4ee72cf670ac4
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 16340ee2c8634021bc952197775cf188
- **25.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 284c12baa4a0441b8b0701a70812f870
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 94c8045e532a437c810a5017747a207c
- **25.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b72c38e55e364dbea6270fa8900e1771
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a15f9d2d515a4e22992a883b8381844d
- **25.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7ec4cc76ee704950a427376b0dbe9e70
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:508; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50fa36859dbf40ff83d89922390f2464
- **25.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d1bc98cc1c246259ab581f55c01d501
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e16d40b4d865491d9d31081709418fb6
- **25.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cb529eec1e5b4cb8801e7d2fe5112b66
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1e735776e9b24a9289f9607be0b7aec1
- **26.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a847cff43bd4e8fa692d282fbc4b8d4
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 195111cb510a46958f49123724ffeafb
- **26.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 572a3278eb334aaf87ff385e06fe4dad
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:524; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f8191d08d3e042aebd2b045cd5a58f18
- **26.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5cf3d4a654294d519988f2ef1777b4f9
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 118ed4e8118d40c388c48474d4abf7b2
- **26.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bf091a44b65b4bbe9a72cedc75e30403
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:532; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 52251ad6ae48412f80ff0596b6265b82
- **26.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f0c9bd0e74f4e66b444d97c172ea6e2
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2dd60123f7fe4f9a858867abb6f42d2e
- **27.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 82fcec25bf004a06b63ec9975ab1e751
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 859b699c3ebc418e96efdfb7513578c9
- **27.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 58a4d660482043c4affad59d14ba3541
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8cc6623a98ba42d39a7ae6c553ad37e9
- **27.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ea128e78d8624e1ba97cbf8ce30e9262
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e0c975e9b024ef7897e65d72ea2e2c7
- **27.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 002079919ca4459fa12ee212366bf6b4
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ec45dee0ac54443aaddd4eaa46f1efc2
- **27.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0685ede0957c4cc78268be5f427722b4
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:556; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c4e129ea8fcd48d2bd746a853bde7686
- **28.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a652882c08a4ccbb249c685c1a0d5be
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8529962fc44f4890960908901526799b
- **28.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1ccd8c51de0e430c8180dc656062cfdc
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a44421c9ec42474eac0fabcb3bb897f2
- **28.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c23534800ad0429ca96e8da91b0567fd
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a4c1f55f5a3d45daa354a33e4a8495e8
- **28.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 91ce80e51c414104993988f1d2cff87f
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:572; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4548f0b2f339472ea95069779bb29d62
- **28.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f861d74e04d41fbae97d1e0d46d9d52
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6efde7f1ad934076a3b008a43878855c
- **29.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2c3ce9652da24fcb91649f0a2e1507b5
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:580; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 33dd164577d84edebde967c096163f97
- **29.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da8be4c181f24cf3b39ef08c1f1ee2ea
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: bc168f3fbd0b48e7aefe4fe97b7b99cc
- **29.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 81b091a46206418a9da7b0e7e1f093c2
- **29.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 20873c1b66ed4816b1f74973e28ab049
- **29.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2b31b0fd57b44cdaa3d7a5982de70f12
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 4e992c9d9bac44e7afb3d248f78421d3
- **29.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2de2492ecfec404e8354341abbe6232e
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5c89ced0c594ab18de30889bb293d75
- **30.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 583bb6ee3f944b61a906295e43fb89ab
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a447c057a72a4bf3a0cf5d38d7a0d8e2
- **30.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8b84e219ef5342d48c990691547feb79
- **30.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63f902efbe7d4490ac48a2b5d13bbe27
- **30.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 758a67378a0f4c2f83ae563c5491e65e
- **30.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ddaf65631c6847579ca2c0e66d2caf38
- **30.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0171f60819a242749f493f74ad43bf02
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e3e2463a45cf42e292205d3364609331
- **30.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4cf51e331e6349bab53d259cb57b7f72
- **30.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: fada6be94f414f0aa431109d4fc462c5
- **31.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3f7518f50f50433f8fc2232aa107af16
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 44d2a1b09b5e4e24bbe1dbf34a5c7875
- **31.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 813dd92ca3654409bffc7ee30cd8b037
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0432035231ff462a8f4637d7b67a463f
- **31.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bc07db02dbc14400a60f6ca17110c4d3
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:628; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b167dcfa45114414a33f4aad787d945e
- **31.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d64586e5d9a84c36b9d213aad49561e9
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1ca60bb3f1f04f3c903fcf4b5ed71981
- **31.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b3200b261fe04fae848337916ebff4cf
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:636; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eb449db6eaec4f2198886da78778b87e
- **32.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2503d47d8346454ea1e3c0cbafeaae96
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3aa007a2228f4ad38c559792f7ec6411
- **32.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 18c587a6138a489eac4dd13c8dcd6dcf
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ab203cff6a3d4c6f91060a391d757c95
- **32.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a14e6f019b834dd7b03e87360e84b339
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f7901cdd1b7142b69d6a6eb3db39112b
- **32.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cb46b3c8cbb44b1a932bf19a80919473
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e67f56a153724ae1be3cb4d9094ba2e0
- **32.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b20b1679d10c4f54b7f7d941c71fc963
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 449f1a51952f4a32861417e8c5b57f94
- **33.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: dad3621723e54881a40af6669309a91d
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d2a92c642e1453484547cf5c5341e6b
- **33.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5fc8fa6df4ff4b959f681f2f01dfb731
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8be37b27ed6049d995b033ff9f4480df
- **33.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b87acd7f0d0c4dda9a0b9f98a288d9cd
- **33.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c21881be71684ca7930511f1db4890a3
- **33.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f8ce5bcc9d474159b61256aab9781f6c
- **33.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c1788ec06f8e42fb8534df5a425568a9
- **33.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3057a45f6a954deba3019fab8692ba32
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:676; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8832f70fd5c040e6837984248d613a22
- **34.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 88f52a0512104575ae942c9f20874b67
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["Space; visual=unclear; refs: a60b3d91f7a142e781e4ec9274e637f3
- **34.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["Space"], "release_at_end": false, "; refs: f6c21c042b484c35b8db2f64c7747bd2
- **34.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6064dc0611364fa9a3cd60f4aeae9d35
- **34.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c9285224e9f47fe934ca2400f02beff
- **34.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d42f0d351c64eafac7c017e85ebcab8
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 1eafe7ba2d854f23aa0928224ffa5f18
- **34.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28a2aad5bc384cbbbd18d2ea4b763ca1
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:692; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 35.0s; refs: 6302b8625a414cee8a91bbfca73c39d9, ba518949a3094209bb327691a677971e, 64c67c0f75484eb29b00c24603953acc
- **34.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0bd4dce512644ea99ae750eb2bd7889a
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "Space"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: eb564e27ca54468dbd9629216211b112
- **35.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b495719e94a41f5a314770542fcae5a
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:708; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 35.6s; refs: 801c368137aa4ace936137e8ea48d2ba, 359206bdd7214e839be9a909eb0727b3
- **35.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 808cae6c59c94a17a88037e801d9ac68
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 99b9ddcf6f304f429db8190244497589
- **36.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 97f8394c6dae4235b5ca789628fb736e
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:720; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 36.2s; refs: d3fb35f3ee8040e5aa3d16664c82567c, 28c9a98094084b498839e8f8ed9d6c7c
- **36.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a58d9ca3ead44b5a90d224e4f6fa2f95
- **36.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 682d50ae39f5497aa0d2e6d70a42554b
- **36.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowLeft", "ArrowUp"], "release_at; refs: 07e465a673d7448aaa4126cab7e79a4d
- **36.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3359545053ef41aea51b4af477c5d36a
- **36.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:732; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 36.8s; refs: 090e2e52ff104291936cca80df4bf8e5, c87ea6e499754baf96b5a2c62f8fcbce
- **36.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 707bc1e5a4a54100826148a3f4871ce7
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 6cd1cc3ca369438095c451212f1f9a66
- **37.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac3b6956a044422b9c9dfbcde5df788c
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:744; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 37.4s; refs: 1b1f5ed79cd44233a07ac85f5696c316, bbcbe5fb4c4c47adafd80de767eb6330
- **37.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 134b2bc79f024a06bb6102546ec2a207
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: f34da422f6ec4020b0e4a13300164366
- **37.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 64d1b6e489dc445c900399ee19dd9180
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:756; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 38.0s; refs: 97ede38cfac3459e8eb623be71e92305, 1de2d690a2eb49ae9f59dde1554b8c57
- **38.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 56264170199b4921b3c5185ee2dce18d
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: c76ef52ed0f241ac82e960e268b14e0e
- **38.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e7b04dba2b1d4335b30f1decb0975582
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c99f24ed6ffb4a938c16b7a3bc26103f
- **38.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be23f8d8e0f44c0d9e95623d07cb1a52
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0b977032997a45899a804be592535a31
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 03c9c20198e54169923e07d604beb8d9
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 83fe1f80bc664465ba3fb8fa30783664
- **39.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: add7c24aabd4449dacbf43157b24c4d8
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9fbe0228767a4e95af33410024ee1d66
- **39.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b6a3bfa6695844debddfe3fd4bb456f1
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2fe468f1c60c442db72b16f18294c599
- **39.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5af702b1496f47e1aa3f2badea3ea179
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 28a978b671da4d4dadb8e0f59bd7f6ab
- **39.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: da3384dda37b4e768d094502ce3f6f5c
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7018dcc92bb44784a195e27b8557fc60
- **39.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 02eae00c2e724527952eb927de1cda55
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0a28613b134e4c33a9c581ef6a529f25
- **40.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ff45fc3e824640dbb7f7d2bfc8faa0e1
- **40.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: afd6bc94bac345bd896eebc6d00113ea
- **40.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b9cd30151e494f90b27cf8132f08d11f
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a6be3b979d334837966849dd7cf1becf
- **40.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d4cb188577bb418a8506ca1746a20b42
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3705040df054da9bc9f23f60e6b4b5f
- **40.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 997e5bd727e54461b0fa6d1337f06bd8
- **40.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: daed38ea5da54e22a850c82a596a9099
- **40.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 831cf95501d5448f87284bf4f42fe8ca
- **40.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 458051e1416140bfa4e87923edd3b377
- **41.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 504234295a1f4b5a898709a405571704
- **41.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 09a33a0ba161424498434a3237e692c4
- **41.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9514ed3fb16e412ebc56ee2f28bb2e8a
- **41.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 868746a31e5f4d18843eced7128f8949
- **41.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7bc8afa5cf1d47b383dea1f3bcecdd59
- **41.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3fa3ab56521d425aae074c2261235618
- **41.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b7d1810f2d074dab806276f454fa75b3
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 41cc79ef55df42088542d2aab9fe2564
- **41.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d851689971342e3923dc4832fc73414
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 34a60d332a3e4fba9acac36176b6d295
- **42.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4e7131849b6f447cb3239c4293ab1f17
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1b3184278c040079a46004ae09c7a24
- **42.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b7f65326e7cf45b3a2ae22da1349a6dc
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: afffa9298f5541b38e7e2b872dc5cff5
- **42.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3144f17f691141cb834a1f2374192c95
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 88ee70c2d77d466f817cfe7984431456
- **42.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92e4d702ac8c49689c74397c6d0339c3
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2aea0dabe1aa40cf9e0369169976070f
- **42.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a36acbea7ece4dbc8e4a6109495e75d7
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b9950beaef2b4a72b58dcdc3d5c3c62a
- **43.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9fb5bc87d8c349b7ba65f71649b8cfcc
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f6c29608580449c9861fadd16193b6b1
- **43.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: edb48726fd24498d8d57c288aaf08fb9
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 883c904443a54a3dbb4a92c4ecbe04d0
- **43.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e508c6a41a584c9a8909c870af78bb08
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 035ace153a8447daa58b454452c37d79
- **43.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fa8c9008a7f6465ea44db01ff0bc64f8
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9e5cb2b4329e409b875dda76613c1835
- **43.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f7989a6dc14e4f0b860302c20fcc18a9
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: b042b7c6bd4d44dabe1f3318d51d1a99
- **44.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2076d892106b4925a4f3059818cd0c4e
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7561c4d585ae48249a18b0fc1344835b
- **44.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aa8f5b259d9c4b30b8fae6d5b59c6fd4
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 89d94c9311eb4212b34aaf386556bb97
- **44.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7d01f692f0e646cfb025a865521e0e88
- **44.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 53e4db591f734321bedc2aa366a973e3
- **44.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a54d96a4f1de497ca1099317106afbc6
- **44.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 18a13e7796da4b9b94e128ffecc337a3
- **44.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 98a49d36fdd3445080bc0eed4a3286bb
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 935f8b1afd5a42e083a61c962dd14739
- **45.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7fad27490fcf4217b029d21d3df036f0
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: b18540e8e6bc46d68da18da46e266a88
- **45.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 74890cf4df3b410a80e678160d13eeb6
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8075e567cb643fbb6d0d8035adb80ca
- **45.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 40bdf281f2ef4a17acd9fb4cf927717f
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: b16289987e6b40e0b8e07102f9abba86
- **45.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 086dd78556f146a69ea54a8103a1dd1c
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 571bed29d9da4833b79ac9019ca1e3f9
- **45.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8f83e0f1b2544719b60a6a25301908ac
- **45.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1572ef5f8fe340fe95837d8bc253c641
- **46.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a4c44df5111b4d6db0c4240ce2712ff9
- **46.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b667b0fe5b064cccbf7c2c3d8be3666e
- **46.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec7821e48ef64585b0eac5e3af3686eb
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c880b10cd6854d3688aeaa998dfc61d7
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 73464be405e74c55a795bbcfdaeaa199
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b466d1349a6743909570554e4af32500
- **46.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d14dde8e10d044169c0648214bc729e4
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c20579b727cc45e7afea5f45ee6f9ad8
- **46.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3d71d305a36f43009094ec4b3e74bdfd
- **46.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 20923c8965ac4e97b05480a0847662e6
- **47.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e4b6db24c401433e9660f8cc5d68ee4f
- **47.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 66676f12b5dd45099a5675482c91bd13
- **47.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9abb3a914dcc44d9abf5257b5c72e34f
- **47.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 980b9c138d41446c99ae9ab7ac24f2af
- **47.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e2d5b305a8f4484825aefa92a6d5463
- **47.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 012f5dcbbec746e09f6fa4ad2e8575b9
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ef86e69f434947c3ae4ffc8cd37f5881
- **47.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c67fb587b354bd5b34fb7ac8a0d3e86
- **47.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 42df3e1a0f98455ea01d1f7f600e3a05
- **47.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d4a2d900c4554e68a2ecb6ff0b8160c4
- **48.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d005521f6d9c46148dfd6d01653d2e39
- **48.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af3eca2331144d96bd093d41a7be35ff
- **48.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e70e27559d84cb99724ebfc2bd59be9
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a3d6876ec4454920b442a6723cb4a0fe
- **48.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 03e3168edf6249acba0a385825206682
- **48.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 53426778b5784374b2d1f5fec295667d
- **48.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49dbb63036fd49b498521a6287656394
- **48.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: b4469439e6ba4ba68a8a7452bcb15219
- **48.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a3b6674f92194d3aa314a60bde07e6bf
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 839e8bb89efe4c5890a336ecfdcf22e7
- **49.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cf9363ef71e44be785d4e8ddab96b8a5
- **49.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 13acecbf3b194d759349d2c503e4afba
- **49.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 86e3705975664b8390f10e710eeb820d
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0bd148f1027645a09e19f936d7fe03aa
- **49.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a38da1b0dae9481b9698be1d0583c93b
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 7758387430554aaa91a3f4cf313b231b
- **49.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 24c02d1308374c9c98a73586e841a95b
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bebf792f36bb44faa3354a773d68e452
- **49.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c8ad91c849c549a3917ae878dba3740b
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 24545b2c23bb456cb8df6314656649f2
- **50.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a70809fb675849e6a7ce376358dbd5c2
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e69b97622f9f4b5f94c1754663266205
- **50.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 59cb2a892d054411b7af9515c1773367
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 02e2ff47e7334a55810e2d846806de63
- **50.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 15a9a104d4e34a95be16561f8b2295b0
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c41ee905d5c4560b9c5a9284b1fe944
- **50.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e698dc5afb14cb698a1b3946556eda7
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: aa5801ea3cee465483e88db534d970fb
- **50.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7f70def9fb6548fc881eb17810d12f76
- **50.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 99bdb49913b045d891cf50d91bb9215a
- **51.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 622c819ba5484180ac436c4fa0df0034
- **51.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 98c32ca8e2de4221985c7259211bbc63
- **51.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: abdd0a367718492ca34a140e2f58e03b
- **51.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 59d71237146046b792448e445c59fcf5
- **51.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc260d2b999f443c9f7453ba93e486fe
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c6f4567b07ea42e5be2eec79df42672d
- **51.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 017e40c7b46c4c6fa57af45f1501d9b8
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 52990577b628428e9878f23e8b209a07
- **51.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 27a33e6ef8664496ba3c6fe7c758f353
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ff295fa99985455b93fac1bec24b6ff2
- **52.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ce6881ea2fbc434f9181ead975924c33
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1715d488da4b410eb65a2330d85df47d
- **52.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4600fa33cf14421e8c3a00ca7180b7fe
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: b62b08e84708461597eb9bf976090e41
- **52.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8704868a824e417096427f1af1689285
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 91fe4d7841c74d5ab7020e083c50c289
- **52.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a918677836214293b220e4948b4eba6c
- **52.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3563860c68db48f1aa440dca84325593
- **52.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 249d7a69a1064bee81d079895287b940
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39b7d8e050d84a998d72a964e30d471b
- **53.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 52216bcf49ba42c896dae79882ce6dbe
- **53.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2153bf3834034acc955e9904d7cfd8d8
- **53.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e87b6a5bff2742189515bbed2fd6de1d
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c8c705e0e2b4c47b79954f2a0872828
- **53.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 57aa692c2b0847aa863bbd8320df5f86
- **53.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d9a0a080341c4076b52a7d90f6dd4bf8
- **53.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 911fca70ec544904ba6b419090137973
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e5a2576e7f1044bd8daac6ac51df6f6b
- **53.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6dd65db6d64a46fe912496dc2981e4b6
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 97350cbae4c84d42a5d37cb6a9a87db6
- **54.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d943db01a3ce4e20ab078afb5082830e
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f281c08d433413dbf1a15d5426a4f52
- **54.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a5afa8da077b4e38a4e802ac135da7a1
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8742b5abe0074c568c12fe5698055cf7
- **54.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 00ac11708ee4423a897083e14cc50700
- **54.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 88e36797ae9b455c9c6126be4a8d1fd2
- **54.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a0bbdd84edb944c89427d6baac2b89ce
- **54.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: aed44ddedf354b1d9cac9e6aacfdbe66
- **54.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ecdf0ee324d54a1db18897721df72283
- **54.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0ea641c4266747618c85154d7ec18f10
- **55.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9941dd2caf414619991aeacf9dfe97b1
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6bd7d87824ce4684952c900bdb55dca7
- **55.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 651df82adabd43c797f09eceeb5b9270
- **55.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 286c0717f856463f8a637a914f57a4cd
- **55.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9e16debc5674f668941ab669d291ba4
- **55.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: af2b6ba939ff4797ae0eb3dbc112f020
- **55.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 468d8eea233944f4a658da958db6d389
- **55.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f0156b0e4ead47b5b228d0c5de8b8eb5
- **55.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 98a422f23e8e4a04a00c1c1b5a0402f4
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 370417fa48ef413b8a85ee3675a94e3f
- **56.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bfc750048aae44d180c784ec8c19320f
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1169249cb82a4d36b5750e6160a7fdc2
- **56.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f156f8ee8fd42fa83c3152eb5c5338f
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9bab739f0616458ea48d39fdd785ed4c
- **56.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 54d4720da84c4933b3692cc9805d6708
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2fdaee3f6b8416789ec5c3e28aed014
- **56.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4ddaa88631284529874145670b4ff8f9
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: dfe434569a924a23b4abda9cae5ccaf9
- **56.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f1e60a021dbc48c288c3b0c854b21e8b
- **56.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a85fb92d21874234b438653af9b07311
- **57.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b898299041b24e128df35cf12f4046c3
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 89dd4273d91d4a8b9c7744e13ff319aa
- **57.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a6170af94f2241e5b028e201a38138f8
- **57.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 58a760bb3d664efbb6b4fdbbddc12960
- **57.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c8a375a15edc463d9160433437d947e2
- **57.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 500c0a4ec2234baea619066a7e0e363b
- **57.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4235cbd5c2fc4b7eb37173f4fae48921
- **57.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d55463e327a64780b66c9678351a8126
- **57.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 85c26f1ede9142799f264b9dad57d906
- **57.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f367fdd9abac414685f48685ed7fa8d8
- **58.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2ea74c411c504b43984a7a25f4be45f2
- **58.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 99b546ba91f6402687841c4c095e8b5e
- **58.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe37654d84754f9e86f715da56fc4742
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6e3c078c32b94d6d8341fad0e9a17777
- **58.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f5be00006e654eb0bcd69dc62512cf83
- **58.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1a573fb6f6c4339ac2c92a0f53c0dba
- **58.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e43e4be2c55417f810702bd24932bd9
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 36362757d5c7490d8b9d57d23e20a1ac
- **58.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7046257b0fc94679b8bd9c323033b1f0
- **58.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1b25c89f85b4af4bf9607460cfe8a99
- **59.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c5cb0c7e2fd470c9612dfb014a021b1
- **59.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 182a00fa823a42a3a4d583b32f4b414c
- **59.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1f44daf7657d4a8287c8e17dd48d73ae
- **59.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3bf9e7cd1e514c71ac7d230821fac3c8
- **59.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b47cced63adb46c4a1058f14c42396a4
- **59.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a094857240524669b508b0b55252cf39
- **59.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4fd0d2a65354444ca089e506a0d232bb
- **59.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0250edb51cd84f2f8ea7d7ca329dfa97
- **59.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c31a0d82595b4053b313cfb110da809d
- **59.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: abbfa6b197f94bdfa70f7e2c7cbb559e
- **60.09s | G4** Inputs released during interruption; refs: 50a575b0db1c44f894a802b5e83d941a

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 4; Not applicable: 6; Partial: 9; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 0, "incomplete": 1, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 1, "timed_out": 0}

Classification freshness: `current`; classification duration: `55.764s`; investigation duration this resume: `184.242s`; cumulative investigation duration: `184.242s`; per-issue limit: `200s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `1340.733s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| OFFLINE-01 | incomplete | incomplete | 103.42 | 200.0 |  |
| V889-04 | complete | complete | 80.822 | 200.0 |  |

Codex reported 2 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


