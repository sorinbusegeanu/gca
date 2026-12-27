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
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v400-blarglike-verified_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0022197558268590455, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0022197558268590455, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V3.7.6-GCA-Starter"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V3.3.121-GCA-Starter"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 3566, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 17189, "http_requests": 22, "model_calls": 22, "prompt_tokens": 100462}, "bytes_written": 2870894, "dropped": 0, "dropped_essential": 0, "events": 3341, "finalized": true, "flush_complete": true, "flush_duration_s": 6.861798465251923e-05, "instrumentation_overhead_s": 0.3139185686595738, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 31, "saturation": 0, "serialization_s": 0.12064929073676467, "total_instrumentation_overhead_s": 0.3139185686595738, "trace_bytes": 2870894, "trace_writer": {"bytes_written": 2870894, "dropped": 0, "dropped_essential": 0, "events": 3341, "flush_complete": true, "flush_duration_s": 6.861798465251923e-05, "instrumentation_overhead_s": 0.3139185686595738, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 31, "saturation": 0, "serialization_s": 0.12064929073676467, "total_instrumentation_overhead_s": 0.3139185686595738, "trace_bytes": 2870894, "write_errors": 0, "writer_busy_s": 0.3126848128158599, "writer_terminated": true, "written": 3341}, "write_errors": 0, "writer_busy_s": 0.3126848128158599, "writer_terminated": true, "written": 3341}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1111, "mean_s": 0.113563, "p95_s": 0.19, "threshold_s": 0.5}`

### R-02 — Decision latency: WARNING
Expected: Decision latency stays within the configured threshold.
Observed: 73 latency samples are invalid or exceed 2.000s.
Value: `{"count": 153, "mean_s": 2.7453927739289, "p95_s": 7.958097530063242, "threshold_s": 2.0}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `254fde667cd048f6a4e98e4271492ac3` at `24.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `153598bda9d94af1b9ddfeb11d074e4f` at `27.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8a386a137db44d898b8d6c9a16725d29` at `30.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9979eae361a14bb4b53e7c924eb7855e` at `32.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `721eb82838504a05b0274857f52965d3` at `33.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f81cf518e0444c028a9b7262a3ad7c9a` at `34.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fa6bbce9cfc448c6bf8c950a2ad83ac6` at `36.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b7c0c871061e46729ba3c674adf3b540` at `37.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `44bf8cd452b14909b20a872d7bf50f33` at `38.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `db2d5a168990437e9cdd4d8c92921427` at `40.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `01c17bc13a704fe28af7244894815eee` at `41.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3ba8b4bec19641c5895a7c1a9d831b19` at `43.8s`.

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1111, "mean_s": 0.1627, "p95_s": 0.3084, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 129, "trace_errors": 129}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0c66afd7f0b345719a6eaa72a10355ca` at `8.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7b971efb022e4ca1bb673170e6e309f6` at `8.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `198b9bbab2564e4281839d3e100ac783` at `9.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7349390eda82449093ac4f2306088ebb` at `9.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `52839a68d639481f916cf9bc8318c41b` at `10.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a27ba36204044492ad20e0bfdbbfc5b1` at `11.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fc85224ea7a1480cb750c6ad948017a2` at `11.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c8cba61eb49f44ca927764416b7648aa` at `12.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `66e91b5f83714d639349acbba061597b` at `12.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `32833b5b906f45d2a1a77fb1d3091ffd` at `13.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fc8415c61e994cd9b6e873424d546ac5` at `14.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4f745fad92384be8bdaf9e854b112024` at `14.6s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 19, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 1, "post_episode_parse_failures": 0, "submitted_requests": 22, "successful_responses": 19, "valid_empty_actions": 0, "valid_empty_requests": 0}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 1, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 22, "responses": 21, "unmatched": 0}`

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
Value: `{"blarglike": {"decision_count": 153, "lifecycle_owner_samples": 153, "lifecycle_samples": 153, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"completed_actions": 77, "delta": -1, "effective_actions": 76, "game": "blarglike", "issue": "effective action total differs from traced completed actions"}, {"completed_actions": 77, "game": "blarglike", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 76}]}, "blarglike": {"completed_actions": 77, "completed_execution_ids": {"count": 76, "samples": ["0150f1b0b32d42b3b4d88ff5ac039537", "01c4d01ed808445584560d2c2b29a39f", "0255e84d70134974a0e93325e252eb11", "04a4d582c7044c1dbca33f0cea5b0849", "05d7b3f1591a46c88f5d71a4a574fe10"]}, "completed_programs": 76, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 76, "cpu_suppressed_by_lifecycle": 76, "dispatched_actions": 76, "effective_actions": 76, "effective_minus_traced_completed": -1, "physical_execution_ids": {"count": 76, "samples": ["0150f1b0b32d42b3b4d88ff5ac039537", "01c4d01ed808445584560d2c2b29a39f", "0255e84d70134974a0e93325e252eb11", "04a4d582c7044c1dbca33f0cea5b0849", "05d7b3f1591a46c88f5d71a4a574fe10"]}, "physical_inputs": 220, "selected_action_decisions": 76, "selected_decisions": 153, "selected_execution_ids": {"count": 76, "samples": ["0150f1b0b32d42b3b4d88ff5ac039537", "01c4d01ed808445584560d2c2b29a39f", "0255e84d70134974a0e93325e252eb11", "04a4d582c7044c1dbca33f0cea5b0849", "05d7b3f1591a46c88f5d71a4a574fe10"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 76, "started": 76}, "terminal_executions": 76}`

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
Value: `{"deadline_comparisons": 0, "games": {"blarglike": {"count": 21, "median_s": 8.509734268998727, "p95_s": 16.82599729206413}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: blarglike: uncertain/unknown 244.800/244.800s=1.000 > 0.500 (uncertainty branch)
Value: `{"blarglike": {"fraction": 1.0, "lifecycle_s": 244.8, "observed_s": 244.8}}`
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 244.8, "observed_s": 0, "program_success_warning": false}}`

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
Value: `{"episodes": {"v400-blarglike-verified_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 153 | 18.612 | 2.7453927739289 / 7.958097530063242 | 0 / 153 | 153 / 0 | 0 | 0 | 153 / 0 | 76 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 153 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 22 | 2.676 | 9.403639857601817 / 16.82599729206413 | 19 / 2 | 0 / 2 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 2 (9.09%) / 20 (90.91%) |

Physical execution owners (from confirmed action feedback): {"gcastarter_cpu": 76}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 153 | 2.7453927739289 / 7.958097530063242 | 0 / 153 | 153 / 0 | 153 / 0 | 76 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 153 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 22 | 9.403639857601817 / 16.82599729206413 | 19 / 2 | 0 / 2 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 2 (9.09%) | 20 (90.91%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/153 | 0.0% | no attributable action-effect or objective-progress evidence (153) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 2/22 | 9.1% | no accepted, applicable guidance influence record (20) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 54 | 0 / 0 | 82 | 27 | 1.0 | 0 |
| 30.0–60.0 | 22 | 0 / 0 | 30 | 11 | 1.0 | 0 |
| 60.0–90.0 | 16 | 0 / 0 | 26 | 8 | 1.0 | 0 |
| 90.0–120.0 | 12 | 0 / 0 | 16 | 6 | 0.0 | 0 |
| 120.0–150.0 | 18 | 0 / 0 | 20 | 8 | -2.0 | 0 |
| 150.0–180.0 | 11 | 0 / 0 | 14 | 6 | 0.0 | 0 |
| 180.0–210.0 | 9 | 0 / 0 | 16 | 4 | 0.0 | 0 |
| 210.0–240.0 | 8 | 0 / 0 | 13 | 4 | 0.0 | 0 |
| 240.0–270.0 | 3 | 0 / 0 | 3 | 2 | 0.0 | 0 |
| 270.0–300.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 330.0–360.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 360.0–390.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 390.0–420.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 420.0–450.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 450.0–480.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 480.0–493.2396943839267 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `1d676ba5a170469a923174981da5b96c` |
| 1.2 | 0 | 0 | 0.0 | 0 | `9ae2677407a14c67b82a322955b158f4` |
| 2.2 | 0 | 0 | 0.0 | 0 | `aaad9f1ed6ae4973b23b0b3b66e34b60` |
| 3.4 | 0 | 0 | 0.0 | 0 | `0115ecd60e254df8a2f468c81bbe5703` |
| 4.4 | 0 | 0 | 0.0 | 0 | `e916ebfd518b46c79b6d2f317713556d` |
| 5.4 | 1 | 1 | 0.0 | 1 | `c1aea74f90104d08bd2ec6be6f5ae764` |
| 6.4 | 1 | 1 | 0.0 | 0 | `bb9287f5c0eb499d82f5a2f04caf0d9c` |
| 7.6 | 1 | 1 | 0.0 | 0 | `b6685e9aac9d4bbf951fb8b12ea03a0d` |
| 9.2 | 1 | 1 | 0.0 | 0 | `fae6ce022a304586b23a0a877a275595` |
| 10.8 | 1 | 1 | 0.0 | 0 | `5a861d0437e3449cadec88f17daebb11` |
| 12.2 | 1 | 1 | 0.0 | 0 | `dd58819458744b3d91df70aee7eb4c50` |
| 13.8 | 1 | 1 | 0.0 | 0 | `6b60a79ed36042258569d5ba21746f97` |
| 15.2 | 1 | 1 | 0.0 | 0 | `a2703cfbc4b94f9caf3e85b24f6651f9` |
| 16.8 | 1 | 1 | 0.0 | 0 | `6065e49580f246f4ad6a9c6654e057cb` |
| 18.2 | 1 | 1 | 0.0 | 0 | `9bbf5273db3b4adeb4af2f1877bfae71` |
| 19.8 | 1 | 1 | 0.0 | 0 | `6bd671ecc364474c880b50d9f01e657c` |
| 21.0 | 1 | 1 | 0.0 | 0 | `246f022d09424123b17b79905d3cd639` |
| 22.4 | 1 | 1 | 0.0 | 0 | `e0939f171067429dbb4b3982e55a5417` |
| 23.6 | 1 | 1 | 0.0 | 0 | `6897d8d76476476f9c08bfc254cf2b48` |
| 24.8 | 1 | 1 | 0.0 | 0 | `9b74af65dfb6403897d3b31a9afaf265` |
| 26.2 | 1 | 1 | 0.0 | 0 | `cd5f6a0a3bf6448f9d3657583d24fcb2` |
| 27.8 | 1 | 1 | 0.0 | 0 | `405f53443b8d4eb1b64c07f6ebc082ad` |
| 29.4 | 1 | 1 | 0.0 | 0 | `2203e227acee4090a476e01524c510db` |
| 30.6 | 1 | 1 | 0.0 | 0 | `8abfefa01bd74704b8510a295f66a89b` |
| 31.8 | 1 | 1 | 0.0 | 0 | `9cc09a6c77a94161b893c3d7e1366de1` |
| 33.0 | 1 | 1 | 0.0 | 0 | `d33bc3e3b9e348d2adafdcfd59526467` |
| 34.4 | 1 | 1 | 0.0 | 0 | `c30fba30d1d346ec8c0ee8b3cc44395b` |
| 35.6 | 1 | 1 | 0.0 | 0 | `0f9555154be141ae830fae55564a5155` |
| 36.8 | 1 | 1 | 0.0 | 0 | `2cb32f1c8eb94a9c9c904eb4061138f1` |
| 38.0 | 1 | 1 | 0.0 | 0 | `5d9152e6eb7e42c7af20ec61baaa9bfe` |
| 39.4 | 1 | 1 | 0.0 | 0 | `a09b53d3929e48f0893d1ef60d00340b` |
| 40.4 | 1 | 1 | 0.0 | 0 | `86685edbd06a4e82b489bef1e3452375` |
| 41.6 | 1 | 1 | 0.0 | 0 | `cecbf4aba6cc46398c587e246ee04110` |
| 42.8 | 1 | 1 | 0.0 | 0 | `54c0b3d1526c46f08f9ca627f8f6e2fe` |
| 43.8 | 1 | 1 | 0.0 | 0 | `745083097f3146a399e2118b6e0842b0` |
| 45.0 | 2 | 2 | 0.0011098779134295228 | 1 | `566c23c4ab514ebc80ebbcdf0cf45467` |
| 46.2 | 2 | 2 | 0.0011098779134295228 | 0 | `85bf39f2d5bc47f0aacb4f5d0dce0202` |
| 47.2 | 2 | 2 | 0.0011098779134295228 | 0 | `47dad52a51624b5a9c47ea59566ffc93` |
| 48.4 | 2 | 2 | 0.0011098779134295228 | 0 | `20106f5134904302b47bf5a2eb1d7c81` |
| 49.6 | 2 | 2 | 0.0011098779134295228 | 0 | `7193cc8f7b2b449d9cf32843992a574f` |
| 50.6 | 2 | 2 | 0.0011098779134295228 | 0 | `fe514f651b404429ad5ee288103e1eb7` |
| 51.8 | 2 | 2 | 0.0011098779134295228 | 0 | `654a0adc5b964033abc92972407db140` |
| 53.0 | 2 | 2 | 0.0011098779134295228 | 0 | `8c1664a98def48e98bc1914e9ba312db` |
| 54.0 | 2 | 2 | 0.0011098779134295228 | 0 | `9fe594163f4b47b0b4d23b841d80e896` |
| 55.2 | 2 | 2 | 0.0011098779134295228 | 0 | `93d5afbb47944447beea58482fce6a18` |
| 56.4 | 2 | 2 | 0.0011098779134295228 | 0 | `a39dcd32dc5e42dfb3da5f559b26d265` |
| 57.6 | 2 | 2 | 0.0011098779134295228 | 0 | `5b05d2fa7c244d6ab494bf4592cb216d` |
| 58.8 | 2 | 2 | 0.0011098779134295228 | 0 | `9a2364b4767149298d5cfc8a08dfb5e7` |
| 59.8 | 2 | 2 | 0.0011098779134295228 | 0 | `a4d43463fa8040e08055e08e20e3e52e` |
| 61.0 | 2 | 2 | 0.0011098779134295228 | 0 | `27b910d0de7b4c0c9839d6f76ded8fb0` |
| 62.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7094a4d9a42347eaaa410232df61de08` |
| 63.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7654fa12cdef49779f8d762a8f3268d3` |
| 64.2 | 2 | 2 | 0.0011098779134295228 | 0 | `33cbb27f608946189f2ad8cb3db918f8` |
| 65.4 | 2 | 2 | 0.0011098779134295228 | 0 | `56dc7bd85bfc4183a98c76b182084510` |
| 66.6 | 2 | 2 | 0.0011098779134295228 | 0 | `c07e71e1749744e29555e337b47bf923` |
| 67.6 | 2 | 2 | 0.0011098779134295228 | 0 | `1a21cd4f12b74df78d6c3e16fb8f40d0` |
| 68.6 | 3 | 3 | 0.0022197558268590455 | 1 | `95f9493b093a4a6c8a1641c76d8687f1` |
| 70.0 | 3 | 3 | 0.0022197558268590455 | 0 | `19af1ffafcec4a0790189848aa5fad4e` |
| 71.0 | 3 | 3 | 0.0022197558268590455 | 0 | `d5125f6eec184b0891bc1d41e3e61996` |
| 72.2 | 3 | 3 | 0.0022197558268590455 | 0 | `313d426931d24e97bc4dc3b88b817cbd` |
| 73.2 | 3 | 3 | 0.0022197558268590455 | 0 | `d96fd1171bd74a5cabe88179e9cbbb12` |
| 74.4 | 3 | 3 | 0.0022197558268590455 | 0 | `7853755afbfa4b1e886f6d7ba0061152` |
| 75.4 | 3 | 3 | 0.0022197558268590455 | 0 | `22f91b71e20a4af69070861cd35b8771` |
| 76.8 | 3 | 3 | 0.0022197558268590455 | 0 | `25b40d992b604de48e923b2198f348e5` |
| 77.8 | 3 | 3 | 0.0022197558268590455 | 0 | `870384cc3a68494eaf16898ee6362b4f` |
| 78.8 | 3 | 3 | 0.0022197558268590455 | 0 | `c954fad64c64455ca4f33a336f523738` |
| 80.0 | 3 | 3 | 0.0022197558268590455 | 0 | `bd18dda6f33242a0b103d09f6f866fc0` |
| 81.2 | 3 | 3 | 0.0022197558268590455 | 0 | `d92a2d4d5f044936931877be70715225` |
| 82.2 | 3 | 3 | 0.0022197558268590455 | 0 | `b6d6d5cc91074f7e87fea1250106df95` |
| 83.2 | 3 | 3 | 0.0022197558268590455 | 0 | `77bdfd1d5e984da5872c25e8194cbee7` |
| 84.4 | 3 | 3 | 0.0022197558268590455 | 0 | `1b28fc78e73e4e0eab07ca5fffd6efd7` |
| 85.4 | 3 | 3 | 0.0022197558268590455 | 0 | `c6367a15ff78481d8466c2b1d1ab710e` |
| 86.6 | 3 | 3 | 0.0022197558268590455 | 0 | `51938a3cb3034367bd9beb950a3492d9` |
| 87.6 | 3 | 3 | 0.0022197558268590455 | 0 | `2e20f2bf8dc34870bc5bfbb9dd86277d` |
| 88.6 | 3 | 3 | 0.0022197558268590455 | 0 | `5dbb211416d04453bed2cf2e2efababf` |
| 90.0 | 3 | 3 | 0.0022197558268590455 | 0 | `2176d286777b4c9bbb7d3eb9678f0d04` |
| 91.0 | 3 | 3 | 0.0022197558268590455 | 0 | `37c06aaabc3a4d7cb65007aa4c2df1a3` |
| 92.0 | 3 | 3 | 0.0022197558268590455 | 0 | `9b12bff88a734a16a49175ad10b3fc35` |
| 93.4 | 3 | 3 | 0.0022197558268590455 | 0 | `6871343a7cd2400bb702c3079f276810` |
| 94.4 | 3 | 3 | 0.0022197558268590455 | 0 | `ae9e1c969dc64f0883d55f0cfe8de2db` |
| 95.4 | 3 | 3 | 0.0022197558268590455 | 0 | `f0d94a64d95647858600b0ca7399a09a` |
| 96.6 | 3 | 3 | 0.0022197558268590455 | 0 | `280dd9ce6ec246cdbe1515f4cdc519a8` |
| 97.8 | 3 | 3 | 0.0022197558268590455 | 0 | `5a6ea9740f894618bdc661681001663a` |
| 98.8 | 3 | 3 | 0.0022197558268590455 | 0 | `15e61c9165c1408bbf801cf9ca4708ce` |
| 99.8 | 3 | 3 | 0.0022197558268590455 | 0 | `2e4af33555d3415ca1dd92c840830a77` |
| 101.2 | 3 | 3 | 0.0022197558268590455 | 0 | `fd904520196049bc9458487960947d3d` |
| 102.2 | 3 | 3 | 0.0022197558268590455 | 0 | `a00950fb828e4a66bcfed33ba66ef9a1` |
| 103.2 | 3 | 3 | 0.0022197558268590455 | 0 | `4063cfc578c04ecd8e1066720c7df7ee` |
| 104.2 | 3 | 3 | 0.0022197558268590455 | 0 | `437be6133cf14c11b7e7f38584bb30c4` |
| 105.6 | 3 | 3 | 0.0022197558268590455 | 0 | `fb91015f3b634128910d4421d66ac1e8` |
| 106.6 | 3 | 3 | 0.0022197558268590455 | 0 | `e815a021345542b5a7819726cb83ec1a` |
| 107.6 | 3 | 3 | 0.0022197558268590455 | 0 | `d2240ebae60248a7bde572010c66b8b4` |
| 108.6 | 3 | 3 | 0.0022197558268590455 | 0 | `a474de9a19ca49a4b134f9335827bf7f` |
| 109.8 | 3 | 3 | 0.0022197558268590455 | 0 | `d7247444dae74578879e54586f46bafd` |
| 111.0 | 3 | 3 | 0.0022197558268590455 | 0 | `cb989d841c844f18b752269b2c560de9` |
| 112.0 | 3 | 3 | 0.0022197558268590455 | 0 | `47032eccdb3c46bfae55f67f1e9ec956` |
| 113.0 | 3 | 3 | 0.0022197558268590455 | 0 | `4e5fb36866d443ab943edbd327c9feca` |
| 114.0 | 3 | 3 | 0.0022197558268590455 | 0 | `2ed08ed594984933b8ca4ca7662ca9fd` |
| 115.2 | 3 | 3 | 0.0022197558268590455 | 0 | `154b6129eb614770a19794aca603971d` |
| 116.2 | 3 | 3 | 0.0022197558268590455 | 0 | `be54a933d10b466e9f238a8caceabbfb` |
| 117.4 | 3 | 3 | 0.0022197558268590455 | 0 | `167e994eb0aa427e96d781766ed3fced` |
| 118.4 | 3 | 3 | 0.0022197558268590455 | 0 | `781277cdec14486ea9f8b36de05a28fe` |
| 119.4 | 3 | 3 | 0.0022197558268590455 | 0 | `8824486ade624fa78e2053defd330003` |
| 120.4 | 3 | 3 | 0.0022197558268590455 | 0 | `3f31c9288b264422ab8fe17ce0244019` |
| 121.6 | 3 | 3 | 0.0022197558268590455 | 0 | `53ce1b4c6c03428b9ae13a4d2e8957a8` |
| 122.6 | 3 | 3 | 0.0022197558268590455 | 0 | `3ce5fb21119e4d5a9f8fb8bdc7c93deb` |
| 123.8 | 3 | 3 | 0.0022197558268590455 | 0 | `e34f78e002f4454e8a951ffc0ac07adb` |
| 124.8 | 3 | 3 | 0.0022197558268590455 | 0 | `aca8d3e9a7924804bb2c90a002c13856` |
| 125.8 | 3 | 3 | 0.0022197558268590455 | 0 | `7a03f9a941754933bc6c5e59f868eca2` |
| 127.0 | 3 | 3 | 0.0022197558268590455 | 0 | `63b123101486495bbeced0a4e3b101ff` |
| 128.4 | 0 | 3 | 0.0022197558268590455 | -3 | `fb2bfa89253849089ccd25148f150c51` |
| 129.6 | 0 | 3 | 0.0022197558268590455 | 0 | `51a74ade5d2547aebff0e5d7607fb66c` |
| 131.0 | 0 | 3 | 0.0022197558268590455 | 0 | `b1a9deac777e4c65808f88cbbc3e2452` |
| 132.0 | 0 | 3 | 0.0022197558268590455 | 0 | `3605faaf8ed24241a1e86522e2bef4a9` |
| 133.2 | 0 | 3 | 0.0022197558268590455 | 0 | `3a763c655c5841868b0016e8f9789b6d` |
| 134.2 | 0 | 3 | 0.0022197558268590455 | 0 | `2bb56c0a46344e8face67057dd4c5bb3` |
| 135.4 | 0 | 3 | 0.0022197558268590455 | 0 | `6f107f28b31342fdbe7c02e0638a0efa` |
| 136.6 | 0 | 3 | 0.0022197558268590455 | 0 | `9df89e5ebeec493f8aa59813f8de12a5` |
| 137.6 | 0 | 3 | 0.0022197558268590455 | 0 | `2a112297eede4d479c532047f94c648c` |
| 139.0 | 0 | 3 | 0.0022197558268590455 | 0 | `7b7b486ddf3c483cbc62e38a7c4c1072` |
| 140.4 | 1 | 3 | 0.0022197558268590455 | 1 | `820d5bb690124a8798557e55a8ae2633` |
| 141.4 | 1 | 3 | 0.0022197558268590455 | 0 | `778520291c5f423a9574c20ea96a20bd` |
| 142.4 | 1 | 3 | 0.0022197558268590455 | 0 | `3847cb3418244b1c8298518387685a62` |
| 143.4 | 1 | 3 | 0.0022197558268590455 | 0 | `de869cfc282b465bb745356494a1b6a6` |
| 144.6 | 1 | 3 | 0.0022197558268590455 | 0 | `2b8d1c7d7063486183e109a1d1031e1f` |
| 145.6 | 1 | 3 | 0.0022197558268590455 | 0 | `e8a3f4f827ca4f34ba93fc568cf049a3` |
| 146.8 | 1 | 3 | 0.0022197558268590455 | 0 | `48afe1f0030048b5a7a72200b3c59bd0` |
| 147.8 | 1 | 3 | 0.0022197558268590455 | 0 | `afe081c7e438499181fcf817e75fa787` |
| 148.8 | 1 | 3 | 0.0022197558268590455 | 0 | `81f9cdcac42a4a56bbb7864cc2cb19a5` |
| 149.8 | 1 | 3 | 0.0022197558268590455 | 0 | `d93570d856ca450aaa3667ce853e9eec` |
| 151.0 | 1 | 3 | 0.0022197558268590455 | 0 | `1af73bf8f6d442399d8de3d249f55c52` |
| 152.0 | 1 | 3 | 0.0022197558268590455 | 0 | `a03ba9a6c9244e57bfe53538ac36cd82` |
| 153.2 | 1 | 3 | 0.0022197558268590455 | 0 | `c6de0ee9b56c41fe8cda045826dee3e0` |
| 154.2 | 1 | 3 | 0.0022197558268590455 | 0 | `3f76d1e2723b4f4ab7b8d14de482ab82` |
| 155.2 | 1 | 3 | 0.0022197558268590455 | 0 | `cb4dd36a6bb9440888232ab04c2a5042` |
| 156.2 | 1 | 3 | 0.0022197558268590455 | 0 | `18f0b51ec3664dc8a0246fd723683b42` |
| 157.2 | 1 | 3 | 0.0022197558268590455 | 0 | `311779e0f73746479648d7c6f0aac431` |
| 158.6 | 1 | 3 | 0.0022197558268590455 | 0 | `3d72cea40925448aa33c96daf41b9e29` |
| 159.6 | 1 | 3 | 0.0022197558268590455 | 0 | `42ab72ccae4149cb8d98dd81eccf22ec` |
| 160.6 | 1 | 3 | 0.0022197558268590455 | 0 | `bf6c035573ea40e7a7020afca462d516` |
| 162.0 | 1 | 3 | 0.0022197558268590455 | 0 | `6aca28800a4a4da794ac70328f144659` |
| 163.0 | 1 | 3 | 0.0022197558268590455 | 0 | `04dccc3a27954aab8ffe79e30e7a040c` |
| 164.0 | 1 | 3 | 0.0022197558268590455 | 0 | `15bd955610274961992fb0f51f4953b4` |
| 165.0 | 1 | 3 | 0.0022197558268590455 | 0 | `70319180865b45a493d6f7007a3b3da8` |
| 166.0 | 1 | 3 | 0.0022197558268590455 | 0 | `9fd7796a5c434753884a4462f547341f` |
| 167.4 | 1 | 3 | 0.0022197558268590455 | 0 | `7b29108c13d1491d93a15474fd71955d` |
| 168.4 | 1 | 3 | 0.0022197558268590455 | 0 | `709a4f725f36402d9c4341a0fefc7741` |
| 169.4 | 1 | 3 | 0.0022197558268590455 | 0 | `6d321a8e548c401f9b3a67a750bb0aa6` |
| 170.4 | 1 | 3 | 0.0022197558268590455 | 0 | `5665905b420845cb864f890ba8ea54b0` |
| 171.4 | 1 | 3 | 0.0022197558268590455 | 0 | `062eeadbd21d4f57b3bd238204be175f` |
| 172.8 | 1 | 3 | 0.0022197558268590455 | 0 | `88d4558076074283a4742c8a8e6b8355` |
| 173.8 | 1 | 3 | 0.0022197558268590455 | 0 | `258610d0d45d4412ae21b4270cc1b941` |
| 174.8 | 1 | 3 | 0.0022197558268590455 | 0 | `84d3c70da82848de89de0545c332777a` |
| 175.8 | 1 | 3 | 0.0022197558268590455 | 0 | `456e6bb8304a4f24ab52f89d1f53920a` |
| 176.8 | 1 | 3 | 0.0022197558268590455 | 0 | `8075b1df8231405bba1fad244e01e702` |
| 178.2 | 1 | 3 | 0.0022197558268590455 | 0 | `5890776cc90a48efa03ff0d109f070de` |
| 179.2 | 1 | 3 | 0.0022197558268590455 | 0 | `2c8be6d9f9394c829c7f75eb5a946dd5` |
| 180.2 | 1 | 3 | 0.0022197558268590455 | 0 | `0c1dee2dcb1b4d09aadd7c6e11d4eb67` |
| 181.2 | 1 | 3 | 0.0022197558268590455 | 0 | `8943fd8309284b8785fd2205f0ce0719` |
| 182.2 | 1 | 3 | 0.0022197558268590455 | 0 | `b582ec5b22974d478822651a726d3407` |
| 183.6 | 1 | 3 | 0.0022197558268590455 | 0 | `7137fd0776c2426d930a808d6d94bd72` |
| 184.6 | 1 | 3 | 0.0022197558268590455 | 0 | `07c6b407aa594d1cb6a503a525c47c3f` |
| 185.6 | 1 | 3 | 0.0022197558268590455 | 0 | `899aad18dce8405797fe31f68c3dc22f` |
| 186.6 | 1 | 3 | 0.0022197558268590455 | 0 | `a70c9ff618744c35aec6961c9a2ff9b4` |
| 187.6 | 1 | 3 | 0.0022197558268590455 | 0 | `fe3853697ee6469fae6c845626a5fce5` |
| 188.8 | 1 | 3 | 0.0022197558268590455 | 0 | `f647aa65530b4ea1ac2626d1077a0488` |
| 189.8 | 1 | 3 | 0.0022197558268590455 | 0 | `8185c1625c3742349e792e88b6f00082` |
| 191.0 | 1 | 3 | 0.0022197558268590455 | 0 | `671a76c4d88f4b4696c74c5aecb89327` |
| 192.0 | 1 | 3 | 0.0022197558268590455 | 0 | `5518f94bb4754ce28a6863bba59bdedf` |
| 193.0 | 1 | 3 | 0.0022197558268590455 | 0 | `267b88d5eb9641f1957aa3255ece468a` |
| 194.0 | 1 | 3 | 0.0022197558268590455 | 0 | `bf8d53ec60e94fd48946bb09cbfb04df` |
| 195.0 | 1 | 3 | 0.0022197558268590455 | 0 | `506bfffef8f4430c81729ac49b1f9e72` |
| 196.2 | 1 | 3 | 0.0022197558268590455 | 0 | `44e793b1e0724104902d4861f1016124` |
| 197.2 | 1 | 3 | 0.0022197558268590455 | 0 | `d11fcc86df304b3384b2b252c7f14401` |
| 198.2 | 1 | 3 | 0.0022197558268590455 | 0 | `fed69220dbb24589a292f4166574ea4e` |
| 199.4 | 1 | 3 | 0.0022197558268590455 | 0 | `c10b4747707d43dbb7a239a3de304414` |
| 200.4 | 1 | 3 | 0.0022197558268590455 | 0 | `cd2d86c7ae3c41e3a1970f0a85e780a1` |
| 201.4 | 1 | 3 | 0.0022197558268590455 | 0 | `05b6468aa9624138a3f3071139af0583` |
| 202.4 | 1 | 3 | 0.0022197558268590455 | 0 | `cf106c22f2974d7ca49ac41318b1df5e` |
| 203.4 | 1 | 3 | 0.0022197558268590455 | 0 | `dc1903d13ec34acdbe1f52a3cfb938e8` |
| 204.8 | 1 | 3 | 0.0022197558268590455 | 0 | `e7311176270248588a84eecc1e97da91` |
| 205.8 | 1 | 3 | 0.0022197558268590455 | 0 | `fece2ebf11f643a095ea4e56c8abd642` |
| 206.8 | 1 | 3 | 0.0022197558268590455 | 0 | `d5531a4fc22442d7afe737cfed464cea` |
| 207.8 | 1 | 3 | 0.0022197558268590455 | 0 | `dbd95741dca84b86a583e51f43699f95` |
| 208.8 | 1 | 3 | 0.0022197558268590455 | 0 | `1c725eae7aeb49359cba78e143b58ffe` |
| 210.0 | 1 | 3 | 0.0022197558268590455 | 0 | `7fb560a5ae4b40768fa44332df9d8de9` |
| 211.0 | 1 | 3 | 0.0022197558268590455 | 0 | `8baf754026f04e5ea443e406e1f746d0` |
| 212.0 | 1 | 3 | 0.0022197558268590455 | 0 | `6eaebebc59a54e7c8d359ccd03309af0` |
| 213.2 | 1 | 3 | 0.0022197558268590455 | 0 | `633034ff736b4e53ac6a820d11402609` |
| 214.2 | 1 | 3 | 0.0022197558268590455 | 0 | `a5a025d45bfc4c068860f480eb4e7b5a` |
| 215.2 | 1 | 3 | 0.0022197558268590455 | 0 | `e5c7cc4c9ba74122a7741abdcf316c35` |
| 216.2 | 1 | 3 | 0.0022197558268590455 | 0 | `bd47357e65b149289a00040a72fd1a4e` |
| 217.2 | 1 | 3 | 0.0022197558268590455 | 0 | `73d4c01dd9a94a52b64855ba10ce2af2` |
| 218.4 | 1 | 3 | 0.0022197558268590455 | 0 | `acb664e75539487587255d72651326c4` |
| 219.4 | 1 | 3 | 0.0022197558268590455 | 0 | `4bd9acd4424b4fd6a1fc607d8548024c` |
| 220.4 | 1 | 3 | 0.0022197558268590455 | 0 | `6ce6b69104b44fff8bfb9de5da951256` |
| 221.6 | 1 | 3 | 0.0022197558268590455 | 0 | `c8391f8d456a44c5b64b2a685ecdbd46` |
| 222.6 | 1 | 3 | 0.0022197558268590455 | 0 | `223a890fdfeb42fcabdc1c769692f50d` |
| 223.6 | 1 | 3 | 0.0022197558268590455 | 0 | `e61db90754a04181b77e33870f7cf1a9` |
| 224.6 | 1 | 3 | 0.0022197558268590455 | 0 | `6882e44eea9f40298ca69f3b33e6dd10` |
| 225.6 | 1 | 3 | 0.0022197558268590455 | 0 | `0ac924210b294af7aeab4ff1f260d4d4` |
| 227.0 | 1 | 3 | 0.0022197558268590455 | 0 | `bc0b4590c7db4953bf7d96c8f775f906` |
| 228.0 | 1 | 3 | 0.0022197558268590455 | 0 | `2f0f3ea322044104a00191f2452340cf` |
| 229.0 | 1 | 3 | 0.0022197558268590455 | 0 | `7e883d64ef004cfca439be929c7dc039` |
| 230.0 | 1 | 3 | 0.0022197558268590455 | 0 | `e8c5217900f74969897b41366271ac8c` |
| 231.0 | 1 | 3 | 0.0022197558268590455 | 0 | `0bfd554cf18043b7bbc1bb0ae75f2d01` |
| 232.0 | 1 | 3 | 0.0022197558268590455 | 0 | `f5a30d2a2cd44f3586920471e56ba414` |
| 233.4 | 1 | 3 | 0.0022197558268590455 | 0 | `d6104c2c1d06431d9c9570966aeaed4b` |
| 234.4 | 1 | 3 | 0.0022197558268590455 | 0 | `09011bdca6c843818824c3ebf7500e75` |
| 235.4 | 1 | 3 | 0.0022197558268590455 | 0 | `a95680b88e7542e89541ad0d6cec65a5` |
| 236.4 | 1 | 3 | 0.0022197558268590455 | 0 | `65508ba644f145609c4baf026a31691d` |
| 237.4 | 1 | 3 | 0.0022197558268590455 | 0 | `1ccbd3d5231640739713bc4509efc0bc` |
| 238.4 | 1 | 3 | 0.0022197558268590455 | 0 | `5e9f8b5f1c0b43aa8e7633b235478fb6` |
| 239.6 | 1 | 3 | 0.0022197558268590455 | 0 | `6e754333a45f49768bd82dcea318220e` |
| 240.6 | 1 | 3 | 0.0022197558268590455 | 0 | `e97d32db35ef44b08f324599172be3a6` |
| 241.8 | 1 | 3 | 0.0022197558268590455 | 0 | `6b765edaa7214b8f911269b9e4b651f1` |
| 242.8 | 1 | 3 | 0.0022197558268590455 | 0 | `c6fbd2ffdc4949b29db70be1626a5646` |
| 243.8 | 1 | 3 | 0.0022197558268590455 | 0 | `74f5b8fc183c4480a2dbba50dca2555b` |
| 244.8 | 1 | 3 | 0.0022197558268590455 | 0 | `67e2ca5939134395b5e307332c9c5b41` |
| 245.8 | 1 | 3 | 0.0022197558268590455 | 0 | `2c74673a593842c0b130fda3f3646693` |
| 246.8 | 1 | 3 | 0.0022197558268590455 | 0 | `1b6af71cd33149be888b74d78ff667ad` |
| 248.2 | 1 | 3 | 0.0022197558268590455 | 0 | `4d44baa1363640db9bd177871cc0c7c3` |
| 249.2 | 1 | 3 | 0.0022197558268590455 | 0 | `4f8406bf3aaa44e897082202d64a2ed4` |
| 249.45 | 1 | 3 | 0.0022197558268590455 | 0 | `7ec3a00aa9584523bdeab70e90996359` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=153
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** insufficient_outcome_evidence=20, invalid_or_erroneous_recommendation=2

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
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 152 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_returned_unclear=1; not_sampled_within_assessment_budget=151.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v400-blarglike-verified_r01_01_blarglike_blarglike

- **2.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: 4d9477a6f53e4d7985784c7f1a7cf7ac
- **2.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 673e2e87e55c4f838e20fb55a106b98f
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3113ba103f55494494e2db4fec1a9c16
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"tool": "skip"}; visual=unclear; refs: 7a5246a0dda54796a7633210f98482ab
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 5657058bdb85420f963723d7f0c22ccf
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0c74f95696b54f6e9f33aa4e5f456a2f
- **3.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7481a9585b4c47f1b5b702cf11cce4ad
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:68; action={"tool": "skip"}; visual=unclear; refs: 93b592f7041542f5a2a6ae6afd52ebae
- **3.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 7c686c749a88484d93fdb5d291b64f89
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 28432fcca2634404a4d3892553de2a66
- **3.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f5c532c52bf84c72a670de39da4ea496
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:76; action={"tool": "skip"}; visual=unclear; refs: a2bb2f9da8944a5b925882bfc845afc8
- **4.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: fe120cf851854637a14e8c56ef6e668c
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: b4db77bb9f7844da8326ab77f0a7ad01
- **4.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c3fc063a8dc44faeae53663ec8997aae
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:84; action={"tool": "skip"}; visual=unclear; refs: 31d0699705584113a0f5e5a07b5f57d2
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: c11625632fbf4485af20f3bd7fc2aa7e
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: cd3c3b9e09d846c292de3488044933e8
- **4.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3334b3aaa6d74b119f9af383e7c89c9f
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:92; action={"tool": "skip"}; visual=unclear; refs: d487bb3c92794d548afa5c32bc3ef3e3
- **4.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 67daaacbc6304893bbf66be67a84ad20
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 8bd532a880484d0689f202f70f1b5ed4
- **5.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 16716f12e0f74d01853b06dc3d457e22
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:100; action={"tool": "skip"}; visual=unclear; refs: 030fabaa90be421eb65c37343fd4ecf1
- **5.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: b581ad16311f46b6942bcbd31a6d5b2f
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 15ed365c27354db3bfc7bdadf5366c5d
- **5.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f90e1032d7349a5bc36b006f357b19d
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:108; action={"tool": "skip"}; visual=unclear; refs: e5b9901caa154fe1a1cc8dc8057fbbb2
- **5.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: b063153d26bf40fc9d5c6dc941f61980
- **5.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: bd62408995b24a71b8def42170484df7
- **5.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94978fa2996b466b81b1b06845ec6743
- **5.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:116; action={"tool": "skip"}; visual=unclear; refs: 25893aa1eb82466783263e7724a9b3a2
- **6.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 0cbdfac589c24cc48ba73057d67220f5
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 4981d30bd76f455190046feb6eb9d65e
- **6.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6079ed89782c4a8cb61f38b1a7cb29a4
- **6.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:124; action={"tool": "skip"}; visual=unclear; refs: 56bb4db5dee847db9264f88a023565e2
- **6.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 51190140856a4bce89cffdb4536a3ee8
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: 317bcfd4fa6544129607b15110818c38
- **6.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8545c4fce77d4d468ed2c866b7da017b
- **6.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:132; action={"tool": "skip"}; visual=unclear; refs: 141fbd83d42e481b8f1e6092b102673c
- **6.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 26ecbe78d1e640e88ace4716146e8c84
- **6.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: c611620387484e70a1ea96368be54b08
- **7.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a3bc8381708d480d9004ec7bf67c38c8
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:140; action={"tool": "skip"}; visual=unclear; refs: 917bc5a61c544cb4884c29b734c51832
- **7.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 60a446ff53a742b791e04f519f6c4602
- **7.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 4bae537750b64318ae7a0ed2e011ca83
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a3e66bfa2e0a45e18193ede552495d2a
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:152; action={"tool": "skip"}; visual=unclear; refs: d33268f0a3d94865b2bb77ead22f8f59
- **8.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 945aeb7111fc45e69b2346fef7890547
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: 883cb8b9a49644e69939a8450396a367
- **8.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2e989aa58b6470bad10d79658db6ccc
- **9.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:180; action={"tool": "skip"}; visual=unclear; refs: ffdf29b13d4a4bfd9500d72c948f1de6
- **9.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 87d15fe701e8445dba58c723d6666aec
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 10e3998f60aa46c7b29bb184bff66e67
- **9.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4bdbf7267d74157832ef29bbed85610
- **10.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:204; action={"tool": "skip"}; visual=unclear; refs: 278fed9a7dca4342bb3163df059a54a7
- **10.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 7ee4eea25ab9493b98c83e9b2e50112b
- **10.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 752344d5a64d4f229153a4bbc336068a
- **11.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3e55eafcf13c4f9ebcf9434f24a36e3d
- **11.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:228; action={"tool": "skip"}; visual=unclear; refs: 024861717de24532b17ac4b75e5fdadb
- **11.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: d4fc38de7ed9490796870e34fcc1f245
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 29303cf0ed5243e486d9177d2d205e9d
- **12.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d025fbc37e564c828c925d75b0db3211
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:252; action={"tool": "skip"}; visual=unclear; refs: ba7a16f564ee40b1a07af7216c789e3c
- **12.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 6e558e74164b446fbecf048c1e374b4e
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: 0c3af2c1e8804df292225b6de8a97b96
- **13.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36ff3550487544d8862c72d8b4e5fad4
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"tool": "skip"}; visual=unclear; refs: 3e14a8ae0f2441d8bf94c74bff6acfc1
- **14.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 0778762933c94825ac05ab92d48aca20
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 7f19474f3a344da19b0ce2f18784c730
- **14.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 30ac717f8aa54e47adb2adc969241db8
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:300; action={"tool": "skip"}; visual=unclear; refs: 53ec7a7ab335475982211848508b9d4c
- **15.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 079332864d764b358ac9b710e0a6ceea
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: ae681c8ec60f4dba81921758692bdfcc
- **15.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d5b29e56ac2b4f85875d69783fe483a7
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:324; action={"tool": "skip"}; visual=unclear; refs: a9e4a2f2b82049f79ade7cab79f3b4a5
- **16.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 7f44232d4cec4a2b965cdb7ea5e11a09
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 03c9ca25dd5944a9b4fb4a0a16bc840d
- **17.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb513939469f43f497054cd9f3c36a87
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:348; action={"tool": "skip"}; visual=unclear; refs: 79a42f5e44164e6a9bb6a8726ee0d266
- **17.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: d7a9d6fce46b42aeb731a283c3fa6b1f
- **18.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: 64374547157148438935f674b4594273
- **18.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e05b16dadc8540729fa7b069207bfdc3
- **18.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:372; action={"tool": "skip"}; visual=unclear; refs: 695e5a00f3df46ee9be69b1a2ec0e090
- **18.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 2adc89cf2c9240689774435cb1b4d925
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 58938bb7196a4e97bb50ce1d9790364d
- **19.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc92b3dd29ff4a56ba6e0edf32f05915
- **19.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:396; action={"tool": "skip"}; visual=unclear; refs: 92b0508cca9a448cba4ab4d4c293c589
- **20.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 13816dcb37eb4b9195be52ce48ffc14a
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: b982982b62554384b831960856ee9677
- **21.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bc1bd038e2124ecfb9408d4b284ec402
- **21.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 236b06cb71e34fcd886fba29ecf7d883
- **21.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:432; action={"tool": "skip"}; visual=unclear; refs: 7f51d8a401b44cb3965bf37a29d3c5cb
- **21.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 30de742743474a678a540109e185dab4
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 0e2bf32620f34e04940c82f4ba6303ee
- **23.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f4cf12ee2c014198a0c438f0f8122074
- **23.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2a4177907ac4d7aa82b13d0c97b638f
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:472; action={"tool": "skip"}; visual=unclear; refs: cbed7656278b4b2d9a2f6bb2534363ce
- **23.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 12c2d88c46924e30a1c2fa34c2bdea6f
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 254fde667cd048f6a4e98e4271492ac3
- **24.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4aed8e508d074055b0f849abb281cad2
- **24.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dccb115016134e8aaa3468975c0a8016
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:508; action={"tool": "skip"}; visual=unclear; refs: f5d5a428d8344c948e840f30ab11d12d
- **25.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 01cf7369163f4d24b72ef4b4954fe9cf
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: 8d355e75c0494188b3b4feb952214d46
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 538f4d95ae1a4154ac1e1c87c76fc3c0
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:544; action={"tool": "skip"}; visual=unclear; refs: 153598bda9d94af1b9ddfeb11d074e4f
- **27.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 2e35880a8e834474956c7182722865e7
- **27.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: fa9d34b60ef4482d8089b351b182a484
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 623241def07f400b8c8cf4645cdf7188
- **28.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6035115ffb1b4c7f83775c1c860936ed
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:568; action={"tool": "skip"}; visual=unclear; refs: 2b2f67675ad64a13b219df65a4adc084
- **28.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 8d2ef31d19cb4c378ee2f1e013991eb9
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: 8a386a137db44d898b8d6c9a16725d29
- **30.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 393f5f05338e47089409670fc86ef220
- **30.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 177f7174331c4e7aa26c0232f7844b5a
- **30.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:616; action={"tool": "skip"}; visual=unclear; refs: b05ab606e9454f97b3b083337d081f95
- **31.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 693d8fb80c9d44c6988bb2d218513fca
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 10f5f8f4bfc54b65ad25a2301b7c7747
- **32.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9cdc172c5dfb4fd4853101f855d5559a
- **32.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7112063328f4b5bbaad8156a9f931a3
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:656; action={"tool": "skip"}; visual=unclear; refs: 9979eae361a14bb4b53e7c924eb7855e
- **33.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: e508eaef42b04b9c989ca0ba03ba20ad
- **33.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 0621bcc0ab4546faa58e7648262b07d3
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 721eb82838504a05b0274857f52965d3
- **34.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: aedc7a9a1175460bac8f4cf27543bb88
- **34.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 85fe5c9035e4414d88da3e5f69719dd0
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:692; action={"tool": "skip"}; visual=unclear; refs: f81cf518e0444c028a9b7262a3ad7c9a
- **34.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 9b17c0f7b575448090d3963f1bbba985
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: fa6bbce9cfc448c6bf8c950a2ad83ac6
- **36.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 86b85fd7e34048979f54934fa471e0f5
- **36.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1213bc2df31544be99acd8fe6c137f4d
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:744; action={"tool": "skip"}; visual=unclear; refs: b7c0c871061e46729ba3c674adf3b540
- **37.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 5ea5964907f74e1a941ba16ce1902533
- **37.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 08a6a493dfdd432a9be1c4a161a42477
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 44bf8cd452b14909b20a872d7bf50f33
- **38.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a89407d08d8a4cd3aa4f6c5b6612b1e3
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:776; action={"tool": "skip"}; visual=unclear; refs: 0a2598f9fa12421d9ee2dbe998ab4478
- **39.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 71b30b93b8434783a61bbbf161f01879
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: db2d5a168990437e9cdd4d8c92921427
- **40.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5c06311841d546a28cd502181046638f
- **40.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c01ca1a29f2d45599b61767088d088f2
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:832; action={"tool": "skip"}; visual=unclear; refs: 01c17bc13a704fe28af7244894815eee
- **41.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 310ba1fb284247818692882c66ab1c17
- **41.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: b7394794de5a42679c94b5986a01b8d7
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 3ba8b4bec19641c5895a7c1a9d831b19
- **44.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bff6c613658142df90163671bebfad30
- **44.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f30ddfeedaa493eb9d269eba18a8296
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:904; action={"tool": "skip"}; visual=unclear; refs: 18a285b6d6b9452e81e22d6ca20d3396
- **45.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: f6d4929f0b19450aa5fbc1fc782f2a6a
- **45.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: f41c298562d045fbb3375ce140b47c95
- **47.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: a0076e50d62544d7ab292d988e77d2d9
- **47.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 519013b407e342d08a77f8b8106bf64c
- **47.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 70b38a46e30847848ea54a84538a551a
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:964; action={"tool": "skip"}; visual=unclear; refs: 55bc62eac7bd469fb9f2d0e3395be796
- **48.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: ae422b345adf479f9ad7a69a15ee6fe8
- **48.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 0c92af90b1654d3a85daaacb4de18ae6
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: 5f9ffe6f58704ee5acc95e2927ed04b4
- **50.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6b5675a2bcf742e6b0bf0279bf88665e
- **50.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7a233df84c54fffbe7548d688d1b619
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1032; action={"tool": "skip"}; visual=unclear; refs: 8513076bebd644e28fcd4481c14b4244
- **51.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 8d70635afbad489bb4555a7ae0cf0a76
- **51.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: da08e9b4b638470db7e96af27190ed11
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: 10d92971b7444210a344342b72eb29dd
- **54.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f86619dce461483bb58442eec93607b5
- **54.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c9a8fd8b673541009a5356a61c3b647a
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1116; action={"tool": "skip"}; visual=unclear; refs: d19083c4924c4eca97a81eaee139b6e0
- **56.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 562f3832cadf40c2b2858f89fe613fa6
- **56.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 4ad85409171f4588a9fb1629a7a3c455
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0b820c156ce447ceb218d9f8efc09c6a
- **57.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a363f547355e4e499f47f7e6cb55954f
- **57.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8fc96ec6064a4865ac08884f480a02b3
- **58.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1160; action={"tool": "skip"}; visual=unclear; refs: 73ba54262ffb4ebba993c3e2f56d71aa
- **58.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 628f3ce0fb1b41988f7fd812fc63e070
- **58.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 890192712b6049a79d07e694365545ba
- **60.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 22c6d986df2c49fe8ef2379cb9c86721
- **60.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d16c1077024b4921b95ad6de691983b2
- **60.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d560af039e6c4f7c93508ff4587151e9
- **61.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1232; action={"tool": "skip"}; visual=unclear; refs: ecbf0c8fcf714e6fa5b43680001747d5
- **61.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: f861e85295754de499b1d64f50ec8f2f
- **61.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 39f8dd0ba556498a9bc4ac62958eb347
- **64.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: ed20451c6db045fb85bcabfc2f785292
- **64.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 218e5313a9fa449180d5855ba5fadd5c
- **64.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c04f885dec344c0d81f97abd19f39955
- **65.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1312; action={"tool": "skip"}; visual=unclear; refs: e71ccba3ad734e4f8a7bb1e5d26f4d7d
- **65.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 795f138f002f46819936832322b62f36
- **65.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: a64cdab117aa45b1a76d0d85cfa5526b
- **68.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 74ed5cf73f4848a68f99412ef74f723a
- **68.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 64932ad24b43457ebba6439cb91d17b6
- **68.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c6c4a10b4ebc4df6bdf6250fb3cedf87
- **69.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1380; action={"tool": "skip"}; visual=unclear; refs: 55ecc9c3c0a24d20964bf92f6b64a1f5
- **69.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 4971738ad77f4d6eb9f5e2af85e452bc
- **71.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 7a9cd5499e1e43f498c5d2f6b1a3cbdf
- **71.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ab6b5a482f704fa09c9f793319bbb7cf
- **71.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7d88a8110aa649d7974a6e65d6ed332f
- **73.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1464; action={"tool": "skip"}; visual=unclear; refs: f49651a137b34a3789481b8f790f8644
- **73.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 89766145d69e4485bc6c9497145a2b82
- **73.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 8f4b15e2333b448e9782bd0a7494860a
- **75.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: d0af56cf8bfb449099f73fb291fed6f0
- **75.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: deefe21db4d349639b85d6ef48ea23e5
- **75.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c39be15d66144b83a3a34e8193b43161
- **76.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1524; action={"tool": "skip"}; visual=unclear; refs: 784bd778b39b45b293b0eaaccddbf504
- **76.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 8fd1242b392c44debef0c50677040aa2
- **78.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 0b96cf6c7b224dd891b82f8088056652
- **78.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8d2abbbf60b8462381ecdf190b9e7391
- **78.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa72e02c28614460935bcd9f4a95ed95
- **80.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1608; action={"tool": "skip"}; visual=unclear; refs: 6f64ce26a0944a0781edb0f3ec78749e
- **80.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 2cd08c0c1e7945c38e802813386c8d39
- **80.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: d27c4d35f2344047b54eb4f565de36e7
- **83.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 8bea6f0fad5b44edae68024afdd8e02d
- **84.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f20c223427fc4c2f8b6f910457a1eaec
- **84.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 61d37dae3bfd4512a94f8ec2bdbffcb5
- **85.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1716; action={"tool": "skip"}; visual=unclear; refs: 0672eb8e97cf402dbe9e23f2e99120ad
- **86.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 8b7ae99fb1c04265a3439d882451360d
- **86.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: b2d155ebd4ee494a99d88739541b29d1
- **88.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: 83a1685e2b9444d8a2eb575eff474a57
- **88.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e150250e7e9e4aaaaba148470c92a358
- **88.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d8fd88c58967438383602c5778b43639
- **89.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1784; action={"tool": "skip"}; visual=unclear; refs: 72dc255c078f42f39fe70588f038070e
- **89.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 94e79f679e8b4e04920531b9364e7512
- **92.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 1c78168abd5d4a7ba16753306660b0b0
- **92.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: de815eea1af942dd971dfe04931d5e91
- **92.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67107208f9f740a4bec58449af97ed19
- **92.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1856; action={"tool": "skip"}; visual=unclear; refs: 955c847525db4dfb8148d8221195276c
- **93.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 35db0aa728014677be7b872393a2b9ed
- **96.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: b58a14810f504e478a86897765df5e96
- **96.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2299980b8cac4934945f552c8913045c
- **96.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 25bfdf3609e64d9895c623cf5bd96321
- **96.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1932; action={"tool": "skip"}; visual=unclear; refs: 5d4a0c51ed694cafbf4c8c26b1cc09cc
- **96.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 5f73dee74c794848a384e62d896239c4
- **99.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: b986761e9e434fd386ba5bcf41bf6c81
- **99.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5d4783cc26e74f23995ea148751d95ef
- **99.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6cc8e48dbf54ab2bec6a097c51646f1
- **100.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2004; action={"tool": "skip"}; visual=unclear; refs: 4f004ed33f8a497992114a4ca120ff7a
- **100.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: a804d8c39b2e487094e944cef832d32b
- **104.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: 09e29f4571b943c38be70557f4e7904f
- **104.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0c0c0c3af6b74b9bbc2be357b95acbe2
- **104.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d10eabc6d274ae29fdd2472720cbdb2
- **104.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2092; action={"tool": "skip"}; visual=unclear; refs: 4975c7b38b264c6592c0c556d59ec924
- **104.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: ef74b29aeeb54017b209baa7f58cd6b3
- **108.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 76ecf828536f48e6b693120f08e07f93
- **108.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 123dada40bc04330b5fc02bde3e198c2
- **108.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28e4aab54aaf40e3b1e38f5f8310030d
- **110.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2204; action={"tool": "skip"}; visual=unclear; refs: ead4d7e54b98490280381be3b2b4874d
- **110.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: fe38f823cfb1463ca7ecc06b5ac6d193
- **110.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 293a85cd012241d6b7239d732ba301e0
- **114.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: ece50472ad114b50bbfca70b3948eaa9
- **114.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 70fb2a6c6a704911b7e1db80aa5ae586
- **114.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 52c786eda75449d6b6c8b897f402ff71
- **116.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2324; action={"tool": "skip"}; visual=unclear; refs: 2480c726003341adaf8117ae717b5283
- **116.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: d4e3b8fc8c8841439ae533c5d67a6c17
- **116.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 53c144893a28491286a7d02ce7d3ad76
- **120.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: 635b5832e8204666a1380418d94635fd
- **120.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bb0c32272db64a18bdeb9f37f38c47d3
- **120.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60faa6a3869b492589134827406386f6
- **122.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2456; action={"tool": "skip"}; visual=unclear; refs: aea28d436b22458ca6bcc68db860ef4f
- **123.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: a22b0978d7934033b75df7fa363662ba
- **123.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: d0587fc343984e39ade9f742019e9249
- **126.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: d0d73caf0e3240628dac3f380a0c469e
- **126.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bd3513f849424846ac8c0d696877705d
- **126.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9fbda0a44b2d402ba8a355873844ed76
- **127.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2540; action={"tool": "skip"}; visual=unclear; refs: a9a4a675e36e4025975475977f901b15
- **127.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 67224c2e39d7475497aa5defc504970d
- **127.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2552; action={"params": {"steps": [{"buttons": [], "duration_ms": 0, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["r"]}, ; visual=unclear; refs: 27df3554d97c47c69b19e0e76a1d06fe
- **127.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6df6a116d4d54e86853e3047e74ea43f
- **128.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2564; action={"tool": "skip"}; visual=unclear; refs: 4e61cbcb4c934b86b16718c159f85712
- **128.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 08e8237097cb4b45b8522dec513f42f2
- **129.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2588; action={"params": {"steps": [{"buttons": [], "duration_ms": 0, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["r"]}, ; visual=unclear; refs: 656f6c47df2d4bcd9268a39a3687d1e6
- **129.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 1, "canonica; refs: c2938ab7c14444519b5479277caa92a6
- **129.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e122e9cc8530478699f8fa1ccef04301
- **130.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2608; action={"tool": "skip"}; visual=unclear; refs: 3a3c61070efe481bbf4019252a0b17e8
- **130.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 5, "canonica; refs: d64ad948abdf4cf5878dc71a33715e69
- **130.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 180255d2d9c14d45abe9367209ec4443
- **132.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2644; action={"params": {"steps": [{"buttons": [], "duration_ms": 0, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["r"]}, ; visual=unclear; refs: 570a2f16178c4795b3ada85320508d94
- **132.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 1, "canonica; refs: 8a0da7530b85475d9f2620aad069ea8f
- **132.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d2e40a4266e4f40af5314f9de0853be
- **134.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2692; action={"tool": "skip"}; visual=unclear; repeated 2 times through 135.2s; refs: fb424e1ce02e46c8a4474767d20fa637, a1b29f7b524545de91d53cc26dcdd1c4
- **134.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 5, "canonica; refs: 477967388efb46449ae327dd00b588c9
- **134.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: b570d55342b243188fd3b52b832390d7
- **137.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2756; action={"params": {"steps": [{"buttons": [], "duration_ms": 0, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["r"]}, ; visual=unclear; refs: 0e8de1731a9c445ba98bda599d6e1327
- **138.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 1, "canonica; refs: 5a098f57183c4028a0f5b87d1ea046b2
- **138.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9fd05d32d92c40b1b262cdc48dd3b256
- **138.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2768; action={"tool": "skip"}; visual=unclear; refs: 9570693ebb38451e82f26bfb1a9c85a8
- **138.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: d95e1aa562254782a85e2597a94b67c8
- **139.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: a9b2c3584adc429fa2316640d9bd4b02
- **139.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c60257ac10d4cc48156b9b9056195aa
- **139.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2792; action={"tool": "skip"}; visual=unclear; refs: 65b744201fdb4bf0918cc9abbebce6ae
- **139.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 70b8d18274d046bd8c9b75808dc2f273
- **143.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: dbf2e400d95041cc97e1d9a8fcfc829a
- **143.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c1b1a02e954549729230a39de1ecb3e0
- **143.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb40d373fba743c6bc661e6a148e78b9
- **146.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2920; action={"tool": "skip"}; visual=unclear; refs: 48224dd98dba42a287d7f5e53ada4301
- **146.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: f30e65ff08274cf28f0fbacfee78121a
- **146.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 9e3714370f0c433b80b5555b3e338fc5
- **149.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 39589b531d2c4963bfced23ee24d944d
- **149.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c98eb9054a8b47c8b3741edb16ed2bc9
- **149.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 483bc5b0ea534475a2d319422ee3050c
- **152.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3048; action={"tool": "skip"}; visual=unclear; refs: 3349fa0dd5f3437a9b27476443b77b3a
- **152.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 4443db284dbc45fc95a0db7f4811c533
- **152.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: bf3ca26feb714de3a40040223856c0b8
- **157.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: df20ee6c9f354edd9546af04be6fca4b
- **157.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 52c9d60789a64d258cace60fd9a605cc
- **157.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81ec74695c9346f58dfb530b1e70cc7d
- **157.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3152; action={"tool": "skip"}; visual=unclear; refs: cf35fee8253846979723e5592efb250b
- **157.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 150a6d79fa7f45bda2bade92385005c8
- **160.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 00c2348b60ac4f368b0d8fe69dcc4b0c
- **161.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6a2184fb7ebc477ba2ff2994ed79fba4
- **161.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e641d7532c8c43bba7aa3b188ee8c1d9
- **161.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3228; action={"tool": "skip"}; visual=unclear; refs: 503802de04424667be40166b53a0b6df
- **161.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: b2f17d8cee11427a8405100d1db262c5
- **166.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: a77bc438e618491c882689d9eb5e301d
- **166.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3002212a53c74d06ab9e607ddcd20069
- **166.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76bfb824ea2b4728a14a5d339ad26fff
- **166.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3332; action={"tool": "skip"}; visual=unclear; refs: d5bbac0607ea49f28c94255313873595
- **166.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 7abbb5eb74e74d8cbd87bdafa0ac52d7
- **171.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: fb83624a21b0483583b696a9390a1a5b
- **171.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 88525ff96cf24d67b1a5635caa2d9e4f
- **171.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9623aea2c9ce4d32a233094437b1dfa2
- **171.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3432; action={"tool": "skip"}; visual=unclear; refs: b79e571b8f01469a9291cdca2d37b57d
- **172.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 1c79a1481a6d4146bc690b78176cc81f
- **176.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: a429aec45d7b442ab4c5865798aa4bbe
- **176.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1119591376c24d3e85e180f6624fd81b
- **176.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0d8d01ef75a14f7d986f537636f0ac60
- **177.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3544; action={"tool": "skip"}; visual=unclear; refs: 33bdb8b0096a49cb9c0873f801a78e85
- **177.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 653a590e17364d06a90f31c445b74537
- **182.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 4a9b0bc1864f48758e8ae071ad25e1ab
- **182.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 08a3e489862249839bbf45d2b9b595a4
- **182.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38c1ad8e4fbb4be0a97f5fd581c0563f
- **182.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3656; action={"tool": "skip"}; visual=unclear; refs: 2653ccf61505402486b961de59a7df7d
- **183.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: bb8e04b7435247d1b53d1b381c73f296
- **187.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: b6cc9e7db76a40319df458b8e196738e
- **187.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cd26ce6ddf9d4f4f882893dd2c375484
- **187.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 237e884705584a49884ca34336a9253b
- **190.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3804; action={"tool": "skip"}; visual=unclear; refs: 9d4b763385e0405e9eadba1aa1cbfb17
- **190.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 91dbef497b4540ec97d9666dea88db5f
- **190.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 0cbe19c9e1d34ad7bc1fb1719d7958d6
- **195.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 81239da8bb4b4206b189b4cba8e168df
- **195.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c7049e12b1db4970a244ad9d011d925b
- **195.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b7af2f5fc606423db0b8e18a5d1607a1
- **198.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3960; action={"tool": "skip"}; visual=unclear; refs: ac5befc7fceb4b65a88a18fb2b8c150f
- **198.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: e15c37b2649e4887a6bb495ca921f091
- **198.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 072d779bae734da09c352ae8b72d1ecc
- **203.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 72ac5295fd114e6faf34ad7d983b60d3
- **203.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e5604b56e06c4ba58cf3743bd713158d
- **203.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: adb34886369f4581aa7462926f84bf51
- **203.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4076; action={"tool": "skip"}; visual=unclear; refs: 252ce1fde71248f79dd5800466b1892c
- **204.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: f263bf665d7f46198362960c5d3b1a3f
- **209.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: 98ce3c80683e4d339e8dd4a796b01587
- **209.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 64191a2e04f54ad0b6cc3ef0bec6c416
- **209.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 47feaf87d88e4366ba7630751dd6359f
- **212.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4244; action={"tool": "skip"}; visual=unclear; refs: ec6590f698b54d9287d77733613ab39b
- **212.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 08f3d97cc9fb4e70ab6dbb596907bc22
- **212.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: ec61ed36a82740c3b1d7ce9cd5f239f0
- **217.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: ab7066046c6e42d7b8fff3611ce34bfe
- **217.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ddb2d435f13e4311890f5b86ddbe5fad
- **217.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e669fc20c628439e883f8febf7f0bd21
- **220.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4404; action={"tool": "skip"}; visual=unclear; refs: 74c30cc43e804d408bb5b0c0a7642775
- **220.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: cf905fbde62d420d8e637e7851e65099
- **220.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: c1b0bdaaad394114b3dd2d87fbfefb68
- **225.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 89225667691146d88215e59ed4cadded
- **226.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ad5237abd0c44f38a71bc1e4c63c5b1f
- **226.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc1ba00c9f9145e69fd253f94be5364b
- **226.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4528; action={"tool": "skip"}; visual=unclear; refs: b291341cba8940179c831dec0c93d9bb
- **226.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 6701f20e24854bb1b1330f51e57ab1c7
- **232.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: d5ebd087219145059e8a84025463c2fe
- **232.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3593eca7a0494fb28a8e460d4c27d594
- **232.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b33683364ba445e486a5e3d2ae149db6
- **232.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4652; action={"tool": "skip"}; visual=unclear; refs: 056cf3f39d1743f5ab90c53d023c9071
- **232.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: ce99f5e0d5db472084ffa6603356edc6
- **238.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: f3f00ffdd3f243259b4889b256828bfb
- **238.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4319b52286b0437c9d195def096f7693
- **238.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d23b8d47e854401ea6066d5b83f1b5d5
- **241.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4824; action={"tool": "skip"}; visual=unclear; refs: a2c66edc65ec455f85657e5b9fa48742
- **241.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 87b0ae1995434ee9966adf53afd0f180
- **241.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 7446b8f143444d279d15ea6aad5a49c4
- **246.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: b867d3445368451294fc4af66b2b7549
- **247.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2a13a105c8fb4d5d9432ac94234839fa
- **247.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b7b31cacb95a4077aa70cb92c7499d24
- **247.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4948; action={"tool": "skip"}; visual=unclear; refs: f05ce675283b4e7986186e1cae343581
- **247.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: e21e038cfa654211bacdd246a698d70a
- **493.24s | G4** Inputs released during interruption; refs: 9aa4a054ec3c43cc8a76afe0fc51baac

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | strategic_llm | 2 | 0 | 0 | 2 | 0 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | strategic_llm | unclear | erroneous | 0.98 | demonstrated | `4d9477a6f53e4d7985784c7f1a7cf7ac` / `gga-1:blarglike:52` | The pre/post frames appear unchanged and show no clearly linked strategic recommendation or fully specified physical action. The window lists a different input.dispatched execution ID than the paired execution ID, so action appropriateness and causal effect cannot be judged from these frames. | 4d9477a6f53e4d7985784c7f1a7cf7ac, f2b874dd0f004893af82745f8cce10a2, episodes/v400-blarglike-verified_r01_01_blarglike_blarglike/screenshots/frame-000000052.jpg, episodes/v400-blarglike-verified_r01_01_blarglike_blarglike/screenshots/frame-000000056.jpg, episodes/v400-blarglike-verified_r01_01_blarglike_blarglike/screenshots/frame-000000052.jpg, episodes/v400-blarglike-verified_r01_01_blarglike_blarglike/screenshots/frame-000000056.jpg |
| blarglike | strategic_llm | unclear | erroneous | 0.98 | demonstrated | `f57cc3dfbf6f4e27817eb20fda9b2c27` / `gga-1:blarglike:2412` | The window lists missing reason confirmed_execution_not_linked_to_decision and has no pre/post action screenshot pair. The screenshot establishes game-state context only. | f57cc3dfbf6f4e27817eb20fda9b2c27, 64c5adfbc4354e209503668940ca2eed, 656f6c47df2d4bcd9268a39a3687d1e6, episodes/v400-blarglike-verified_r01_01_blarglike_blarglike/screenshots/frame-000002412.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 2; Not applicable: 6; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `51.964s`; investigation duration this resume: `354.641s`; cumulative investigation duration: `354.641s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1324.005s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| blarglike:long_inter_dispatch_gap | incomplete | incomplete | 114.295 | 200.0 |  |
| benchmark:V4.0.0-GCA-Starter:action_accounting | complete | complete | 72.06 | 200.0 |  |
| benchmark:V4.0.0-GCA-Starter:profile_model_mismatch | incomplete | incomplete | 44.495 | 200.0 |  |
| blarglike:visual_quality_not_assessed | incomplete | incomplete | 123.791 | 200.0 |  |

Codex reported 4 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


