# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: FAIL
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Benchmark configuration does not match the declared profile or its duration is invalid.
Value: `{"count": 1, "samples": [{"actual": "gamescaling", "expected": "gpt-6-luna", "field": "model"}]}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "gcastarter-v2-0-11-offline-restart-60s_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.058898847631242, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.058898847631242, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 1, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V2.0.11-GCA-Starter"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 2207, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"agent_kind": "gamescaling", "http_requests": 1, "inference_failures": 1, "model_calls": 1}, "bytes_written": 2320448, "dropped": 0, "dropped_essential": 0, "events": 2145, "finalized": true, "flush_complete": true, "flush_duration_s": 7.043202640488744e-05, "instrumentation_overhead_s": 0.08261324535124004, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 18, "saturation": 0, "serialization_s": 0.03475436521694064, "total_instrumentation_overhead_s": 0.08261324535124004, "trace_bytes": 2320448, "trace_writer": {"bytes_written": 2320448, "dropped": 0, "dropped_essential": 0, "events": 2145, "flush_complete": true, "flush_duration_s": 7.043202640488744e-05, "instrumentation_overhead_s": 0.08261324535124004, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 18, "saturation": 0, "serialization_s": 0.03475436521694064, "total_instrumentation_overhead_s": 0.08261324535124004, "trace_bytes": 2320448, "write_errors": 0, "writer_busy_s": 0.07887274911627173, "writer_terminated": true, "written": 2145}, "write_errors": 0, "writer_busy_s": 0.07887274911627173, "writer_terminated": true, "written": 2145}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.050903, "p95_s": 0.0516, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.003165948475877689, "p95_s": 0.0036650580004788935, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.058632, "p95_s": 0.06, "threshold_s": 2.0}`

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
Value: `{"off_line": {"decision_count": 299, "lifecycle_owner_samples": 299, "lifecycle_samples": 299, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "off_line": {"completed_actions": 149, "completed_execution_ids": {"count": 149, "samples": ["05878dc8487d4ece990ac6ffe7ea0c43", "0752d52e855a4b8db9a85178a760c7db", "07a6e1eb696a4ec9a154671915f0e951", "07aec1f6274c4292b989aab91b578261", "092a601e19d943bc8c2957221c153324"]}, "completed_programs": 149, "completed_without_physical_dispatch": 146, "completed_without_physical_dispatch_ids": {"count": 146, "samples": ["05878dc8487d4ece990ac6ffe7ea0c43", "0752d52e855a4b8db9a85178a760c7db", "07a6e1eb696a4ec9a154671915f0e951", "07aec1f6274c4292b989aab91b578261", "092a601e19d943bc8c2957221c153324"]}, "cpu_opportunities": 150, "cpu_suppressed_by_lifecycle": 150, "dispatched_actions": 3, "effective_actions": 149, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 3, "samples": ["17bf20d4c46a4811850c44df443d58dd", "4fc94962175447b5aebad34cdd34ffea", "83d5442039c64368a7cebc76d6e8e286"]}, "physical_inputs": 48, "selected_action_decisions": 150, "selected_decisions": 299, "selected_execution_ids": {"count": 150, "samples": ["05878dc8487d4ece990ac6ffe7ea0c43", "0752d52e855a4b8db9a85178a760c7db", "07a6e1eb696a4ec9a154671915f0e951", "07aec1f6274c4292b989aab91b578261", "092a601e19d943bc8c2957221c153324"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 149, "started": 150}, "terminal_executions": 149}`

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
Value: `{"deadline_comparisons": 0, "games": {"off_line": {"count": 1, "median_s": 0.0, "p95_s": 0.0}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: off_line: uncertain/unknown 59.600/59.600s=1.000 > 0.500 (uncertainty branch)
Value: `{"off_line": {"fraction": 1.0, "lifecycle_s": 59.599999999999994, "observed_s": 59.599999999999994}}`
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"off_line": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.599999999999994, "observed_s": 0, "program_success_warning": false}}`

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
Value: `{"episodes": {"gcastarter-v2-0-11-offline-restart-60s_r01_01_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 299 | 298.574 | 0.003165948475877689 / 0.0036650580004788935 | 0 / 299 | 299 / 0 | 0 | 0 | 299 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 299 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 1 | 0.999 | 0.0 / 0.0 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 1 (100.0%) |

Physical execution owners (from confirmed action feedback): {}.

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 299 | 0.003165948475877689 / 0.0036650580004788935 | 0 / 299 | 299 / 0 | 299 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 299 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 1 | 0.0 / 0.0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/299 | 0.0% | no attributable action-effect or objective-progress evidence (299) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/1 | 0.0% | no accepted, applicable guidance influence record (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 149 | 0 / 0 | 32 | 0 | 46.0 | 0 |
| 30.0–60.0 | 150 | 0 / 0 | 16 | 0 | 0.0 | 0 |
| 60.0–60.085692270018626 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `9d8b2bf9ea9b43d896ac77d0c2680dce` |
| 1.2 | 5 | 5 | 0.006402048655569782 | 5 | `70bbda62e4cf44c987137868daba5897` |
| 2.2 | 11 | 11 | 0.014084507042253521 | 6 | `135d0c5011124cc793267c4dfd29a2b9` |
| 3.2 | 17 | 17 | 0.02176696542893726 | 6 | `8a741e3f7d6a4c9fbe72c6c667723367` |
| 4.2 | 23 | 23 | 0.029449423815621 | 6 | `60b3dc40298a4282827ce770fbe9f8bd` |
| 5.2 | 29 | 29 | 0.03713188220230474 | 6 | `75728a4a55144c4fbafe33e93a6825ea` |
| 6.2 | 35 | 35 | 0.04481434058898848 | 6 | `0afffc439792450b88f0820b919b24ae` |
| 7.2 | 41 | 41 | 0.052496798975672214 | 6 | `b8cb80fde683472eb85c19252cabc405` |
| 8.2 | 46 | 46 | 0.058898847631242 | 5 | `6fc273fc9d0b4e0e9e4d4c4c5a4e200c` |
| 9.2 | 46 | 46 | 0.058898847631242 | 0 | `71ea6f13dcb74132b1c7ffeeb8fdbcfc` |
| 10.2 | 46 | 46 | 0.058898847631242 | 0 | `f868dfc7ab754278b97627a5abcd8dc8` |
| 11.2 | 46 | 46 | 0.058898847631242 | 0 | `a8725f55bd5c49b2abe56957197a74a9` |
| 12.2 | 46 | 46 | 0.058898847631242 | 0 | `6b1353c4523442cf8bb3bc0227502d11` |
| 13.2 | 46 | 46 | 0.058898847631242 | 0 | `d5d3e3ffc2c64371b743bd1dec470f8d` |
| 14.2 | 46 | 46 | 0.058898847631242 | 0 | `b81ca78d9fd849439335eb3c2259cc4b` |
| 15.2 | 46 | 46 | 0.058898847631242 | 0 | `f565f99be8c64d7fbc4e9afbcdf5c087` |
| 16.2 | 46 | 46 | 0.058898847631242 | 0 | `f1c886ace5884b84976e8c715555ab66` |
| 17.2 | 3 | 46 | 0.058898847631242 | -43 | `6ce6a8c9585f483a951a786fe03c1a4b` |
| 18.2 | 9 | 46 | 0.058898847631242 | 6 | `174eda86f2ad4ac19f5cb7489fd463a7` |
| 19.2 | 15 | 46 | 0.058898847631242 | 6 | `6f089d08590149d7b8627dbe3c8eb69c` |
| 20.2 | 21 | 46 | 0.058898847631242 | 6 | `ab7ab47bd13e45f286ae2ab1c545db0e` |
| 21.2 | 27 | 46 | 0.058898847631242 | 6 | `1ac5a3ec33464945a9a95b02fb51b435` |
| 22.2 | 33 | 46 | 0.058898847631242 | 6 | `abb9151bc5ea48cfaf24a931832451ac` |
| 23.2 | 39 | 46 | 0.058898847631242 | 6 | `d556d1dc846547389a2e0d55f2427f7f` |
| 24.2 | 45 | 46 | 0.058898847631242 | 6 | `a1c24c4290584204930d8ca45ad14293` |
| 25.2 | 46 | 46 | 0.058898847631242 | 1 | `d0863f361f7c449795e8f459c71da57f` |
| 26.2 | 46 | 46 | 0.058898847631242 | 0 | `dc399802012f44cbb78121a116b61ab0` |
| 27.2 | 46 | 46 | 0.058898847631242 | 0 | `70291377e7ec4806a038b1988ea155b2` |
| 28.2 | 46 | 46 | 0.058898847631242 | 0 | `1516acc1b1a040a4a3e2ab9d31fad73b` |
| 29.2 | 46 | 46 | 0.058898847631242 | 0 | `d2b04f11787b4508bac1c617a6496879` |
| 30.2 | 46 | 46 | 0.058898847631242 | 0 | `e30fa788f0a9486eb48ead03aecfbe12` |
| 31.2 | 46 | 46 | 0.058898847631242 | 0 | `cfd26f476e15473f8745dfa9713f0f0c` |
| 32.2 | 46 | 46 | 0.058898847631242 | 0 | `a5840e7f65ab435e963ba993ef4e6d0c` |
| 33.2 | 0 | 46 | 0.058898847631242 | -46 | `8d3dc0289b604cada0b0a419e4847559` |
| 34.2 | 6 | 46 | 0.058898847631242 | 6 | `71cde75d932f48a68fe5a3680d6f2ef6` |
| 35.2 | 12 | 46 | 0.058898847631242 | 6 | `4ec81b2c3e684cff9dac70a416aa9e00` |
| 36.2 | 18 | 46 | 0.058898847631242 | 6 | `46b902591c894371ac0d5a7e2cad121f` |
| 37.2 | 24 | 46 | 0.058898847631242 | 6 | `0c6fc8f35b0649099598e4f55954f96b` |
| 38.2 | 30 | 46 | 0.058898847631242 | 6 | `6bca350c09df419295cc92494c6823a5` |
| 39.2 | 36 | 46 | 0.058898847631242 | 6 | `b8c7fa535c6a47f5a402b434aa563105` |
| 40.2 | 42 | 46 | 0.058898847631242 | 6 | `4b24183a618c41ceb27a17d4764fdfa8` |
| 41.2 | 46 | 46 | 0.058898847631242 | 4 | `52a0f58591694f9b8ed67e8c0e7104d9` |
| 42.2 | 46 | 46 | 0.058898847631242 | 0 | `de92df2f6de4486da031bda01d6b7bf6` |
| 43.2 | 46 | 46 | 0.058898847631242 | 0 | `0ccfc2919c0e4ba1aa0ab8aea15e6526` |
| 44.2 | 46 | 46 | 0.058898847631242 | 0 | `1d3165d39718406690321e8d3daffc27` |
| 45.2 | 46 | 46 | 0.058898847631242 | 0 | `887a759b489a478a886cc776fa5add17` |
| 46.2 | 46 | 46 | 0.058898847631242 | 0 | `ba0e0b37c993435a97e6d1860fc1b0ab` |
| 47.2 | 46 | 46 | 0.058898847631242 | 0 | `bf571f8d1e91489397fde9a028bf5da8` |
| 48.2 | 46 | 46 | 0.058898847631242 | 0 | `a30994b443d04d36b080c6371bafd432` |
| 49.2 | 46 | 46 | 0.058898847631242 | 0 | `2f8620cd34b644199e82d363ea783400` |
| 50.2 | 46 | 46 | 0.058898847631242 | 0 | `4742f7b3896c49d5af08745a5ba2eed0` |
| 51.2 | 46 | 46 | 0.058898847631242 | 0 | `515d79c82fd044abbc770dbc7b25a3ab` |
| 52.2 | 46 | 46 | 0.058898847631242 | 0 | `eb855562be604e7384feb3694ee8065f` |
| 53.2 | 46 | 46 | 0.058898847631242 | 0 | `558157e1fe3543ccbd14fc0c4f6ffcf0` |
| 54.2 | 46 | 46 | 0.058898847631242 | 0 | `3562f285a31e43948572540b2043feee` |
| 55.2 | 46 | 46 | 0.058898847631242 | 0 | `da1d608ecf3b43d6a0af0c8845d7c6bb` |
| 56.2 | 46 | 46 | 0.058898847631242 | 0 | `ae9f5750230d4fd385ce526ee98612b0` |
| 57.2 | 46 | 46 | 0.058898847631242 | 0 | `a54a4179b4944114a6bb0996d261b7b8` |
| 58.2 | 46 | 46 | 0.058898847631242 | 0 | `0cf60caf60cc48c8b2de639ca1bbe11d` |
| 59.2 | 46 | 46 | 0.058898847631242 | 0 | `47f381e441ce47f59fad408190694ac7` |
| 60.0 | 46 | 46 | 0.058898847631242 | 0 | `d144dcbf2cb145878a46819bebfe05ae` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=299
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
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 299 | 0 | 0 |

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=299.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### off_line — gcastarter-v2-0-11-offline-restart-60s_r01_01_off_line_off_line

- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["Space"]}, {"buttons": [], "duration_ms": 33, "keys": ; visual=unclear; refs: 66c08b926f564848a494fb76a1687396
- **0.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["Space"], "release_at_end": false, "; refs: 579506cbcf0e41eab7677a42c647c54f
- **0.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f8a763654daf4499a010f6c8bb9510d4
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:8; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a3f42fa9a7348e0b828b27d5566b855
- **0.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d64d0ef02a5c4d088579717724fccae1
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 98bdff7a354341519707eedd3c43a444
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4a92f7ccd72d45be9388a85d58eba517
- **0.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:16; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae3d36df31d848a68529802e62903575
- **1.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 05a537d6c0ad4fca98e723067dbbb267
- **1.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 7fa2493df5a34909be7870aa5067f525
- **1.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1e68307deaf84ff088d71d2eb08e9d3c
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:24; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 48d914d98f4e4a868efc4f723aae2fdd
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94f62ce916d54a22845dbad2b4913983
- **1.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 49a8d91327d84defa4063c0c4b59405f
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 65d698ece83849b3a6c91cc0d75fb1ea
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:32; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c29a30c69624f729fe0b1ffc60a25d9
- **1.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ed89210bb1294b14ba26c5b7f4526150
- **1.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 465a2197054344318a733807ee4fe701
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ddaae51613f6402e81283db39d691415
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:40; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b808cdd1788c4dbb9cb31eeed16a3ef1
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 36b22c320788414c8435de2424446767
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6d7560af6dbb4b2d9af065f88b7e6275
- **2.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f487be4a05f94a519a7c290b9fea4d9e
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:48; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77c258ed267344aa94da3a859072a7a8
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 551356288bfe40f68b2875ce0d2f5335
- **2.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ebbacb37e2744be9a3783dccdeb12fda
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7ab44a56b12541068d7f765078a2f987
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:56; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b6ad2c56fda44b4be2756f4bcfd3fad
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ead596a7ad664a46854ae3c17190dfa6
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: daa8863b0e064a1d908addb6179b01d5
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 85e4277a68434ffcb98c461e26e7f687
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:64; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0bff760c5a8b4be5b6e9e04f9e7ba10b
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fef0c426b892482ab1a7368b7a88bacb
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: fb2462f9a3cf40448330d1d1509da2a8
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9cfc4342cea14faca50ea55fe0c74a9d
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 17f8b45187aa42b6a9892d9a121d6fd7
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c7cbfe345ea4492eae8e0c492cd10e81
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 36dfee8385014406bb487bd4fc4a7418
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 516912de6a1948f58b1111607d0e4778
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0e37e372a66341c4844982d3b0e92b71
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da4e294e12e0472a8df0e3c5e98e70b2
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2c33ea3c08004899a1072a71b69a2d40
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ead8d7435b564dc0ba676cb19a4edbaa
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b33dc16eea894fe2b306cc74609f71cb
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3c81741c7300499598bb9b21bf067e0a
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a1dda31297ce4975b56db1068beed168
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d9cb19869400452b81c31eebd76edbb0
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2832e82974884356919ee34c75b93274
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd38266130ed44f6ae0d9e0635e44357
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1618cfede9814749bd951dd1e734ba3b
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: be46affd81014c2ba2dd33c4059ef1cf
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 11cf9a6cc8244b78b685e1d9b7202b77
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 10263da70b0a40b08041b9b5257708e6
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1dc1499db8124c57b383d1e72f42f4c8
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 888d4792ced4454d88937223bae2fceb
- **5.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 987be371bff648b3a74388c2be70ede7
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f64a005c7bc4a8e9b7298bf81aa655d
- **5.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1469b943874d4b6681c9b9080cd9dde7
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 26cc7b49cf2a4dceb339f9aecc4ba0b0
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0fbe00af0f194b8fbddaaa7892ae0f91
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12cee1b9b91a4a0eb68386fef5bf821b
- **6.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6bc435333bb24a0ab8d8042aad7c2e73
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f836ca5e4ed848b886b7987cb40fc93d
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8f84240218294cf7afae10abdc7c92e6
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 58a9e159430446ffb7eb725905de0e2b
- **6.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0e1c1b740e204d6695df2706ec848416
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 65982d1f5e414867bdf9e1d7a38d2097
- **6.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: feb5768df4a848c0bf1498746146b743
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d8777cac8e1486d9f98eea560cf2be1
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f6d957d1ae994ea58568bf5a268e252a
- **7.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ca94249b10a443ffb761e8f8d0adf07c
- **7.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f81f8087d77f415c82fc1b81fbbf971c
- **7.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 981b8f41a1904c389a2bf80573a6eef1
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c4ef1c53612f4fc3b0d7beb4b3794a52
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 56e64472308f4c7fadc97720e90dcef8
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8bbc8e48880e477f8b21b62ac3823925
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be8a50106b224287ba4c906d1886f368
- **7.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9ccd6e449dca4772a4b2c8958c0ec4d9
- **8.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6c0cdf2b8a2541cc8d8acb1c36ea48b1
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea8ca9e8f73c431aa094e27d723e8847
- **8.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a8cb11a13dc84a7598a2879980e0d59b
- **8.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 14f2bd25f997423a9769c6a752ff9f6d
- **8.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 37f4de92205948f9af4779fd124d85b3
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9f4117e6db06454eadcd4f489793350a
- **8.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e4c2e270b9d1488bb9d479ed12dae7b0
- **8.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a89ed50ed8da43a39b53ab876514321c
- **8.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fa7394ea6e6d4d4d9502e9af1f16cff3
- **8.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 860cb35cabfa430fb1176b9cc63c186f
- **9.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 743c65cc49f045f9981e918c515fff2a
- **9.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e1c55f9bf01b4008b86a5e426cba8dfa
- **9.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 90e259129d044e689cccb82cc77f421a
- **9.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 359a0628b8214624869d5071ad48b686
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e6caefc2ab149c1bdd5a5bbbf74a4a9
- **9.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 5daab0e92f9c4c39a8edf004bb23852a
- **9.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8c3acf5ec1bb4b01952280f0675c43ba
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fd529b6ef807418f8360679704edaece
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7d42cbcff9e1455cb31dc1a6a87701ed
- **9.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a819ff0566184467b2cb7ec22579e74b
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8b0eeb56f3bc40f2aafd9ad6be1a722f
- **10.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 68b0264cd96a4fc0964ad2fedb8f4889
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cbeee7628cde4c74935c8a12da8512a2
- **10.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0a3bba73c9cc4bc18483919608b5c3ca
- **10.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c302e235cea443ba98f7b5ec22f16686
- **10.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4098e664a3724416905cf0b240c071ed
- **10.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fff6cccae242424c98e1250d3fb8afec
- **10.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 5a02f6c0c58543a9bf02d1abab04b5c2
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8a35ed71c74c43b688c6d706203c89ca
- **10.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c352e47c8f3a488d9c206cd99d9c1e36
- **11.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2625773108c64c65a1c4753f259bdc65
- **11.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 49be52008f70462aaa27cfefbcace953
- **11.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9cf3e8cfdf9e412bbe9a0e27216eb7c1
- **11.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5a8295cde77a45179613e83bdcfb41e2
- **11.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6dc6b9826eb4e92b66a02e00d172007
- **11.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6a22179427db46d5aa1b695a9862d51b
- **11.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 898b3e2d5c75485bbae5021b61f73f16
- **11.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8da4bc71a34440a69ec87f27a6d65032
- **11.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb0f8cd8f89a4166828a96658d56ccb2
- **11.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 5b0c08439aa74d49aa3886d81fcc3b04
- **12.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 119642401c584a979b79e3c439311263
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 790fcec3266d4311b8e8c85110192a76
- **12.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3543eaa41ea446d9b5c62f337058aaa2
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6f3e4a1dc0524389aedb6418c5519c37
- **12.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1163cef5776b47bc8e28d8c32d6d4989
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc8ee593712f44beb2175f3e3ed1dbea
- **12.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8195262c7fcf4118b15b4790979d49ab
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2d8bc6c149eb4d558eae0d43c7b58f48
- **12.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 09498ef404694a5abb5b3e4c21efa4dc
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc6ef7fc8b33498c9655d8a27451e5d9
- **13.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b3157e6875784dbc826f908e8455e16d
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c3bdd6a2cae5436280a80130c27626f6
- **13.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 39af229a5e214d88b7c5c88390c1939f
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c3b96bc5f1241269206852573b9875c
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac609df7203948e89b30bc054fec14a9
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 36a85519956f41e2af0e4fefe7edbae6
- **13.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d51e83e03dee4f8b8871ad24eb150d5f
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 319356b1af014c429edc8da24a9c250a
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c409277ad0664b85bc7b04e0fed58c00
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6f5aa7c035614ebbb627344c990c2ce3
- **14.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b3d98dbf87fd48a4915251b7bcd50c4c
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea812e70913d48659b0d390b9bb3e9bc
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e5758cc0278d4602a77de26717f61466
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8998176a65f348079428d51b814dce96
- **14.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6c7815cdf5a1472b91a88a6c46fb3489
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f167ed4b8ef48a7a8f0dff77576fdef
- **14.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1c27689fb0b14bbb91106ca30fdcbda0
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 4ea63b005a854705932d7f085616bd64
- **14.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 895b2c76de554064beb8529c4b8454df
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 17aa3f8e6d1644e89a4c5b58ee156aab
- **15.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c67aab5f736f4ad78a0c241e820590b6
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 427c63cff6b04dc193f8f0ea330eb6fb
- **15.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fba539ca7a3d4ddc86f4f59dc33fbf7a
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2b6c27d00e344e9810ecbfb8e17c8ed
- **15.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee6fd1466b5c4b6cb42c387a8bd6ec14
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9d994832c26e432fa0be465ea3cbd8e5
- **15.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1c2588a133e84d65af7ca2059b5ca190
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6bda76395ff2412dbbcb71370575d3cd
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 694fd0ad064f475882ce000c6128e51d
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e7c6351c815240b5b224a7929fe4ac19
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f36bc93fee004404b7b502e12955c4e9
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f49116860190495196ff57f37764a436
- **16.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 400eb916be6242db8883aef32be41970
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 743c79031df349e8b07218f5c99aa0e0
- **16.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b5a368fa5a314fae99a44529eb8ce6ad
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fbb5815dccd642a9ba36f570ad490ad5
- **16.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 612042ffb8f446c29b192b0e06e9593f
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["Space; visual=unclear; refs: 4d8385f86c46461babda99315d9bea7a
- **16.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["Space"], "release_at_end": false, "; refs: 7190075b454947f78135d68e6432cc58
- **16.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa6c8b25f67b4beaa576d730609f267d
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3280c5f65d804f4f81b5b9182b708a67
- **17.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d9d8c0e6eedc4212b5b425b142bd2374
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9b6540c0558245e987cd9692de56c6bb
- **17.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 914c90fde7554f3cb592d01cadde988c
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 398b1c193e8740538384ad8d9782d1fb
- **17.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 51f912d819fa4e8ca5a01a9c77692a2c
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 67598dc6a3454b588007ad5f4b10f3ac
- **17.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fedad904d4184855a81a94ee1501c244
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 420d4e772b3440e8bec4ae032c2a3ce1
- **17.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5ac491fe5a58469bafee06266df590b3
- **17.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 20a721ab3b704773a42740d3392a7f91
- **18.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9f4468c4dd05427ebd3f369b15c42107
- **18.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 94a42b18dd57462e9c2b18cfdbe8e5e1
- **18.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d54825174b2447399e71967df413dc03
- **18.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9f36879508174fdf8263746e4832adbb
- **18.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 284eb0bfcedb48e1ba00c9b1bf6237eb
- **18.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 90bb5cd887ea4c1491de93582f7fc9fa
- **18.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0878ab0c7d604db987c7cdb0c43c4a6b
- **18.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 825bac030b2840e0a2e679b20c689d54
- **18.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0c3beea449c5491daf12f8b4b6c19767
- **18.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea7923db71f44e24b9c51a6493e49a86
- **19.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b5eae2eaa1964a6fb5cadb74dfbfd52e
- **19.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 573ca32665f8475a97def3348e029f30
- **19.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 88cca27cba4a4f31944a73540f0ad39a
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f814fb3248d44a6f917ce18e1776587c
- **19.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4cc4e0e5d7a847b786a2cd1f5d8dc5de
- **19.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c5f8d018e6a84947af28971dedfffecf
- **19.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 00fad195d0744fafa3397bb9910a1bb4
- **19.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eec283ca9931460fb624db08e089a9ea
- **19.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4c57e2c16f624f22a1a75b0014f612b8
- **19.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 131fea2aca3540eda9a4d772fdc50091
- **20.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 329faff13ed8479aa42c551a5d7340a1
- **20.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 539c40b8f2b54db0b28f7cfb5ce64782
- **20.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5bec0203a79741aea009d98f5aaa4203
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 11d5d49ef05c4559a7179ee79e844af9
- **20.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 73a8ba150a34429ba871c5ed4db308e1
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bdb7d2922a8f4e268f1e5e208935a2ca
- **20.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33d0499d84184301bb6edc574140faf6
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 020a21e31eae402ca8c5ec892b75212d
- **20.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 08afe5589099457f88d09c67c60d8777
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a5225c905d2b4fb6865b2a8fd163244b
- **21.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f75c93de1e345da87a4b199196148af
- **21.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0cd1cdf3e06c4d6492c0d711b4b44e18
- **21.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 36e1c61367ae4e2a844449ebd0709b36
- **21.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66ca62c070864c77a5faa75bb9211e82
- **21.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 23da050f6b7c4a39b44eb2ba2d371082
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 978f1dd0a20a47588607d95bfa33ed49
- **21.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f8e790ed3b9b4fd093864f27a616bc47
- **21.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9ddcb4b008ff474ea05e7bf628d10d90
- **21.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d3a74c9dd2fc4cdda1291626f8eecec7
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 14b4c2d07bfa4342addb6233ed7e6e33
- **22.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: aec540836c1d4b7a839926fdef1148ff
- **22.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4553c44b6e63432db9957d7b6eec660d
- **22.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 81051ddd069743e284a7ddeaf892fc99
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9eff8ed806aa4b6f9e8f8e70aa3b9a95
- **22.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e66416cc265c4e439ef2fc3950517ea8
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4ffedc2ca28048e19d81f4833bf2e854
- **22.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bd85a3099a304d9d98615b9724f0b8ec
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 29e93057e3394043b760418df641309c
- **22.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3a3ef2d6be12434fa28c46feccc3b5e5
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72216fc9752948b4ba6233ff18c7c216
- **23.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4ceba9dd342e4fcd846442e0721c9b95
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d9b18f7c73924da9ac18a273412ad2ca
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d62f2a5ff3bc4ae1b1406b3f0e88268e
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cb9df4002a534472adf2c2c9d88e130e
- **23.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0101fbf2102949f99dbbc2dc32858cce
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f853c834862040e8927f3146054faba5
- **23.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 917bde1125494c65bdb2a976f7cf6dba
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d54778fc34d4815a72090cc43b0943b
- **23.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f560c8142b124ec98fef0194537e5b64
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 61dd6dbea8dd42968e57925b19061571
- **24.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8d6c02114e5140cfb9f48f8751235477
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: db36f7203a594558ba960061eaf4c7ca
- **24.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc943fb04da94fdcab3b058871d14e8a
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 30dee35f72e14e30bddea8fabc4f0f91
- **24.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0f423844d65b46bb8dc02f3d2275ca8c
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03d08e42d0f647dead43607f2c099573
- **24.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd23a16ab35b4138abb03cdfd8437fd1
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: fe49f0c7e9d5415c8278983de50cfb28
- **24.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 234d37456e37459e991d6d25a66745b2
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1bf12d9809a2493485dedde651108b7e
- **25.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f273d258b9d4ddb85327620cc71fff6
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9777f799bd27437a88afbefa0f8137d2
- **25.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: da6c214fbf3d4cce94b33b00b9d551b8
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ddcace63ae334e9f8a013aa6040c3f52
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7879385ac52c4612b5e8a6e0209e67ca
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2f5e90011b3a4c04ab13e6d252655975
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5b975805ef1a4c2aa599efc2c2a3aa79
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fd9fadd45b9641ee9c41cb062ff222f9
- **25.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 07f2e4e5a2f3471fba2c305501af20b7
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0a0130fb95e44b93a0e9087b09291fb4
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fc46c0919dc84518b973f1ef3f35854e
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fd74222f00054aee95782334a375a602
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b2d2b26836964c79a9384c03b0352671
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3c38a92c0f2d4cfd8cb6f160aaa64de4
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cf03bba0532d41cd91a0ba7b2a56d889
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e597641ce9714f269eb876d87aa88d2b
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a8da9b6ea5a14d25bb31b243511c4311
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 25498ff4c1ea414bba6a06a9cffb9218
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9b4975721aa64c93aa2e96b6bd54473f
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 10d51bea2144429b99dcdd5c28eb5e5d
- **27.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7c869fe4bfe341c19d1d819d61941e53
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: efbd5baf461c45199df8556c360bac62
- **27.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3b0d9d4985c34e309624b6251cb987da
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4dbbd5e9840a40d6848dc179cb657251
- **27.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e9e0e0345a24e91a9f7904e3cb56076
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 5ac6c205155d4b0eb86baf6d14d9e559
- **27.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4db0181d253c47a7ab118bbe4ba36981
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1fc382ccf1754dfc9aaf376e19ddcf51
- **27.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ae80311c575c49b785609075493c71f9
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9f61cf7abf19469eaba1f3ec9c9d15ac
- **28.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5d0d14f9e01b4a1ea306f3ce0c2b6649
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 68463c9c321f4ee0b28a8f8a84e80afc
- **28.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 039c985c14474e15aee81cdc66dbd4b0
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 38ef3c48a0e74307aabd07833ecafea0
- **28.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4a2e712c326f491283480a0583e44075
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d24c2e2992954e09843977f27b0fa72c
- **28.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6ddf13db41646c8befbeca8035762ea
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 05e44499c3fe438ea77f693c109e1e70
- **28.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 310f120219124842a010448f659e8cab
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 485f2e24a999442881b25969da7c053f
- **29.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 80c0b4cb70754bd5904c1990afd048ec
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1581a7b8974449119ed9fc8d45281b0b
- **29.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f9ca407cf4854299b678cec3641a5919
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c09e33577f3940b6962ea766e14887a8
- **29.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc7494980acc444dbf16a2fe32a08cfe
- **29.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6cd3cfb4d38843caa76ca2a74cd35fba
- **29.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4530f7ede3de41cf8eb400d6099cbadf
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b147cf11b2944a0fae5d6800901adf55
- **29.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6a13d401d02e41b897be5385e478781d
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: dea63286b0b347fe8f2ff2127630a779
- **30.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3e7bb114e105430ca6d0d7984d5236ae
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e985fd04cde142b1812a06aac8b68b98
- **30.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a65b1e293763486aaee978b888f8e1bb
- **30.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0d692ef3b4784b54baa57c7b744893db
- **30.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1be36cc6e678482f84b13584349acdcb
- **30.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff9b06eef45c46199966ca6b5e144330
- **30.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe1bc686551b4dc3bc79c17b94ba7ded
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f4eb638768a745a9b7e47d395496d848
- **30.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fc873809692a4455a23da6bef6d2d4e3
- **30.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7e8d6e29893b4f3b9f44f840d8becf26
- **31.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3e949c59c1eb4bd48023695dedec402f
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 66432a1fff4a4c6fa3110cfc5c4b000c
- **31.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9f9e4921f99e434abae681d2a14d0d33
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 567e88c916314454bc5bf00532b11ab7
- **31.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6d5db53724b4b00bd769b0f480aff3a
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6e44c608931147ee968c5ddf368bba13
- **31.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 868a4f4f13134edbb7acac3f9e980c5c
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: da9a5b2d00704a8199001e8100586094
- **31.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 771b598cdb7c4a99acad70a671f33d5c
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3d05e357dd79431cacdf5defadc54706
- **32.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ffae1f7590814063b5ddefd73949b41a
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9b851a51215c42229d3d95e13f5a0624
- **32.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b02a9d3af6134642a1da09bdc8432aec
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 193115c52d3c4c8cacffdf789d811eab
- **32.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 43f92148840e4973b73f21d0567a8395
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f139cd8f09d841fd9d5cdb978c001f1e
- **32.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 500f38b0d72e4abd834c2e7bd7088116
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 70bb588e428f44c4a034ed9d64a121c9
- **32.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0d8203a5e14c41ce8d7c27351e00b283
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c04ea67584e4dccb3dd3885fcdf49b9
- **33.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 82aa9e9ee0594e989b1d0005a2035e9e
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["Space; visual=unclear; refs: 6145a7be662a467dadd91f5cf8128b68
- **33.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["Space"], "release_at_end": false, "; refs: 9d36b63076544f998d15921b6b92a224
- **33.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63e5cbf1ea4e4f5a9b9e6d1bbfdd764b
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e89cab654ff4bf39b16a2982234e9a5
- **33.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 02bd89858fd94d07915a5ea415ddbb35
- **33.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8ac163304e5148b397258ece9c8c4df7
- **33.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 84be15fb6e894d30975068c3aaca8161
- **33.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71fcd2e621a347fe976e746c0962a2f9
- **33.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 521546647bb845e7b8d2a10b0b8628b5
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6e7f6be8a36a4e69ba91a5a3c1b0703f
- **34.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 48b2d92e6eb9403cbeab41fa96a7d7a9
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7a98d9d88bff49ad9db05c2eda176149
- **34.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95514a89c5a74b9785feef644013ee22
- **34.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 134ee86ad30d421d9ff28cf7c0f08e06
- **34.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 08a8dc4cb1f049a9b919d69fc67b8ab0
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3151268a05ff4f119c5cc4a9c99747b5
- **34.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e3008a7c856f41b087d43601563a7766
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 975f3aad3c6440a197e1299f0ba38b1d
- **34.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7010d391ca414dc583589f0bb1c38d5d
- **34.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 37842c7f888c4e2fbc3c03ae1f956526
- **35.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eb32ccb11b564b1a9cdd39e25e9d5602
- **35.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1cc17a7a3601446e8dbed2c56a860b1e
- **35.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 53580028f0164f5dbc4ce48a51564949
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3622d7e610144bf18783ae85ce51e5eb
- **35.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5ef0fb94ce72411f835b6fd924e7aa3c
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 5acfcc920e4541de88382e20de2bae29
- **35.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a563ec60ceb840dbaa8387a9562c0811
- **35.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: db7f7c482fa5497a84ad90f40d191856
- **35.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 22df5f0d8edc4986b203b0c3fbf3b3ac
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2d96cfffe0de4b8eb21519452590a720
- **36.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 37b6baa501d14ea1b18cd6364d6e123a
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b5fa8ef675374b38b67e20fe37fae29f
- **36.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a531c248002c4c23bd1e15152f45699d
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0f0bf09599964f37bce7aeb50620bbe5
- **36.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fdcac6bdab3240b989c1d763ba5f553b
- **36.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 87d5e7e793004018a72ec2ef540718e6
- **36.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75c620004ba142c8bb733c0f38a7957f
- **36.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3ce9d746693c4488a991f08b1aef32a2
- **36.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 75c2e8c019bf4c13a21c80736c393b21
- **36.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09848408b5db49b98609eb089d7ef792
- **37.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9861b05b0d494cf1a0499b6f81938863
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 280561f3302344d59d32e4ecbfe80edc
- **37.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d80f95da28654851ad3b280f2a99b2e1
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7417ba923f5a4656a41a367f82cb0fb1
- **37.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e4d2a283a2cf473caf9b543c358b33c4
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ea5f61b01fe3431eb4ec988b23d5f89e
- **37.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3339b8694f0d4fcaaf4309d939270416
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 99f9545caa3c4fd0a0b122e20961af8b
- **37.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc27436f736d4688b30f0d49859edee7
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9457708fdae549ca8511207811a4634e
- **38.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a9456427811447ce93d5dbc6a9b7a5ad
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a7014c6874d14f3eb4ce8924c6c36571
- **38.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47418bc1e40b4beca2a7fd0efccadb7c
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8f4f17532584485798e3755b9090ee42
- **38.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e2a06e12c5634156adc3671e9f6b2698
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 38f36c03d7654917b6205d5e6ffe3fe0
- **38.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0656a2ae5a5459692aebbda00a7a1ef
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: df92dab9873248938168e299d779f8ad
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f1c2a187a9fa4888a9cb80b6c1c16c21
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dabf10fcc81c4565a97cdfbcac608a9a
- **39.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d713fefcf0b0428fa96dad2bfaaa6986
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 18fb57a965df4af690b92610c3d59f8f
- **39.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 94033af84a2544c19ebdbbc4517a6f23
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7db0f34d73334ea59da08dfe95af0e13
- **39.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 128add4dccc54977b41d3b414307a096
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e03628b0b4f243fc8841601fb0108248
- **39.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 473c553826344f8b8f481f6b7c02aa28
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 235f687c00c14e039fb684a4836fe10e
- **39.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0006c038e4e14540806029a0cc510011
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e7e9a15304eb4565b6fe714106b04698
- **40.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0050c62aa9bf4b3083ef0221e9d83a3c
- **40.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc9e416cb1ed4067815f94050e041e2d
- **40.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 231dee8772c147ad9021f1baf4b4bf57
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 1159f1ee1f314642b9a08d2f70be7ac9
- **40.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 76087a5371a9463d94380d3c80fe338f
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b31a06ead4944d0d8cc5059f37e501b8
- **40.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bfe353693bc24254982ee91c83e065ba
- **40.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 18e981394b6f4a759a811bc2ef7a4471
- **40.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 82affad47dc146c19cffaa3bb636fe03
- **40.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d9d4944de76c42fc8a8d081ca0742df0
- **41.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5cf1a989611f4f269738ab39ea99d34f
- **41.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: fefdae97fd6f4a88ae68d9f6ca0d0ec4
- **41.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0e25b213b6204c89ad0cda010a1eb187
- **41.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 584af3b32bc94bd8b331c97d4cc0d501
- **41.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 486b5f87954d45a9b36c5cd99d2c7801
- **41.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: edbeb90999a8459eb80e7dcf1bd0729b
- **41.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 35701d23899e45519bc40377180f45ba
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d33a547a6d284d8380603ed86211ca92
- **41.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c5f47ba054b94522ba8b2ddb3795c425
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a903b89fc5ec40e585b31804136e63b1
- **42.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 69e29d439b7d4a94921b303b36dba66d
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 737794ea96b545bd82dc45a7a6786ce0
- **42.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f658a922947f426c9244dbc4d5a8b896
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9c96ff8a9b724cccbab38b22261e1daa
- **42.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c1929763a23746a38a558f2d930e6a9b
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8462561772774655adeba0eddece4718
- **42.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4917ef4862384ff79187b575ecd4e428
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 9cdea8cf8ba940e388579678d8dd9571
- **42.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0e7f3a0beda94b5c87842c2d9eb8431b
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5d386ac74a4b44d29eb4b60b0844949a
- **43.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba474922ff30484ab336e12ad7b8ad1c
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 72744c59a32a4981850e8d5b98656888
- **43.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 152ec09c60d14fba80e054ddbe0e76bd
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b0f1c2e858f4d5c84de94752c612918
- **43.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89b479e0421f4e49ba845c4c075a38e3
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ff818e89fee144018667693f14b3118a
- **43.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e38de16393064558b24cc9a1d75a3985
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 701f9793678e4f559dbaa77ff9dca2be
- **43.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77a00de39d0a4c77b7ae4db8586e1dd5
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 488b82c0b2cd48b0838a16efe7a6a7d7
- **44.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 31df79c4d72948708eeea81a496098ff
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 97e31e45d12f463ca943408dd9edb2e1
- **44.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a0a572342d84b72846dd945660af020
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 2f46ba3f1eb841888f584daa63375ae7
- **44.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 02506dc35ede4a0ebec93589fd6aa738
- **44.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 67c9136e05884d5889377e890ea4932c
- **44.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: daaac7e3024b4950b5f03a8f728c76fc
- **44.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 0adb37a2cba444b59ef0633d34de4d7c
- **44.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2d8ef1671adf4af1aad15c8eaecc00ef
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef780aa2ac3d4ffab65c52f40fbbdabc
- **45.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 08b064e4402948c5ac76196b045b7fa4
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 7e7e5f59f5ef49cfac2e17ed9ba7e7a1
- **45.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a3e63db639f2409db1ef0698aad99dc2
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d8c5e129a5e4459bfbbf2b70a87ab45
- **45.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a5bff40e9e534de796001ccad81093ad
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: deead69aac0441bca1c6a9bb5d9eee5a
- **45.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 49f2a4ce468640d196147837b433d928
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c6ead921c928429e9533d502826dbce8
- **45.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 88114955b3f348bc8a85c759a28601a3
- **45.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: fcea93bf75c44dadadb1ceb16cc316af
- **46.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f22b70c541044ac8a91f547886ced018
- **46.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e44fa3b2b2e04fad82b8608317223f3b
- **46.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6544060001fb4cfcac1cd7d0252c3f18
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 58ba692afa454c848f10a736364b6907
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e47825f591e54d24af9ef5a118462edc
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9cc3746a9a6a4422852912474f26d7f5
- **46.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b02d715b566f4c3e9e986cff937fb85c
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 09bbc828415f48ebaab0d8ef7ee686e4
- **46.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 36be3de87941441fb8fed4e65cedbb4c
- **46.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e8cd5d0099004d579a841d72d1f8e399
- **47.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a104d86d184e4206b469558e2d58b431
- **47.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f01a18b91b93424bb2bd44688c79a92d
- **47.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ee79a3cd2d4b49baaa64764909913595
- **47.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63ad86c6fa8a41b486b32bc6364005cd
- **47.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 729d23ddb53a43c1a69ae9331a73dcba
- **47.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 124802bf681f4af287a193aac1599f6b
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0112c89b90004813a44c0d03b5c8ec46
- **47.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0c99df07b02e4972b1349eb8bf94e081
- **47.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8445fc24aac741fd86d7c44295137815
- **47.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e164259ba8b04254aae32bb963568b3e
- **48.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5b5d418a6c8649df9fc6d8fe32463b5b
- **48.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e7b0c8ae8ef347e28eb0e345b75390b0
- **48.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d88dc26689c49aa82f7f95ef6a5c689
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: f3167a00f632446da7136f9b0652b7cb
- **48.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b1257b8d66c4440ea6eef12dc02f8c5a
- **48.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50e2d4140aa04fb092c5bc232940bfdd
- **48.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4679b0498f024e56808d7388cff489e8
- **48.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: fc3c2fb6fe9b477c811628dc8859cd76
- **48.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 17c2d646a06945499db90a895961be07
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 65d029297ac74c5dae7a668fe68b19e8
- **49.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3782ad3c3a764d07a926bb53d1d26ecf
- **49.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 7fcbed01f9574aeb96e44e475c1e946e
- **49.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 214eb3de501d401391ea4717a4cc30b4
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4a8b8d1639b443d296aa8cf4cecbba92
- **49.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c47c3d3a0f4447d19e05038cee304b1d
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 8464ce0fbee84c0786419819305e0d4a
- **49.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a1d73ac423064d22a1fb45eb462d74ef
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc9eced5ede3412180d600753c56e485
- **49.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4bf56a5d56554a98b37df4992e5f8ebf
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: a891b576991d4b9e92ee8c22fbbcf9db
- **50.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cc3e31cffbae45138010aed87967a1d9
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8dc4494b43254c50bb52f36befbbc0b7
- **50.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 63f0679ff7814f31a752a90dbe9e8499
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 155d5999b0f64cb2b77d7453c37eb391
- **50.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fd47e475f1604da3825711cb3f7742a8
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 33d2030963fd4d94ab13ff9d36e825b0
- **50.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 133246a8184e4d4490a0244cfca1e083
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: da2350dacdb3438bb6cfeaa44aa86f36
- **50.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6fb911a759d746558e37b9123e67e3ca
- **50.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fa7c13c408904b51abdade31ac4d6b98
- **51.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5fc3ecfb1694ca5b7978bd4064e4ba1
- **51.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6d18078b9d36469da1be312675bd836f
- **51.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 789252f08c114eaf84d97ddbb33db6b1
- **51.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9ce9d4951e1440518a6117fc6818cd35
- **51.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bf8ff433305f4aa7abddf3d6791bdc73
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 4d13ae3af6884fd9a10ea03fc548972c
- **51.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9e6badce519d473d856cb3144f6f4df7
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6c5722a5a50e48dc9cc395731876faaa
- **51.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 00b0ecd0d233470ea91cbbd10bc72ab2
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 072e2ef3c5784b13a253d5a1bbb985d9
- **52.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4bd2320472a244189227cc11f99350d2
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 780161d666c4497f92771f250240507a
- **52.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 032c0419a2804191a531f67b1b5509dd
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: e182ebeeb8e34ebf99972bb1c2022b74
- **52.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 60051ca3f84442439c680924c59f7349
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1bd8bc95851740de94879a519d2ae359
- **52.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bd44da37f0d7400a843e08058d1ffbd2
- **52.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 86401b5daab24dfcbed2138b781143a2
- **52.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b495309a953144408e52510206ccba16
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47fd0dcd48424ff4adf047405e3eafb3
- **53.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dcb25f9a48734f6485d310d93fc62105
- **53.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 648670524012422fb467ac94bc38b8e5
- **53.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3dbe2d9e0add410ea4f15e629d502375
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b48be0de3a04c8f8ce3672f7e51e319
- **53.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4d3ba76b805144b98bab68f545ac2e71
- **53.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 561044ccb9b744fe930375c89a5146d4
- **53.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 58aa07c415e84cd486216a93a7389dbe
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 56f90f253f6b4288a1ae737cb3b206db
- **53.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a48f0b1f80c427892aa4778ebf42d1f
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 3b1e742f6732433b8374b1a06cdc9068
- **54.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 63345d87a85841d5b97d3b38e345dccd
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f670d30f4bc9492fa8b5ad79d27ebbde
- **54.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 85b41e4a1c684a00bcbc1519452cf204
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 39681d9420d24b5599a0ccd7f326ad92
- **54.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 06055f8e17ca42f0b16e39afda90a4bb
- **54.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 269291b1bf0943ed8fe675f63cb0d54e
- **54.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5262a17069ef4eec94b7c3d9fe9e3931
- **54.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6afddf51662f4a54819507366175bf1c
- **54.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: dbba7b744e85493eb884a9987042672c
- **54.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 140218b6bc724880b6b86d174df7efb9
- **55.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c70a325d6c3b4cbeafa9ee8d7e8870e4
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: c797add760e248bfab2c798053f54768
- **55.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9e7051239e56421dbb97f7ae14d6e1ff
- **55.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1885001d4bec4d6f846e9d6f74045bcf
- **55.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cc5f8a83cf1f45669e54448f83005b93
- **55.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 598598c0b095484b9d672eb2ea20f95e
- **55.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 18f5691ccde7414abf9f115d9e932210
- **55.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 668b30e2d8e146ce964aec683295fa8e
- **55.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 877da6b91e9643d78e3368bf190e8b33
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 10dd2e2d6eeb4aa2834981f5370af4e5
- **56.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5faf718f20814c1d9308717c43101712
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 04ced1a97dba47eebab7645393f6259b
- **56.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5be8dc4418764966b2293786f21e27b0
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 917b857b50aa43adbdd84015adfbf635
- **56.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7240818f8064461c8ed420e669fd1579
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 54204f7563ec4a07ad61d45e4fc133d9
- **56.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38c94afd995c4d528ea761818b8dac8d
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 25d3a7a7e2be4803a715ca6c15d5b45b
- **56.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d8e00bdb2cda4b46a789e5114af17f55
- **56.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c49f7ad12de44980a93158e46a134083
- **57.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0de56f3b13cb4774bbcdfd90831ae979
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 971316971f634b7894ccc6a5e94236e7
- **57.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 780bef2186e6472ca3566776904bd400
- **57.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 37d6fc88980d428e93721ab3c0f366da
- **57.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e82f674ac942439fae467a6c706d90db
- **57.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: d1de9b0350e546cf9862c299d8cca226
- **57.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 441b434c51a04b98b21842909584c51e
- **57.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7f5283413678438196665ccecf39e337
- **57.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8f60423414c4c2eb18a9b50d7355c7d
- **57.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ced1eb7a56d34c7aa1b2d65208a4e40b
- **58.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9fc37ec53c124d69b45deb862c6934cb
- **58.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 95b5cea016c94e46a2522815ab865c4c
- **58.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bf5d5d1c4ff3403fa38a9c08c2fcb075
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: ffd31eaa5d4c4bb8b8f801639aad9dff
- **58.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e025da247493451199e560d52e955905
- **58.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 14d2b9dc2d8344ef8c40f17704ecb8ed
- **58.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b5bd3ffb576c42c6b152fa957da6f84a
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 4e19eed2bd774ac3b2e268e6948f0b17
- **58.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 931da36771b14736a6fe9f45addfbb09
- **58.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f423b0135d744d9894f9b50435d1871b
- **59.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 422b66de2bb64d0d80b81ef4bfbcd9f6
- **59.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 480cb0f347d5423295fb4b108d21a85f
- **59.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1c8a35d70a6c4feb810526cc649aaa7f
- **59.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c2300c879c594241b9b7f90bd5790b34
- **59.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 50f47adaa07246469af0995e3b771cc0
- **59.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6e14b784650c4002b952cab6e27025ce
- **59.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6a5a1f5d25bc4ff384562fbd29cb46cf
- **59.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: caf55d7a5db1499d9aad8cbe881aec50
- **59.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 406175d1db1a4ee39e199cb2bfed7262
- **59.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": []}, {"; visual=unclear; refs: 6e5f5aeed3fc4438a49493b146131ffb
- **60.09s | G4** Inputs released during interruption; refs: 305b5b77b9dd48df9cf9c25e2b101153

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 4; Not applicable: 6; Partial: 9; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `74.147s`; investigation duration this resume: `129.721s`; cumulative investigation duration: `129.722s`; per-issue limit: `200s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `1352.372s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| off_line:long_inter_dispatch_gap | complete | complete | 73.4 | 200.0 |  |
| B-01 | complete | complete | 56.322 | 200.0 |  |

Codex reported 2 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.
