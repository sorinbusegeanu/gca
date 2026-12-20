# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "gcastarter", "benchmark_version": "V2.0.12-GCA-Starter", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["off_line"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "gcastarter-v2-0-12-offline-restart-codex-60s_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.058898847631242, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.058898847631242, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 1, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V2.0.12-GCA-Starter"}]}`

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
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"agent_kind": "codex_app_server", "model_calls": 1}, "bytes_written": 3014175, "dropped": 0, "dropped_essential": 0, "events": 2398, "finalized": true, "flush_complete": true, "flush_duration_s": 8.700299076735973e-05, "instrumentation_overhead_s": 0.10925417515682057, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 74, "saturation": 0, "serialization_s": 0.0383537519373931, "total_instrumentation_overhead_s": 0.10925417515682057, "trace_bytes": 3014175, "trace_writer": {"bytes_written": 3014175, "dropped": 0, "dropped_essential": 0, "events": 2398, "flush_complete": true, "flush_duration_s": 8.700299076735973e-05, "instrumentation_overhead_s": 0.10925417515682057, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 74, "saturation": 0, "serialization_s": 0.0383537519373931, "total_instrumentation_overhead_s": 0.10925417515682057, "trace_bytes": 3014175, "write_errors": 0, "writer_busy_s": 0.08041049796156585, "writer_terminated": true, "written": 2398}, "write_errors": 0, "writer_busy_s": 0.08041049796156585, "writer_terminated": true, "written": 2398}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.051253, "p95_s": 0.0519, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 292, "mean_s": 0.0032866812368523178, "p95_s": 0.00369450100697577, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.059441, "p95_s": 0.0607, "threshold_s": 2.0}`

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
Value: `{"accounting_faults": {"count": 2, "samples": [{"completed_actions": 149, "delta": -7, "effective_actions": 142, "game": "off_line", "issue": "effective action total differs from traced completed actions"}, {"completed_actions": 149, "game": "off_line", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 143}]}, "off_line": {"completed_actions": 149, "completed_execution_ids": {"count": 142, "samples": ["007961bdacd846529add77f232a14e9d", "015b7f7681514dc1818d8ad7aad5201f", "02295546500b433b9e9241b62f5bc16b", "03184c5c982d47809574dd13b288bfda", "03734b769b8644a4b22d1c78a683357b"]}, "completed_programs": 142, "completed_without_physical_dispatch": 134, "completed_without_physical_dispatch_ids": {"count": 134, "samples": ["007961bdacd846529add77f232a14e9d", "015b7f7681514dc1818d8ad7aad5201f", "03184c5c982d47809574dd13b288bfda", "03734b769b8644a4b22d1c78a683357b", "03b7c2895f8847c5805fd0be52083dca"]}, "cpu_opportunities": 143, "cpu_suppressed_by_lifecycle": 143, "dispatched_actions": 8, "effective_actions": 142, "effective_minus_traced_completed": -7, "physical_execution_ids": {"count": 8, "samples": ["02295546500b433b9e9241b62f5bc16b", "4791500b8dd04eb6af73de5b56c72112", "845157c1503a433f810b2daedc293a34", "91120c8c42b941eeafc4905086cbcec6", "b68ba88ba3b64221b89305d0d2095dcc"]}, "physical_inputs": 356, "selected_action_decisions": 143, "selected_decisions": 292, "selected_execution_ids": {"count": 143, "samples": ["007961bdacd846529add77f232a14e9d", "015b7f7681514dc1818d8ad7aad5201f", "02295546500b433b9e9241b62f5bc16b", "03184c5c982d47809574dd13b288bfda", "03734b769b8644a4b22d1c78a683357b"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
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
Value: `{"deadline_comparisons": 0, "games": {"off_line": {"count": 1, "median_s": 12.357131177035626, "p95_s": 12.357131177035626}}, "outliers": 0, "threshold_s": null}`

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
Value: `{"episodes": {"gcastarter-v2-0-12-offline-restart-codex-60s_r01_01_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 292 | 290.995 | 0.0032866812368523178 / 0.00369450100697577 | 0 / 292 | 292 / 0 | 0 | 0 | 292 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 292 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 1 | 0.997 | 12.357131177035626 / 12.357131177035626 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 1 (100.0%) |

Physical execution owners (from confirmed action feedback): {}.

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 292 | 0.0032866812368523178 / 0.00369450100697577 | 0 / 292 | 292 / 0 | 292 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 292 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 1 | 12.357131177035626 / 12.357131177035626 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |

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
| 60.0–60.20726724999258 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `6f2c7051b354436e853cd4bbb65bdce2` |
| 1.2 | 0 | 0 | 0.0 | 0 | `2083aa88d0484c0d8b82c4c0cd15e903` |
| 2.2 | 3 | 3 | 0.0038412291933418692 | 3 | `54face13fef244ff8b3c17e7b53c1824` |
| 3.2 | 9 | 9 | 0.011523687580025609 | 6 | `3569a186c0c5476b83b7b9d6c7ee5d2f` |
| 4.2 | 15 | 15 | 0.019206145966709345 | 6 | `9b5fca8684d547bfafd0ac9b026f233b` |
| 5.2 | 21 | 21 | 0.026888604353393086 | 6 | `06d00655e0f844278dd1de4607e70e31` |
| 6.2 | 27 | 27 | 0.034571062740076826 | 6 | `d2222fffd1c148109b334f1316d1ba9f` |
| 7.2 | 33 | 33 | 0.04225352112676056 | 6 | `60de12b68a4c44f1a19c3fc7ac083e42` |
| 8.2 | 39 | 39 | 0.0499359795134443 | 6 | `9d599a6f9442431ebb2fba7584573b22` |
| 9.2 | 45 | 45 | 0.05761843790012804 | 6 | `df05fca809d547c99cda2d25f72b52e0` |
| 10.2 | 46 | 46 | 0.058898847631242 | 1 | `2d6e71501475455cbc48f34cd8b75cf7` |
| 11.2 | 46 | 46 | 0.058898847631242 | 0 | `a026b9765f4a484fbebb970f2a7b8ed5` |
| 12.2 | 46 | 46 | 0.058898847631242 | 0 | `6168685217b64572baadeaf91ce8204a` |
| 13.2 | 46 | 46 | 0.058898847631242 | 0 | `c661842a40ee41cc82c135b7e1c1546c` |
| 14.2 | 46 | 46 | 0.058898847631242 | 0 | `62d876a9daff40e4accf958a7be81f7b` |
| 15.2 | 46 | 46 | 0.058898847631242 | 0 | `9776284a9182438080dbdee59c149fee` |
| 16.2 | 46 | 46 | 0.058898847631242 | 0 | `4fe55a47564b48ada0d5581ba8d3b5d2` |
| 17.2 | 46 | 46 | 0.058898847631242 | 0 | `2a49b0d835f244bd843e42fc995f6c0a` |
| 18.2 | 46 | 46 | 0.058898847631242 | 0 | `8032c2cbb2e64ff4a3738251cbb94dff` |
| 19.2 | 46 | 46 | 0.058898847631242 | 0 | `7a53c2843da44d79873d2fe6dbab5ec9` |
| 20.2 | 46 | 46 | 0.058898847631242 | 0 | `9384c7e34d234293a06fcad1f4528b1b` |
| 21.2 | 46 | 46 | 0.058898847631242 | 0 | `e104ee94f1dd447da9a88cfac9ed5418` |
| 22.2 | 46 | 46 | 0.058898847631242 | 0 | `b16af2226b8a46df8371213933b27a31` |
| 23.2 | 46 | 46 | 0.058898847631242 | 0 | `64d233997aad40aa8e4197fb84003560` |
| 24.2 | 46 | 46 | 0.058898847631242 | 0 | `1526251f247a4bccbc8f70b22aabd32a` |
| 25.2 | 46 | 46 | 0.058898847631242 | 0 | `7ea6e84c471140049240171d82ee81b4` |
| 26.2 | 46 | 46 | 0.058898847631242 | 0 | `0a0fdd6b0dc74f988b85f39c49561f32` |
| 27.2 | 46 | 46 | 0.058898847631242 | 0 | `6d025fe55b6e4ff6938125703239a6ea` |
| 28.2 | 46 | 46 | 0.058898847631242 | 0 | `140214f66c8042e09bf486a3674c777f` |
| 29.2 | 46 | 46 | 0.058898847631242 | 0 | `e55af4e2847c4a31a0ba74a57e97a4a2` |
| 30.2 | 46 | 46 | 0.058898847631242 | 0 | `bd0d0fccf123482680472ab027577a84` |
| 31.2 | 46 | 46 | 0.058898847631242 | 0 | `95dbc816708f4a8fab3e2a3b45eb3d8c` |
| 32.2 | 46 | 46 | 0.058898847631242 | 0 | `78a05912024445d39ef56114c94491a2` |
| 33.2 | 46 | 46 | 0.058898847631242 | 0 | `7c61619c657f4046a9874419747c5a89` |
| 34.2 | 0 | 46 | 0.058898847631242 | -46 | `e94bbf788f90461b989619db63e1ab70` |
| 35.2 | 6 | 46 | 0.058898847631242 | 6 | `7579af05816a4168b2f1ed69ab0b9342` |
| 36.2 | 12 | 46 | 0.058898847631242 | 6 | `305fff6669de4db88349f618990d24d7` |
| 37.2 | 18 | 46 | 0.058898847631242 | 6 | `c4aaae19bace4fbbbc482a831f713eb4` |
| 38.2 | 21 | 46 | 0.058898847631242 | 3 | `4b7b795af3da4bdf8861de5264d53bb6` |
| 39.2 | 21 | 46 | 0.058898847631242 | 0 | `059d392c6d8b46c388324ba3c38bcfc7` |
| 40.2 | 21 | 46 | 0.058898847631242 | 0 | `da06432fd6334bb99a04fcd9f9f45dca` |
| 41.2 | 21 | 46 | 0.058898847631242 | 0 | `043c489f72a54b67898366301e32d05b` |
| 42.2 | 21 | 46 | 0.058898847631242 | 0 | `8d0699fa55f649048350368b17fbf35e` |
| 43.2 | 21 | 46 | 0.058898847631242 | 0 | `e78e9fa42f9448c5bddeaecce5626e0e` |
| 44.2 | 21 | 46 | 0.058898847631242 | 0 | `5b4fe39e332a4aab84220cf5ab06ae61` |
| 45.2 | 21 | 46 | 0.058898847631242 | 0 | `36a11cfdbb9c4498b2dc5f5477548dc3` |
| 46.2 | 21 | 46 | 0.058898847631242 | 0 | `d8b6ab76670846529501f88d11b83dee` |
| 47.2 | 21 | 46 | 0.058898847631242 | 0 | `055a95841b124820a6713e5073e23cba` |
| 48.2 | 21 | 46 | 0.058898847631242 | 0 | `90d08cdb32814a7198a3bae4b1df2e11` |
| 49.2 | 21 | 46 | 0.058898847631242 | 0 | `192b8b9e146147c386e104b992b9f36b` |
| 50.2 | 21 | 46 | 0.058898847631242 | 0 | `21bcd3f298264ab0a0bc39b2cbf85863` |
| 51.2 | 21 | 46 | 0.058898847631242 | 0 | `fdc2a3179e214873b6cd0145ad01542e` |
| 52.2 | 21 | 46 | 0.058898847631242 | 0 | `8b5cbde9f2eb4e21880ec97d344f0496` |
| 53.2 | 21 | 46 | 0.058898847631242 | 0 | `846cb2ad53fc4eb0bf875003c2fe5142` |
| 54.2 | 21 | 46 | 0.058898847631242 | 0 | `d73df3a4e5e74764b1887e70760cb8de` |
| 55.2 | 21 | 46 | 0.058898847631242 | 0 | `3e089850109a4ec7b780dbd2afd08bcf` |
| 56.2 | 21 | 46 | 0.058898847631242 | 0 | `d9aa75b1b103418dbcc689d55d079684` |
| 57.2 | 21 | 46 | 0.058898847631242 | 0 | `8116ab1c3afc4cfd81bdb9bf9d36d13c` |
| 58.2 | 21 | 46 | 0.058898847631242 | 0 | `e1e8badc87c3461bbe617d14748dde68` |
| 59.2 | 21 | 46 | 0.058898847631242 | 0 | `a26066fa99cc477683c0d5264dd07070` |
| 60.0 | 21 | 46 | 0.058898847631242 | 0 | `f207310f81434a62bb1190fb7351de39` |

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


### off_line — gcastarter-v2-0-12-offline-restart-codex-60s_r01_01_off_line_off_line

- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:32; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["Space"]}, {"buttons": [], "duration_ms": 33, "keys": ; visual=unclear; refs: aa826c8766ce43479d54ac975a148902
- **1.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["Space"], "release_at_end": false, "; refs: 8c8d56bce9734a84abd5d13b7adca143
- **1.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b8f34a57ea8499a8c8816ec1d69c718
- **1.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:36; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 564be62b28e04935903868ac2112bdcc
- **2.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1863ab813b0c445f86909d18c2cce461
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:40; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: af3d82df1adc4433b975d127ab09ed8b
- **2.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ca708cb9f33c4098bfa28441f2dbc23c
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:44; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e810ffca9bb649609c7362b1ffd14fe8
- **2.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 02c9f0ed31724119a54eb3f8d2c7abc3
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:48; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 5f52ac379f10431781fd362e779b87d0
- **2.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 46aefa90ee04472ebf659ec231bf97fc
- **2.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:52; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 43075a37c60a4dcfa6d5ef92eb50175d
- **2.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2dcfae180c049f69ccdf60b6f4b7202
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a5eb5fe80dff4ac490eb88c812f7468f
- **3.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1e0aa4f9c31445dbbd8393247b9e8d55
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:60; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3e0c3a0d65c6461a8bd8d49f906a9b0a
- **3.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6cf26e604c0f49349e3b0c1db3e910de
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 11f0cb2e10c346949a56b78512ea7464
- **3.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fd01f346a4e44bfd9c1fc323c7ab9e30
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:68; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57e63d61fd834a679655865635eb4269
- **3.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7d8617dcff8b4a18a79c3e6371313aa3
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 74901e1602474e62a9bd2eb38f8940cc
- **3.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ce472fbe8eec45c892bf4cbf782f7978
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:76; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e7ad49aae57b4f1395b11b02eadbdfe8
- **4.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f10feeb8513e4aaaa7035164da2ba093
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2969db7dac144dba9c64402ff2c62b68
- **4.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 003d999d4035441bb16d475bca70486c
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:84; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a9e23630d9d4089bff94c80d4b09a86
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 78539205ce8445baaecc52ac7162a3bf
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ab64380f34234ea4bba3c832e97fda5e
- **4.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9ccf85c4474946c48c2a1e1838b76656
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:92; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ce36ebee4154373ad5b592021346e0e
- **4.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 222400980c8546078ead4eafd1cc525b
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3b1d0815ff2240e5b9555dd35a9ebf51
- **5.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 575be98572f64232bb9eb119dacb43ab
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 814b6bf607814fedb38b07a20e71b2e0
- **5.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e8b68474f64a4e69be7d4ae5bc0cad9b
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 484f16b58f81428586affb1cebe6de69
- **5.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 20dbd46ba9ba4291addd42172edc626d
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b20d62964e04dcd87bd39e7904a4431
- **5.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6036635891b482587bfddce472fa982
- **5.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 271fd72abfca48e785335e728055a7e8
- **5.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c9f814b5f4054a069920d61dcb9ff160
- **5.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e89f3903dc2485889e22fb554f80e83
- **6.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a141c9b1adff4f8083cfb92f86318199
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f572a416cca743eeae13b06695e92bc4
- **6.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 95a29cba65a6489a8285e568bd37ef7f
- **6.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a781435c639c4da9a5933ffd144264a7
- **6.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af9ec8ead0224fd69ba13438dbe68150
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 89969ede659e4e78a8466fe63d833ef5
- **6.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a849263623bc4ddabb0ba5ed6c350188
- **6.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7c4060a74504f4695ceab4a3aed65e0
- **6.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6fcd21a6345f4baa992cd5b1a5f586c2
- **6.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1071d16c51604e6f9316f640b75bf231
- **7.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0a22e18f5aa944149a16bc45f6b93024
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8cb57b9e92a641699352c92f71770fd4
- **7.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 874f11b12e7e474aa2b51abaa5acf547
- **7.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1ac742f9452941ae94af0680a16593e5
- **7.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a14e82e2ce534416abcb2b622bda7fd1
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f8d05de921249a3a5fcf6e853527ef9
- **7.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d67e70e3b8534510a55781e6c09689a5
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 291b654aec5e4e07a6790cbc8e346306
- **7.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5de8072fc46f449f988dc47daee1baec
- **7.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:156; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9064788d0b4444c8aeec08816a1ac61a
- **8.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e2395a28f7143d6895042c842f7b1f6
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8823a5b335e2485780e2b69fbef46ccd
- **8.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7eff2e7b047c475d84cf581c6acbaa99
- **8.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cb17eeb4b0884a7b89c14276a8bf3dbc
- **8.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f0c7f51a1c542028827316e19307425
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 7f958ca31b7c4aedb0530aec8427b9d8
- **8.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b9e716880c904c7a9e46e7e5116f838e
- **8.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1fde322773fb49d685db3159d722e128
- **8.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f69760de9aae4756b8f2ecb4ddc57c8a
- **8.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 22683b706d76484c8c4e0353baa93b96
- **9.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 624c975cc4cd4103a3d8d0b090e242bc
- **9.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: da578e43f4ec4cfba03b824cbd2fb696
- **9.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c407e4dfa14548e1839c6c5f8b437174
- **9.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8002461445e944a9927e2f5bbf31f4f3
- **9.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7d20c194ae3c44c19bf4535d874d371d
- **9.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4662799e81a64974a58b20930981b877
- **9.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8b16adf6b700451ea12440d01e5b8397
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1e4e9a49638d4c02af73536b08573c70
- **9.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7e4d52c58c2d4e9cb42e5dd063903cbf
- **9.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b04fe89da2264344a163e224570e85ca
- **10.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d888708f14c4583b364462aada45be3
- **10.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 4dd4bc0c273f443b8122dcd34e295fe8
- **10.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 004eb849f2a34711ae5d023b778a73c8
- **10.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c71a5d40fd34be49fe8689d45dbbf70
- **10.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31654d5616354cc4932f27a503fc55df
- **10.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 7068b93b95d845a49e0dfab42e04f21e
- **10.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8d2956d5f3884ff7b8bd768ad6998f2e
- **10.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4bd79ab626c54c979e1a316b01c4ae95
- **10.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b549477cd27946ed81bf5fdee54712e0
- **10.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ebfc98d2958e485aa4b7fbbe35f43020
- **11.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b8c691bc142d45ec8dc706b35e39c24b
- **11.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aeee669109da4c12b2f0b4794ffbe9f0
- **11.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5b71c90e070547a9b9e9c7997a445873
- **11.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2f4a25c867244eada549735f35f30282
- **11.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 852852d1221f4a0281d97327098a9219
- **11.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:228; action={"params": {}, "tool": "skip"}; visual=unclear; refs: db58b5cd932042ccbe3a0d0050046781
- **11.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92107ed9befa4690b0047ba6d2aec173
- **11.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 5e65ac61cb40498d913f3805972656b3
- **11.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e6b836ab188a46d1bed9fa18b82388dc
- **11.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3773bca971af4bad94888500a5c67501
- **12.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d8c4865aff84189afb8741a404ed086
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 514aed4ed53a49af8d3e2eb57874b577
- **12.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7e35bb964ca34fbf96454da1c7a08151
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3811cd3b5f0f4afa96184f2cdfee862b
- **12.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc9b294866b14930a2e45f8d6134bfcc
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c86f567489ec4ecb8d8aaaf816f6b79b
- **12.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 63e5a127bc1545888d79dae279293986
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 635c1ba23db048d78b3c4955b94e2b18
- **12.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f536bf5a35a44a56ab01239a850c09c4
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e5b5936a09454d30a1257ddb39c5b780
- **13.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c680b03abf934ef397930b843e687d38
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ffcaae606d448efb96c02f3a98be46f
- **13.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 646936dfa1d44262b053e2d10f57f09c
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: bede9e861a38489a9b57209701982562
- **13.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f5797f31518e471f955fa4bcfab68bec
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 02a79c90cbdb4860ad7092eae5b99fff
- **13.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 565cca4e3c844f9a9cb8e8eae7569529
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c5130005087946d4956e577fed15b7c6
- **13.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bff2241d68524b2dbdd71d8a8dfa51f2
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e3985197dfbf432687f12f59fa773b7d
- **14.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 82323c985f98415f85b456376aaee709
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 02169283754d41c381b0cabc71ee0525
- **14.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 344741ae77b340d3a64359b269a720e9
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d2f17930a8104ae58094e27d61fa87ff
- **14.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 198e38548482422689d5d4ed0b332a46
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 68a305b40f544582bac73abfdc3afc21
- **14.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c493538f977a45f19841fdfff7d13647
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c511444f5214f569af96cc8d3ca36ce
- **14.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a415535c8a6b4c0c9222ecab7029b09d
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 011b57b67ee04f4484a740defbc32c28
- **15.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 931326b5b4c14b14a6cb146044df61e6
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e4b01777300b4a498ba4a240a13c1bf1
- **15.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 938e13bee33b4b1ca9b1adcd23187b83
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8552b5aaf26745728087e0aa531bd420
- **15.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 59c1a71178594363b3ac9ef7b9dddd19
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f1cb71647faf460ca253d463dfbd331e
- **15.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 165549c5e6d84035bd65f918a98f14c4
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f2101aed10bb42ad9b1eb28bb5678fbb
- **15.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 35d13e15b4554b3b86dd1ea2e02791a2
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3bf0a3a735744005ab771014b03b5441
- **16.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 791db8ab0fc64d47bdcee3d623dd6823
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 5bf18457e26947d8bd11b663c68e74ae
- **16.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a0a15cffcddd46928f0c416f0e55a2fa
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a5694dc4c984a1d932cf8a8c56d19fe
- **16.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b7ea03dcdcd744e79690a88d4ca622de
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 26f15e1623b44d6d94732469b1ab5a75
- **16.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 91042ac57bc54006adb8531fba7bfd27
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 10afe83e63734159876ebf81dc8ac371
- **16.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 14a65c35bebf42f09f0e5590d6345f6c
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0a9e2db137ba48a58c4fc65f28bda0d7
- **17.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f30aeba341944acda96343b0c61f66cd
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf6fd53175424cc9bc8b0f6cac95f175
- **17.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8b526a5a6634e78bac5779c3280e205
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 22ca25ab47ac4df6b334aa94f7f1a70d
- **17.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: df88f3c9d57140e89fbafd6c567816cb
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: abf1e646b9064bd9b61e828776a23753
- **17.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a6206d8f7a247f8a1344647eef65475
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 4990099342f445eeac1f991f4fd561c2
- **17.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 21b3dab85c664648b31ebbb0291330c9
- **17.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee1392a6930a4af993960d15dc7c469e
- **18.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c21bf6c758ae4415af67d6a714446f03
- **18.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3a1d115b62f14eca9e7e4f3279067c0b
- **18.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f64206e46e44403f99081f129716b7d3
- **18.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 435b1cd5c1b34570b57d4dbf8701490f
- **18.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 23a9a67d336d43979a61927b33fd9751
- **18.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f12908fc5a87462cb6b3c32ed78181d3
- **18.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cb813659285549f5abb1ab10ef8719a4
- **18.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:372; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 803d0a7161b9472092b7f91304abfbd4
- **18.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 05a2d1feb00a46a99648e1144f611d02
- **18.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 020edd7f52d84216838b9dd5b1bcf810
- **19.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 74e43468ac0a4b4ea38a5b47387181a7
- **19.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bb75815aa8fb4b4ba214e1c2ca3b1de8
- **19.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee2515b2497b45048705416664d2b95a
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 12d414afacac4911a33a62f15294be05
- **19.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 97d5b251f21040a1b405d9a6cb311bfb
- **19.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 32192e9a40fd4484b727419a560410a5
- **19.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5110e5bdd5f64f1980d46f9996751578
- **19.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 4631e69be819426ea9e50ed44828f6f6
- **19.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f812f4104caf444581c3c833e8f0c47f
- **19.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe58b0cb6a64420ca076cc4e9ab3fb1c
- **20.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7994bf3d44c142ff86707ceabfb8e51b
- **20.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 372ecd972aa84464868e74eba200caf4
- **20.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c1e6c555e89f483e8c960e4b9a9269f6
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 32ba3721d4fc4de999175f8d108f414f
- **20.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f493d62d48a94fe6a0331d19f881831c
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3549eb2baa3943c7bb6db66f06ac02bc
- **20.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1a0220791d01482c921845941e407eeb
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:412; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aaac4e3994084efea9ff5352d90a6005
- **20.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ee97655dd324c658820490870193deb
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 5c43b542bd0b4b00a8ea491b6c955938
- **21.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bec088df9aaf47f6abc770cb7f770f4f
- **21.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:420; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3dc142957f3c46468412be8503029031
- **21.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a16f1868d31c4dbfa9033fe20bb656bf
- **21.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 556ae632142a48eaa687882a7df9f493
- **21.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b30aa73319ee44ab840e96eff2203737
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e457ee09c544800bd4b9e3083787da0
- **21.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 341b0697b01d4216b191f87f761c1481
- **21.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8cf308621c82472eaf12bd9774268e37
- **21.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 111a02edfd9a4677b93af67270d0f027
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:436; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b00d29693d404581aebfa44fed208908
- **22.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a40c663c481742cc9224325ab2d90358
- **22.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 881a24ea2c174fb0807f94248b54d7f0
- **22.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2e50d6fa49814383a9988f416c05d27c
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 775a96937f054b13aa8a4b19095d9ada
- **22.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c5cae372870f47b7933948dd168af031
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ea0cf3be40f54527abc8d381c7037f86
- **22.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 47d4efc646b14093bffe510d2ef932c9
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec3a1691f69044c28b46c5819967d36e
- **22.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2294f7200dbe4727af8c06b5bc3756a6
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: afc32f931e4d45c09ef54e8a5a607dfa
- **23.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e19050c064d24a8a8f3f6cef694a7915
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 97facaa9fc514963a07a0a7ff5511d83
- **23.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f6407b8ce0745abb98a78ead0111514
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6561bdfa0ecc44cc863a3728bcb8222e
- **23.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 31b6a168cc3f42628b451b51fc68af92
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a0b0c59f653d442685c01b8256bce588
- **23.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 65e98ba27b374c1091e08cdc876d8ba3
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 7f5d2fedb2d24dbd9d7425dcea3f583b
- **23.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 89904721b43744f294df5f07ad4053e9
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ab7242dab9694e2db0a29f686dc65e0f
- **24.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6324b145ca0949fca93229aca21667d8
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 886e8a02e112458b98767ab2d0baa865
- **24.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a231b699e20746ef99f3124bababfad2
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 55094365ca4647b0b1535c2517da0179
- **24.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a7ce355a790d4a18aff8d947db3242d2
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 85e02101c06a444590735de02f39fce4
- **24.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: adb6f5b86d9049209f52e9a7c39ef56d
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b57aae404ee4e3994d027917d41049c
- **24.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 585f84c5e8ec4f3f880dc1d98f29bccd
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9ca5f6dd97f1415cb4a70c3f217947be
- **25.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b5305110773747eab2b50bded6e8799d
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57acb853e2f849adb938edcfe0fc5221
- **25.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c8b38999c9474f4f8aedadd6f776f6a9
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 78bbfd5dd01149dd979515e66808f561
- **25.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3f270ca288e2456b9ea4cb6d8740b460
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:508; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 043ac608eb7a4692a78d142cc6dc441f
- **25.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34cb3903f0d24d1cb3ad84bed297d072
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0ac40141ee0f4376a5e2e3d24f565fa5
- **25.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ab37d943e69646dea8388d1df8aaa90c
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 21136c4c70dd4c5abd091c4312be9426
- **26.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71c097d289704495994a7c64446c4105
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d4b352bf7d4d46da8346be0b320c54b6
- **26.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3ec9ee7a2e3d46d5a9080b952aa50999
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:524; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8623aded7a014691ae8f3d893e3f287e
- **26.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca7f13431e6c4d2a999538f1f31199cd
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a920b33a031c449287afd8853451b1bb
- **26.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 48d9f38826ce48abb5d5e0ccd168933b
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:532; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 84b3c042fb2e4cfaa25e8358977bfd6d
- **26.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 02c9211eab204dfc84072bec7702508b
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 968343ddb0974985b6996318ea594ec1
- **27.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9ffc4998e978481d942f484f8530367b
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8a00106e5ceb4693afbc60a049158979
- **27.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 81624922b0be4ff9ae13ad2a7a9ad992
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ca23058738f04854b04f63ad539b9759
- **27.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 034f32aabc1b410b86b40caf012b0add
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a696f49521748a89b43c5c4d5c5794e
- **27.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3e0443a1eaef45d084c6d9bb43313d3d
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8a1d384ea10f49fab3938b70f33ef189
- **27.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5a8dc87fa13b49c0addf4f16ea1c92cc
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:556; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d1da262603f44acfb937c50b0a666750
- **28.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3995f9d306a44c4b99e29bac4628b42
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 11b12444b0ed46a7bf1cf84f279258cc
- **28.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 374ed37231604ba3a020a0cf3dd7ff94
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a3d3d2ba46fc435d839f3d53e0fd75b3
- **28.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95b16fbdfb57425d8556584b08f57152
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d5ff439f31bd4112b1ba623d2167f574
- **28.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d8b384a5f0a649c2a749d9ee26d6d9ce
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:572; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f3d65c3939849a98838a068522b01e0
- **28.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bfc5d3e98893437e94f3aebc25cf39b0
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 076d6f85c8db4db6a1a4565cbb6f0a1c
- **29.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 426ccd042a9e48ca9798517e1dba9c24
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:580; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe14cd3cbe034cee90ad244b2c968b24
- **29.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 76bc9520f7764f6f8a03f6a83d580e91
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2fd2934a7c4a4fafa82e7b5a18dfd25b
- **29.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4f8ea20a1842428b93cea98cd2c7ab88
- **29.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71901c0a084e4b50a4b086aedfb3e778
- **29.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b69c2366c0444acda91805877d5637f4
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 55c1da2508c0431998146af6c6865097
- **29.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 780dac2f611c4d048a99a0f514bee6dc
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 58c43b3bb3de4377b26de6e2f3b7f0ec
- **30.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 40f2f78034d84d108de6e105d90a95a7
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a33471a344db4f91897d5dac754dc0ec
- **30.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8fd78ccb48fd4c029cd760f1202d4998
- **30.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a435ea2249a42bd970b685c93f4fac8
- **30.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 79aa17c716644abdb4a29170d51ea803
- **30.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0101b3efdbb943279cc9d4a6057cdea6
- **30.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 38bf3496b8a54a12a52c9121b6d2e73b
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac0f5cce7542464c98ecb1572284f94d
- **30.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec2b1439c31842aba297d406b6a71355
- **30.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 57a3765ea8554975b06cb5c2b54fe22b
- **31.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9e2c5ed86fba4dbba82290700b5f4c3b
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1bd9681258c842348fb86a3a3a45d3f7
- **31.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ddbc827893e14750b8f9c5d527eb56cd
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: edbfa16d609544ab83f827c71d3e7368
- **31.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 40e3fa98e61046a987e73a485ed7b15f
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:628; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d80437854f934847addef57fac0f29a1
- **31.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be59c807a0994e67bdf8461da520f413
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1a6ee5e2bc0f4da9a1384c86a397828c
- **31.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1a8130edf88b43a790da237472a3dd8e
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:636; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9fcbce720ff4b60af139413a8f683c1
- **32.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 815d3daf315d48e7b3453cde1d62fc97
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: bb95e86b29194241ae68dc5807dad465
- **32.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3f8daf128ebd49349042b9f6093597b7
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a98c8aecd32f40fcb81be217ed08edef
- **32.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e5976c8c0f74d4f913d8aa608ef6381
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6798f7b4e3bf4244b15efc54f300b94a
- **32.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b757072f178244e38a5b382a4467ba4d
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6badc7cd7d3244fcbfc2e3e8e12f2277
- **32.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 03e2f36c8e2a49b2af4813f53dc35909
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2a62c55b9416489b89c2e11933e6c06f
- **33.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d4f27bccaa5147d1b8996d757456b9f3
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec770f7e787540e786eb01b6544017fa
- **33.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc990fd788fb437b85bf3790638bd68c
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2de37a5188ae4fdeb8a38784f36fbd2b
- **33.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 61b1b293da5c45c4a4b9bc6dd0f3b713
- **33.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac7657ef9a8a40cd959cc55f40f44251
- **33.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 908f63e7fcad4434a76601d81b5026ab
- **33.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: de6c4b3b73864bfb9c147021c0809d53
- **33.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 69601235706b4a53afe6f26ac72417c0
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:676; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ceaac479cce6437993a29eec1b6aa9d5
- **34.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6e38aea83a0454db731a67411037be7
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["Space; visual=unclear; refs: a06ba4ed0e0f4aadb79634f49ab87f04
- **34.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["Space"], "release_at_end": false, "; refs: a0f1802302764e639ec531858ce08fbe
- **34.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 48c2d96ff2fe4537a2a632fe61429d23
- **34.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 693e8dd31360400b83f22ad174143472
- **34.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4fd6bcd39be54b6f828bb352a090430a
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: b0a77b43dd07480089313809da4bdabb
- **34.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3481f2df4cb249189909e4adb828925b
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:692; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 35.0s; refs: c624f3d83e1f4f5faecd0e2c8e4bd7e7, 07f3bc26ce164ffb95552ba1d79c8d54, 9b8561b581554ab18ba05db09beb5c34
- **34.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ea8bdfeaf54a40809cea58d63b44d9bb
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "Space"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: cfe3d85f35ad4b10ade1bfeb506eff01
- **35.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5b8b1197250b42ff995813338200edb7
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:708; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 35.6s; refs: 0558a1844787403eb91cbe097565baf1, 3c7291dc48d0475994dc8afeb6d01ffe
- **35.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ffdf428b9a6e451599a38f3bd77fbeda
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 211ef23771914ba2abbbbea11a8e86f1
- **36.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0173a0653088441d8ee63c0766e8b155
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:720; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 36.2s; refs: 925f4537ef9a4cbca2fc66c1a0bc4ea0, 8677fb32dc134f2084b90eab43b4db51
- **36.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b87581a4a038445ea19cd8a72305208a
- **36.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: f3c035bf7ae042209eed409920f34547
- **36.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowLeft", "ArrowUp"], "release_at; refs: a49a24bfa7b8465bb03ab5c558cfb86c
- **36.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a88c328af33c470ea19c9ff9599d3971
- **36.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:732; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 36.8s; refs: 1f0a6c68475342c5bf90292750e4ba63, 424130f5bfb1440a84f4e8bb12b4402c
- **36.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7452917da3ba4f02b3b69edc704317c5
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 14a092016d974394b90dd07a1b9176d6
- **37.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fd555b8ef073405b9524a47f92020b67
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:744; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 37.4s; refs: ebad72c2bca34000ae603136503d648a, 32deccf35419484eb360c077aa0f1699
- **37.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91f7a319f88f4659aba7fbb6217ec838
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: 6492b880dde6410d91359aef069a550b
- **37.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58156f331e9b46a2a6bd44c911e23964
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:756; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 38.0s; refs: 70bafbbfc824490ab8dde867ece628f8, 57afec7c4ce74b7abd6e2d8cfb075564
- **38.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7860e58a7c12485ca5c1d9d237016bef
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 84edcebfbcce4f0b8a5ed49dfa7a4ddd
- **38.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 56b2c23875dc457185c2c6cf92661439
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57092c75664c4001b12721645553e78d
- **38.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9a134b5b6bc431ebe3f1dd6c12f79ae
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d46757bedbcd4533928614c1c5a26b11
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9a6e6cb13b494fc8bb10587c539b250c
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a100a0c0450e4c86abf4112d78f6aaf7
- **39.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1aa9f94ee49e4115b5da64a3196442d5
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e6a6393f8d3947ac9fd317619a921d88
- **39.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4e87b2e6cd5c42ec877e59227c57de19
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 41ef748041be4132aeb168086e25983a
- **39.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 354075d9f5974e1f9bf01676dcedd237
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: cf61c2197e5f4a0085b53870ecd5b5ce
- **39.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 597d793855de4f9d82a09e69e9af6349
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a7ea086be4db4be4bf4a9bd2955f3994
- **39.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 41bb4ab8fdc242ecab9291df260213e9
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9211435323264060b460ce67a52d6e41
- **40.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 471869cb4fa74b53b013c270fe91c610
- **40.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8dec6a3c048b42e3af17254e5632d134
- **40.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a31f9f0710804639beb9352fa95ba42c
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 46cfe3bf108143fa81ed85fe5c7f835b
- **40.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1a1f6812b26d4afcb622e362d7c6f53e
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 12a9f96e765d4ae7b8c3c3bf433f6b74
- **40.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fa6bb8511d884419920225089bcbc748
- **40.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: bf23a815fc254a42bfa03ca10e17c64d
- **40.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 509774ed881e4e1eaeed357ab1e30c0c
- **40.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 97e8223baf7b47b6aa82c6f742d796d3
- **41.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 057d7326fe7146dbb32f9bcafae72585
- **41.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8fe79b6a766e415088a2aaf129b81e71
- **41.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5470b69a122a4af88c6092d2c3c5598e
- **41.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 85a037e24767480daae2b9b7f9a7749a
- **41.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b1e20868b1944414b0f7794e3d71792a
- **41.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ddbace031da6430da0d88c522032a019
- **41.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d7c4712dcfce457b8777fda12e52cf52
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d9635b71403649248f0eb38864772cfd
- **41.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e0c98aef0245450890a8edb0ee7cc326
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a29b462f174b4e9a80ee9ff23c6988fd
- **42.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 868c60150dd847148f6905d45f4b97bd
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7b7ccd6c8c4471d8b524e1340009335
- **42.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b9ab6ee30504e40bd8544447834d42b
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 737a86ca60ff4abca7baef75cae89262
- **42.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 395725640a814d49b8f71197fe9438b5
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a007071d50a44075843d3dfb5b232925
- **42.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4ecc15e01d04498f9835eeca08c4ac06
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3594d9b2a6b04cac9f5e31fa3ab7646f
- **42.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 03845d2c96b64acba7ddfd36b2a101bf
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b0368a3830f04ab19a333440ae84cc15
- **43.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 628bea9a4fbf4a21be8c858ee8def304
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1eb19564fc01460a937b2e550e915e80
- **43.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c90d14626cde41028c4da53225f0060f
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a78e9adfe47d43a3ab1197d2ca1f9acf
- **43.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c4e005c97bf4f9dbf9d8a55915e35eb
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e868b7a948f8419f90a5b0676dbde02d
- **43.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 88996afe584c4025bf998d2177f308d7
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 699f8e84181b4b81850b92e6142c51ed
- **43.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dfd908e7f0f24a6f98cc9ec5e3c4df62
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e2518c1d72fe4e309ac93eacf2136a33
- **44.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8bd2ff4cd6a04091971208bbaddeff73
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: add57c58b5984301b853502169915a93
- **44.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4c012412e6614635af4cbe4e76dad7cc
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1d17603ca3cf4f279595fb772905e2e7
- **44.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 82eabe7e941e4d77838d0438630fe0c6
- **44.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 659c932f42ed4b32968ae7ed5de97daf
- **44.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f8b2928f77244b2a41e3e4224c3a0dc
- **44.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e0959722123544e6abefcf15f932df11
- **44.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9f2edb41017e473b8dee7f8716919417
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e8f8901e89854fe2b3df82e540aec02a
- **45.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 906ac54a567b471288fc8a0fa577714c
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 83add90be44e49a29899c2098a87b77f
- **45.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0e6b3ea51a074228917fa653a1a1aa42
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7beae781bf044d5aa84518b09d1d9911
- **45.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e10512a998548afbb93ee5df830843a
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 017cf48f65a84e458ae94807e0eb25cc
- **45.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 640501fe6cdd43ffa0f138a30197ef3e
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: edffd0acc3b04c20ad95ff3789719b18
- **45.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 051eeac70cdc4bfe8f82c0ce57f79b92
- **45.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c5fc222f83cb4dbaae5dc74913d052cf
- **46.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f44d9b6410e44224aef2b9eac72a97dc
- **46.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d61d7cd6d05c4b5cad002034b2e84aab
- **46.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4965b087e8a343808b51948b3fd62cfa
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 724188fcf01642cba821991958838b8b
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b87c148433e34795b454aa5540983293
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd801fef465649aa90aefb62c470a3b5
- **46.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e033ccb1576f4e6292200dc799853eb7
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 75cff69226bf4aadacc5bdc39737be7f
- **46.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f2d6f697a5924e498a05b4ed11ad5d3b
- **46.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f54e4a26d4684a3ea742a5a31651653a
- **47.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca52ca5b519c48fcbde8a7a72e656a76
- **47.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f0a8e09112014d2fa32245dedcef2742
- **47.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 24f013d857234c1499ab8fe934825ca8
- **47.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8cad58d6b17c45dd92b98028f325d8a0
- **47.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 827651d6ecfa48198fa49a1591cf7d36
- **47.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 900661c199564908a61122f3df7c69e6
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b9ecf0d25ffb43448520cf595b5009cb
- **47.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 842c84211f1e474f9c791d53443705b0
- **47.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 902661b3aa3c4c8aae45dcc020153c0c
- **47.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f9b9a9cfe496450d95990613695517fc
- **48.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f32cf41f196842c5a167bce232621042
- **48.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca655dfbf46941e4ab2a69c2da91064b
- **48.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb4601f47d154493a2e9423e7505820d
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e7c4dc0ec77b4a6fade269aec8a85c64
- **48.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 334e9d03124347d89c68e0850b8fb50c
- **48.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5928d6f754c488e921b09e78682b570
- **48.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4211830a83884cd6a01839b792943f5c
- **48.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 4d28b81753d448118935167fa79e96f8
- **48.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0d35caafba194fba9a2f4a3094206286
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 54210dc170dc48198b6f2d0e68706bd9
- **49.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bff10f16e1ba4658a3388f0fd8bb923b
- **49.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 22056080a30b425c9fe84f76ce477bbd
- **49.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c419108edf7042bd8c90d8f816c6382d
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7bde7337167f4910a6c91881e03419e7
- **49.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95543df5444b407bb01c485580ca4c13
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a40915f58caf407382cfe338824a0eb7
- **49.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4a0959fcbc7743798302ffcfd3a7506a
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e89e22e553024272a18ac3a80713c530
- **49.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8497f6aed66248848343363fe01aa858
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 00610e29540545808044c3c1b2ccd5df
- **50.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2cfb9817326144759918142a8c575787
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fb8edf8e0b78465f901f6987fa7dd653
- **50.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e1ef485949cf40d6b886b78249edd78b
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 5df9b497a42a4620adc4b5d8ba846f97
- **50.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4919471860d8444d9db4fd0e1f50bed5
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 762cf63e003e4c828247f94f6a67e308
- **50.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9181d552cb5e41e6b9cd374951099c57
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 24e83d57597b4900b9e829eed7425ab3
- **50.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8487b4c947de4109ad790c8c11508c82
- **50.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cff9a9352e334b3eb8385e18f3a4aa34
- **51.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fab8c89338cf432a846ff821a0919f71
- **51.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 829549c907b74e729c53a9eedccfd2be
- **51.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cc897d673aa44b109798ee8c064cb35c
- **51.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2fb0c6720a8b4cf58b48ed0846ac2c1d
- **51.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bcf255def80d44bfa6d7de9d74bd731b
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 95289d4ddaf54a4a9e0d5bed88bfc53d
- **51.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7abe8086528f4de0afe7a9aa1e33725c
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3be7ea5b7f6e4c64b8c309fd922058e2
- **51.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b577ecb1c274bf5a94f3c3f02c2372d
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e8e712f01e3a43b9b5e9e5bb7ca5df02
- **52.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d6e451184bad45cabedd8700495d1d97
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34a76c4efa9c4525b5fa6a4c629c3685
- **52.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6a6d9360754c4dc986ddc127b053d8ec
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2cfe9fce863b45368d05554d5535ca99
- **52.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1baf952fb6a741b297b552c0f48bae6b
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 730bd243b78a46ad9cfd1cde7760e094
- **52.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bde00b729ebe4171b6e41a7f01b4184c
- **52.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a174748483dd486dbee45f54102a25d8
- **52.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 79d1c6ceac4c44058faf1f078cbafd4a
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 21d8839bdc96431c885d0ea207312dd1
- **53.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2490ad035ace45a4a86939b9cd120e7d
- **53.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9fc410bd78a74c7aa6abefcb7b593bfd
- **53.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 531411af97b146cca57175317f022f51
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ba4a9b6fd39446f08d455b763fb23a4a
- **53.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6ce0a0d0a6cd46a2a75c4f946fd89665
- **53.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c259b33f553a45b39972b32efb082e44
- **53.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 26ed86ac1c714d70b2f1776a221f6edb
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cdf722e628e64b61bfc1a7cbcd6d0400
- **53.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 376ae19630454417a6004ac42eefb57a
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 407981f6f9404163b7fa00f3bc61af87
- **54.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2a553a69a93949d2ae67be56f16c4fe5
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2dd2b8d2a0144cf39af7a7e641b0e874
- **54.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 39c3013c4f2f4f5cbbdc44b7f51216bc
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3e6875e981ce493f81d88769b8dae7b9
- **54.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: efa128efd3c84bfd862d0929866e4dcc
- **54.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: df74f07589724627a4c5854580aa1b13
- **54.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 887f5d15270d43c7a6d34d322533bd01
- **54.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 54ee337cc5404148911072981470cd5c
- **54.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 08c3814409794106a48ccb3013e7a33f
- **54.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a1c385cc8f94060a687fd54a71d313c
- **55.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 41b7f034dfd147d5a8232da1e9afad6e
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f23d96989bb14182a0d5a7d5facaa67d
- **55.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fe5d01ade6544037bac2cda354385f8d
- **55.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 278c5e28060c418a9907810657708132
- **55.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8a6347dfc853481c88782b50089e0fb8
- **55.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f1f23cef7c4e4854999682cc3a4a7dd5
- **55.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e649c6519a0b470d8c403e67c55aa659
- **55.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 68677c1cb7a2475b8a062464e9be76d8
- **55.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d4162efbd2642c094f79d7bcc191f08
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c2e675968e244bac853af8f000847873
- **56.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bb96ff4598eb4c6c865755e6d736b08f
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c6b85457d4b4f5691bfdced10769fac
- **56.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b36e114d3344af3b12db96f5efa7879
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: fafc03bf328b425cafcfe4d9732421ad
- **56.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7e7c418fb5db47a0b62294dc286ccaf8
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7b81f28a75944ce1afadd6bdccf5079f
- **56.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89c8ef13e9eb46c0ae59aa1724bbb73a
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: fa6db61cfa8b4509885e7733af6a95b7
- **56.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0fa8c34dcda54f8da9d255832bce1dbb
- **56.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 76df8660c3b4448c88e0b5e8c3c8a746
- **57.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d6625d7146d463ba6b0dabfb6893c86
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: dce3b5d55a7943e68ab5665360938d55
- **57.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cbe26bb319044f9db062e825b3ec9be2
- **57.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f39bc9e5014a44079dc8d595f436a5d2
- **57.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 308fbc3e053f488ca882ebf63052dba0
- **57.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: cc062481a2e946528f37ffbbed5e7a9b
- **57.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2059290ea46447c49f661a682c5afc25
- **57.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 81b09051f0944793a5a25e88a8848963
- **57.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4f933a7b7f2946bcb7c07216174282f7
- **57.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 953f4d2204074cd896fbed5bd2976129
- **58.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 510bad03147f48fba1152b4a34846085
- **58.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 555ecc7523a64704a115c7fe8a540a72
- **58.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b521b3c23f0a49abb8d55cf3b881c21a
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 19fba31d273e4166baf86da8d42233f8
- **58.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 72d3d62cc16e4b08878a8a580a190155
- **58.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eb81c22ab6e9450f879032a960528de3
- **58.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38bccf248851471393b07a7a34e3e642
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 40bb853501034ba288889f18de8fa68a
- **58.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7a8ccd006c1942bd968b01ae71ae6f24
- **58.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6301d307170d453893aaf6f5a32de883
- **59.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b73a60bdc7f64b1abccc7d0bd92b9583
- **59.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d18a25c5b501413faf6cb1a01085cd05
- **59.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 45a00543577d4da497c2df6559ff051a
- **59.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e1c6a8c22d05457ea9e18740c8d15576
- **59.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a8b2503be7114e579414f933d98cee75
- **59.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6f6207e3d05a409786864818265f6a86
- **59.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d49a27e0d7be49cf9f178ac5766e4ea3
- **59.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4553027944184592ba7b8ab948d3196c
- **59.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8f15c3f2c36b499a886b883713c409ea
- **59.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 838004035cf344b7b04f43ed6be1f773
- **60.21s | G4** Inputs released during interruption; refs: 0674c85c8f5444bface5df17ba0c2fc8

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 4; Not applicable: 6; Partial: 9; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `35.204s`; investigation duration this resume: `268.766s`; cumulative investigation duration: `268.766s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1386.83s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| OFFLINE-LONG-DISPATCH-GAP | incomplete | incomplete | 62.894 | 200.0 |  |
| V889-04 | incomplete | incomplete | 77.779 | 200.0 |  |
| OFFLINE-LIFECYCLE-UNCERTAINTY | incomplete | incomplete | 62.893 | 200.0 |  |
| OFFLINE-VISUAL-BEHAVIOR-ASSESSMENT | incomplete | incomplete | 65.2 | 200.0 |  |

Codex reported 4 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


