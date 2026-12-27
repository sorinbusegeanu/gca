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
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v400-blarglike-final_r01"}]}}`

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
Value: `{"event_count": 3369, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 16932, "http_requests": 21, "model_calls": 21, "prompt_tokens": 89346}, "bytes_written": 2716679, "dropped": 0, "dropped_essential": 0, "events": 3155, "finalized": true, "flush_complete": true, "flush_duration_s": 7.612304762005806e-05, "instrumentation_overhead_s": 0.3373530001845211, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 15, "saturation": 0, "serialization_s": 0.10516330250538886, "total_instrumentation_overhead_s": 0.3373530001845211, "trace_bytes": 2716679, "trace_writer": {"bytes_written": 2716679, "dropped": 0, "dropped_essential": 0, "events": 3155, "flush_complete": true, "flush_duration_s": 7.612304762005806e-05, "instrumentation_overhead_s": 0.3373530001845211, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 15, "saturation": 0, "serialization_s": 0.10516330250538886, "total_instrumentation_overhead_s": 0.3373530001845211, "trace_bytes": 2716679, "write_errors": 0, "writer_busy_s": 0.27674392703920603, "writer_terminated": true, "written": 3155}, "write_errors": 0, "writer_busy_s": 0.27674392703920603, "writer_terminated": true, "written": 3155}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1057, "mean_s": 0.122062, "p95_s": 0.1907, "threshold_s": 0.5}`

### R-02 — Decision latency: WARNING
Expected: Decision latency stays within the configured threshold.
Observed: 53 latency samples are invalid or exceed 2.000s.
Value: `{"count": 152, "mean_s": 2.778430547415107, "p95_s": 10.39883182104677, "threshold_s": 2.0}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ef077de9bc984473b3182f8e0aabab4f` at `27.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8b89f1a2fd0943268ebdf185d05de8e2` at `30.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f7136a52bc8d419b9c77c3f5c6e298f3` at `39.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `66e0a1b53a6a45fca22082f307b200e8` at `43.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fa822beb836749f2a7211dd0b149a97d` at `46.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `673b5d7eb89e4f859552350cce26e221` at `48.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8ece498c28db4809ab45eef073eceb62` at `52.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1f5e671d2136408f9ecd1940ea7db161` at `55.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6e9919851bc04818b4c2a7403df95c0b` at `58.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3f27cf0945714b3985a3c3e07089ea00` at `68.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f8b87bced3ac485a957ae09d632f6523` at `71.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0013eff6bd554d1ea6061bb0016b76a3` at `75.2s`.

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1057, "mean_s": 0.175296, "p95_s": 0.3018, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 113, "trace_errors": 113}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b0e1481578594513bc80183e2e1a7edf` at `8.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `299f3f8f25fc45de8f897e3f0cfdb621` at `8.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `957d786c40884ebca45fb6269672145c` at `9.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `050f272fe3cb4697846ef799140124f8` at `10.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3bab6a7b42ef4a32ad2a92d276e3ba4f` at `10.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cde97557d8424c718316e5f441028389` at `11.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9f2eb0b73b1e42ee815eb32509cc2b47` at `11.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `803641d1fc8c49338bea13cedff01d71` at `12.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `96b756174fc6480aada656b7a37b2992` at `13.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4b626e6f3f334fbcbb45e0f0dbe6d133` at `13.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6fd25bb031c54a6e80beec261258c77b` at `14.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1eb847ffa7704b8ea1cdf3cd3e66d811` at `14.8s`.

### R-06 — Model inference and response parsing failures: INSUFFICIENT_EVIDENCE
Expected: Model inference and response parsing complete successfully.
Observed: 1 inference request(s) have explicit pending states and no terminal response yet.
Value: `{"actual_timeouts": 0, "completed_requests": 0, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 1, "post_episode_parse_failures": 0, "submitted_requests": 21, "successful_responses": 0, "valid_empty_actions": 0, "valid_empty_requests": 0}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 1, "samples": [{"episode_id": "v400-blarglike-final_r01_01_blarglike_blarglike", "expected": "response or inference terminal", "id": "9638f8cf65164e5c8eb1701d3ed4b0fb"}]}, "proposals": 0, "requests": 21, "responses": 20, "unmatched": 1}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cc487fb39e844bdd9bd2fc98f5741626` at `233.8s`.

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
Value: `{"blarglike": {"decision_count": 152, "lifecycle_owner_samples": 152, "lifecycle_samples": 152, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 76, "completed_execution_ids": {"count": 76, "samples": ["0075b65881cb4e7197904180cda21e0d", "02c89980ff6c425daabfa1278c556113", "02cf454cd08a4568b8e55e034e8e3bed", "0ce5f23a332a47e29930db8bbb5b54b6", "108f65d9e47f4b39b0c135638c3b6c69"]}, "completed_programs": 76, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 76, "cpu_suppressed_by_lifecycle": 76, "dispatched_actions": 76, "effective_actions": 76, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 76, "samples": ["0075b65881cb4e7197904180cda21e0d", "02c89980ff6c425daabfa1278c556113", "02cf454cd08a4568b8e55e034e8e3bed", "0ce5f23a332a47e29930db8bbb5b54b6", "108f65d9e47f4b39b0c135638c3b6c69"]}, "physical_inputs": 224, "selected_action_decisions": 76, "selected_decisions": 152, "selected_execution_ids": {"count": 76, "samples": ["0075b65881cb4e7197904180cda21e0d", "02c89980ff6c425daabfa1278c556113", "02cf454cd08a4568b8e55e034e8e3bed", "0ce5f23a332a47e29930db8bbb5b54b6", "108f65d9e47f4b39b0c135638c3b6c69"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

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
Value: `{"deadline_comparisons": 0, "games": {"blarglike": {"count": 20, "median_s": 7.789584631915204, "p95_s": 15.733461140887812}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: blarglike: uncertain/unknown 230.800/230.800s=1.000 > 0.500 (uncertainty branch)
Value: `{"blarglike": {"fraction": 1.0, "lifecycle_s": 230.8, "observed_s": 230.8}}`
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 230.8, "observed_s": 0, "program_success_warning": false}}`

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
Value: `{"episodes": {"v400-blarglike-final_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 152 | 18.437 | 2.778430547415107 / 10.39883182104677 | 0 / 152 | 152 / 0 | 0 | 0 | 152 / 0 | 76 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 152 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 21 | 2.547 | 8.811986040172632 / 15.733461140887812 | 0 / 20 | 0 / 20 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 20 (95.24%) / 1 (4.76%) |

Physical execution owners (from confirmed action feedback): {"gcastarter_cpu": 76}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 152 | 2.778430547415107 / 10.39883182104677 | 0 / 152 | 152 / 0 | 152 / 0 | 76 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 152 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 21 | 8.811986040172632 / 15.733461140887812 | 0 / 20 | 0 / 20 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 20 (95.24%) | 1 (4.76%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/152 | 0.0% | no attributable action-effect or objective-progress evidence (152) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 20/21 | 95.2% | no accepted, applicable guidance influence record (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 54 | 0 / 0 | 80 | 27 | 1.0 | 0 |
| 30.0–60.0 | 26 | 0 / 0 | 37 | 12 | -1.0 | 0 |
| 60.0–90.0 | 20 | 0 / 0 | 29 | 11 | 0.0 | 0 |
| 90.0–120.0 | 14 | 0 / 0 | 20 | 7 | 0.0 | 0 |
| 120.0–150.0 | 12 | 0 / 0 | 18 | 6 | 0.0 | 0 |
| 150.0–180.0 | 11 | 0 / 0 | 17 | 5 | 0.0 | 0 |
| 180.0–210.0 | 8 | 0 / 0 | 11 | 4 | 0.0 | 0 |
| 210.0–240.0 | 7 | 0 / 0 | 12 | 4 | 0.0 | 0 |
| 240.0–270.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 270.0–300.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 330.0–360.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 360.0–390.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 390.0–420.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 420.0–450.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 450.0–480.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 480.0–494.66101994086057 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `a8fcae61cacf49e7affe111d79afea0b` |
| 1.2 | 0 | 0 | 0.0 | 0 | `d71ae6b4241749699c06382f68dceaf7` |
| 2.2 | 0 | 0 | 0.0 | 0 | `531c481cb9a94d1e90aea16da578b29c` |
| 3.2 | 0 | 0 | 0.0 | 0 | `84e1aaa9aa1e4ee297387c492afaef36` |
| 4.2 | 0 | 0 | 0.0 | 0 | `3879294025f7460e8e2c37f1e6eeaaaf` |
| 5.2 | 1 | 1 | 0.0 | 1 | `8d4e950c4259405e9f148ea52755aaff` |
| 6.2 | 1 | 1 | 0.0 | 0 | `33cbbe4e521b44499cc9b16364f83fb3` |
| 7.2 | 1 | 1 | 0.0 | 0 | `5e3ac4d24e6543a998d7209c27c83fa2` |
| 8.6 | 1 | 1 | 0.0 | 0 | `da10c046e6d24bd68403d2ad9859c60b` |
| 10.0 | 1 | 1 | 0.0 | 0 | `bb8bb3e49793446d9275ecd8ce04654f` |
| 11.6 | 1 | 1 | 0.0 | 0 | `4daaa3b9bb7a471ca933cdacb4e916c8` |
| 13.0 | 1 | 1 | 0.0 | 0 | `dbfa05f2255e48b0b0b5cb8a699c5e75` |
| 14.6 | 1 | 1 | 0.0 | 0 | `c33c3c654af2497899aa08e4794a5980` |
| 16.0 | 1 | 1 | 0.0 | 0 | `e24fe27f3a4745debc3579f5cae2571a` |
| 17.6 | 1 | 1 | 0.0 | 0 | `84ecbbbdbd044fe5b1e1853424f6a8b8` |
| 19.0 | 1 | 1 | 0.0 | 0 | `3b4a0c510b5d4c96a956e8b454ea6e30` |
| 20.4 | 1 | 1 | 0.0 | 0 | `89dfc40009fb4cd4ab856423a67c0d56` |
| 21.8 | 1 | 1 | 0.0 | 0 | `8029d9abfaaa4fd28aec4823ddcb0b07` |
| 23.0 | 1 | 1 | 0.0 | 0 | `f61d4b1aaa284e7db77931650e63f7f6` |
| 24.2 | 1 | 1 | 0.0 | 0 | `74cebb11d7e94738a0048ee3cb37e8a3` |
| 25.6 | 1 | 1 | 0.0 | 0 | `132c055f4ace43afa180de37cec04af1` |
| 27.0 | 1 | 1 | 0.0 | 0 | `db8afa6e4cd94a5e936bd0f811b32cd8` |
| 28.2 | 1 | 1 | 0.0 | 0 | `ba146a9c11ab46599a9d457b2adefce8` |
| 29.4 | 1 | 1 | 0.0 | 0 | `dc571376a5d644bdb1dc23150c76c63d` |
| 30.6 | 1 | 1 | 0.0 | 0 | `c5342b1497c34bc9ae14d1ce279bf0e4` |
| 32.0 | 1 | 1 | 0.0 | 0 | `b3746c416cc343d3bb9061d36c30dab6` |
| 33.2 | 1 | 1 | 0.0 | 0 | `5d52b13b20a243cebc0bb1414c0bda60` |
| 34.6 | 1 | 1 | 0.0 | 0 | `97ef3fa07b454b2a9c561efecd492606` |
| 35.8 | 1 | 1 | 0.0 | 0 | `12715308f6c44721bb8fb07406a5eb6b` |
| 37.0 | 1 | 1 | 0.0 | 0 | `b167f99610444b1882f755820a4cf51e` |
| 38.4 | 1 | 1 | 0.0 | 0 | `5f6e04dca5b44161b838f0956495be08` |
| 39.4 | 1 | 1 | 0.0 | 0 | `aee580f84be04f9a81867fac0fb3bd1d` |
| 40.6 | 1 | 1 | 0.0 | 0 | `2a6de71df0364b73a29159b90effb672` |
| 41.8 | 1 | 1 | 0.0 | 0 | `2828845a9b794aa99937e55b0c602de4` |
| 42.8 | 1 | 1 | 0.0 | 0 | `2ca7ec2efb964ae487003e363a95a271` |
| 44.0 | 1 | 1 | 0.0 | 0 | `3512d90d7a254a6a9d67755f7b1860d5` |
| 45.2 | 1 | 1 | 0.0 | 0 | `13bcf05175df4a0fb23cfaa7a95599da` |
| 46.2 | 1 | 1 | 0.0 | 0 | `e3fc182ffd504ae195b06ebff6fbd239` |
| 47.6 | 1 | 1 | 0.0 | 0 | `a34328893e064a78bf7993e44238d704` |
| 48.6 | 1 | 1 | 0.0 | 0 | `ea998f410e7247cebf603e39f8f33fee` |
| 49.8 | 1 | 1 | 0.0 | 0 | `101738d3dd964f6cb37bc036ebcca8ea` |
| 51.0 | 1 | 1 | 0.0 | 0 | `68d1d0e87be349b5ad9394070dc99770` |
| 52.0 | 1 | 1 | 0.0 | 0 | `b2db0811d6ca4eeb979e2cd7a6357dc5` |
| 53.2 | 1 | 1 | 0.0 | 0 | `1019cd9e877943638215fd62baf147fe` |
| 54.2 | 1 | 1 | 0.0 | 0 | `3bc9dd6be1064749a7c01d0bc4c1a3e4` |
| 55.2 | 1 | 1 | 0.0 | 0 | `c3640f4938594708a32a8bb33a173247` |
| 56.4 | 1 | 1 | 0.0 | 0 | `970ca2fa8dba40d5a83705ed1f43d49b` |
| 57.6 | 1 | 1 | 0.0 | 0 | `1dcc8eb2d65847b4bbdc92cb5149b8d3` |
| 58.6 | 1 | 1 | 0.0 | 0 | `98b4ef8cacfd4e6db0c89f6a0a8004ef` |
| 60.0 | 0 | 1 | 0.0 | -1 | `b48e4ba32e3349499240c65897b5f0f6` |
| 61.4 | 0 | 1 | 0.0 | 0 | `d77346e4d08c4bf3add0dde80dd153f4` |
| 62.8 | 0 | 1 | 0.0 | 0 | `59fbaf1c81b44d1392cc907bf03de4b5` |
| 64.0 | 0 | 1 | 0.0 | 0 | `581fccb32843428aa92f847c0e8c6eff` |
| 65.2 | 0 | 1 | 0.0 | 0 | `0edaad80365249369cdd078b9befba96` |
| 66.4 | 0 | 1 | 0.0 | 0 | `004f8be4ed844200a331db6a68066225` |
| 68.0 | 1 | 1 | 0.0 | 1 | `2618841346824a28849f25137137fac5` |
| 69.0 | 1 | 1 | 0.0 | 0 | `860aed322d3d47a591b401a8b932abd8` |
| 70.2 | 1 | 1 | 0.0 | 0 | `8034c271661a429b86d1b6e516d0f2bf` |
| 71.2 | 1 | 1 | 0.0 | 0 | `cb5c83465034430e8080b09a5ef3feb1` |
| 72.6 | 1 | 1 | 0.0 | 0 | `b945356216214e72a02d96f4311bc4d7` |
| 73.6 | 1 | 1 | 0.0 | 0 | `72d1f4c704864401a758dae35569f92b` |
| 74.6 | 1 | 1 | 0.0 | 0 | `7db807e14cf54a85b5f8040b52d01d93` |
| 75.8 | 1 | 1 | 0.0 | 0 | `756e9f6439b34f619683f4e4680d867f` |
| 77.0 | 1 | 1 | 0.0 | 0 | `16164f0b67d448db81fb56a9de42ad3c` |
| 78.0 | 1 | 1 | 0.0 | 0 | `ebf23bb219a24769817b2074af8de215` |
| 79.0 | 1 | 1 | 0.0 | 0 | `2ed87eabdb274706bc2b617a8d6de21e` |
| 80.4 | 1 | 1 | 0.0 | 0 | `bf6cb1651b424d2a9bcb5acb2ac72355` |
| 81.4 | 1 | 1 | 0.0 | 0 | `54d589f03dd04b4da17d50a9b654a74a` |
| 82.4 | 1 | 1 | 0.0 | 0 | `2df2adc1a9bb4c20b3773ff099a39202` |
| 83.8 | 1 | 1 | 0.0 | 0 | `6d88aa4a6d2a40a5a3dcdba1bcbb6527` |
| 84.8 | 1 | 1 | 0.0 | 0 | `f874505747c3424aae8e22863442c369` |
| 85.8 | 1 | 1 | 0.0 | 0 | `8e010f4b2970490082262b2df08a6b38` |
| 87.2 | 1 | 1 | 0.0 | 0 | `280728325d3141398d135a24e2c1eb02` |
| 88.2 | 1 | 1 | 0.0 | 0 | `1e297679e58d4234ad7beeb6a89e33d0` |
| 89.2 | 1 | 1 | 0.0 | 0 | `d3ad2b283ab847bb857b78d01755ca84` |
| 90.2 | 1 | 1 | 0.0 | 0 | `f7689f9baece42e0b999d30224000fff` |
| 91.8 | 1 | 1 | 0.0 | 0 | `4d4f2ecad93446419488d3780aeb0550` |
| 92.8 | 1 | 1 | 0.0 | 0 | `1b39af8d8e7f435180eb2b7296566cc3` |
| 94.0 | 1 | 1 | 0.0 | 0 | `e7ca1f0bfebf4eecb5c253309df901d0` |
| 95.0 | 1 | 1 | 0.0 | 0 | `311525e93e464b05a8e54e20fb9c17b9` |
| 96.2 | 1 | 1 | 0.0 | 0 | `889f2d10aa134d62ba4aff72c4d616d0` |
| 97.2 | 1 | 1 | 0.0 | 0 | `3f3e83dddee0453590f9649a0c112ff3` |
| 98.4 | 1 | 1 | 0.0 | 0 | `da408115b19c4f268675baffbe14a387` |
| 99.4 | 1 | 1 | 0.0 | 0 | `04d5badaa4534c238a3fb5eb138ef6bc` |
| 100.6 | 1 | 1 | 0.0 | 0 | `5addbf16ca8c41bab509fbb3954957ab` |
| 101.6 | 1 | 1 | 0.0 | 0 | `868141f764054ba598737a7cd4f6b845` |
| 102.6 | 1 | 1 | 0.0 | 0 | `07a5c262bbd548f1853e103f9691b311` |
| 103.6 | 1 | 1 | 0.0 | 0 | `894f9a6d23c44557ae654da6c16cdc6d` |
| 104.8 | 1 | 1 | 0.0 | 0 | `d70c3ecb06904f3a99913ffee7915239` |
| 105.8 | 1 | 1 | 0.0 | 0 | `c9032e38c3674e4ea273b414e7935e4d` |
| 107.0 | 1 | 1 | 0.0 | 0 | `9b569d960c7e484c83d7d162d4b7f5bf` |
| 108.0 | 1 | 1 | 0.0 | 0 | `989701d59ab14e05b460e1237739c864` |
| 109.2 | 1 | 1 | 0.0 | 0 | `01f604dfdac1436690baf1a51b5f07ff` |
| 110.4 | 1 | 1 | 0.0 | 0 | `6afcdcbdab9946509755fbc1f87cb23c` |
| 111.4 | 1 | 1 | 0.0 | 0 | `8cb44762a52f472daf6bccd70da35918` |
| 112.4 | 1 | 1 | 0.0 | 0 | `d049ac4d381b45bcab94f6f20af647a3` |
| 113.8 | 1 | 1 | 0.0 | 0 | `c1440d50bb244a538b077745cf8ec240` |
| 114.8 | 1 | 1 | 0.0 | 0 | `05439aec215746ed83de064d56deca87` |
| 115.8 | 1 | 1 | 0.0 | 0 | `7e85e215c94643508f7bccb1a2694ac9` |
| 117.2 | 1 | 1 | 0.0 | 0 | `88c1f7b6d1e242478faec73065a5448d` |
| 118.2 | 1 | 1 | 0.0 | 0 | `3d4c8c6c015d46d99950e2f00e415327` |
| 119.2 | 1 | 1 | 0.0 | 0 | `6d0779264b79438a978f269e15b273e2` |
| 120.2 | 1 | 1 | 0.0 | 0 | `e925005a10ff41828cf76545e29d9356` |
| 121.4 | 1 | 1 | 0.0 | 0 | `eb612376f71b4f3fbe0b6f77c7508248` |
| 122.6 | 1 | 1 | 0.0 | 0 | `4e394ee2d5214d119d5bf26b3128dc7d` |
| 123.6 | 1 | 1 | 0.0 | 0 | `e50347b70e804428a9aa813f47a61dc6` |
| 124.6 | 1 | 1 | 0.0 | 0 | `0a54e0811d8b420f9077b69f663b9952` |
| 125.6 | 1 | 1 | 0.0 | 0 | `6046572ff14d45169a1d77a4ab8f02c8` |
| 126.8 | 1 | 1 | 0.0 | 0 | `33d42935ff9141a281b7fbf7cce69d36` |
| 128.0 | 1 | 1 | 0.0 | 0 | `ae6ede3db9844b86a73a558c32138c35` |
| 129.0 | 1 | 1 | 0.0 | 0 | `b3f143b3b8214d35af6191bc8b3de26e` |
| 130.0 | 1 | 1 | 0.0 | 0 | `178f0daed01a4f47b73aafe850b1fa47` |
| 131.2 | 1 | 1 | 0.0 | 0 | `d2e4e6bb87dc4cb79158bde5b155e249` |
| 132.2 | 1 | 1 | 0.0 | 0 | `c7a77762d98e4bfea4c97103f06635ae` |
| 133.4 | 1 | 1 | 0.0 | 0 | `bc8114d3fa004e94ac1fcf48b94b9716` |
| 134.4 | 1 | 1 | 0.0 | 0 | `a7566c11bc74496daf8bd8524372816d` |
| 135.4 | 1 | 1 | 0.0 | 0 | `524c6748780a4d15837fe0b441789c38` |
| 136.4 | 1 | 1 | 0.0 | 0 | `ad8edb47461b4a0594e9dcda7b1430e2` |
| 137.4 | 1 | 1 | 0.0 | 0 | `7ab8da8fa29a4505a481d9dd9f355f04` |
| 139.2 | 1 | 1 | 0.0 | 0 | `e7b0b234ae1c4f99aafbf828f9b34844` |
| 140.6 | 1 | 1 | 0.0 | 0 | `e953812ab459476c8f04e138a27fc659` |
| 141.6 | 1 | 1 | 0.0 | 0 | `5b7571dc61234a94928fd1124bd7ed94` |
| 142.6 | 1 | 1 | 0.0 | 0 | `84581f6acd574ce590f6258b251ef44b` |
| 143.6 | 1 | 1 | 0.0 | 0 | `d2ca4a9ebb8b4ec391277235cf156c9a` |
| 144.8 | 1 | 1 | 0.0 | 0 | `6fc122704355401fb07d8619a87e3fd9` |
| 145.8 | 1 | 1 | 0.0 | 0 | `c7a42606d82f4ca781f28dc105def922` |
| 146.8 | 1 | 1 | 0.0 | 0 | `cee90b7ecd2040a1bc70b87fc5486d75` |
| 148.0 | 1 | 1 | 0.0 | 0 | `63da17faafe14f7c84910a74f7b1f04a` |
| 149.0 | 1 | 1 | 0.0 | 0 | `2209d66a62a3417bbce61392e46faf01` |
| 150.0 | 1 | 1 | 0.0 | 0 | `84d2defb831543fea6ca173fa27ba87e` |
| 151.0 | 1 | 1 | 0.0 | 0 | `e0914ffb145c45328823e152ff5a64c0` |
| 152.2 | 1 | 1 | 0.0 | 0 | `b35bb38c3d554220abdbb56cd52beba1` |
| 153.4 | 1 | 1 | 0.0 | 0 | `126fb516e14d497792a5f855f8a2f37b` |
| 154.4 | 1 | 1 | 0.0 | 0 | `dac8d78e906a4fe2a9fb3b7a8c9df8d0` |
| 155.4 | 1 | 1 | 0.0 | 0 | `5b10b3450fbc4536966cf37497e0dec3` |
| 156.4 | 1 | 1 | 0.0 | 0 | `a4e05c2516f544b98e95d4d30ffdbc19` |
| 157.8 | 1 | 1 | 0.0 | 0 | `194948fd3e3e46c2ae0d820233191770` |
| 158.8 | 1 | 1 | 0.0 | 0 | `43eae1a86c364d6d8394a48e6134da08` |
| 159.8 | 1 | 1 | 0.0 | 0 | `f116f245ac294adcb3931e0af6c7885e` |
| 160.8 | 1 | 1 | 0.0 | 0 | `5126bae11dbb4440b807e69d2aa50a1b` |
| 162.2 | 1 | 1 | 0.0 | 0 | `7ca2fcef4ea64f30bcc0b5f0e0705116` |
| 163.2 | 1 | 1 | 0.0 | 0 | `150065c76d184aea99d27e0426b32a7a` |
| 164.2 | 1 | 1 | 0.0 | 0 | `8c6680167c954e008552fa170f959033` |
| 165.2 | 1 | 1 | 0.0 | 0 | `d20e28bc87a2472c9c53f5b71355cef4` |
| 166.2 | 1 | 1 | 0.0 | 0 | `5459d409fe4940f98567a6a32192dd8e` |
| 167.2 | 1 | 1 | 0.0 | 0 | `b8c740ed74cd47ab956a505c14f0dea9` |
| 168.4 | 1 | 1 | 0.0 | 0 | `5d356e1dcc9a40359ca71794a01fb972` |
| 169.4 | 1 | 1 | 0.0 | 0 | `753a80df109048108480d05799a7f22b` |
| 170.6 | 1 | 1 | 0.0 | 0 | `794fb94b67f44948b6217e683e1554f1` |
| 171.6 | 1 | 1 | 0.0 | 0 | `b341fc095b1d437cba2c85c2f5e8840c` |
| 172.6 | 1 | 1 | 0.0 | 0 | `16036e157375428eaac63fb951af71b9` |
| 173.6 | 1 | 1 | 0.0 | 0 | `5f7736abec66424ebed9b8bbd65b2f64` |
| 174.8 | 1 | 1 | 0.0 | 0 | `9ded2aff07e24ffba027e748e6d129da` |
| 176.0 | 1 | 1 | 0.0 | 0 | `75c1a5e771354e99b9a3c567c9faadc3` |
| 177.0 | 1 | 1 | 0.0 | 0 | `257abc1f6d474487ae97bb8ecac609e7` |
| 178.0 | 1 | 1 | 0.0 | 0 | `c01527a6ca8d4358841d8e461e36b359` |
| 179.0 | 1 | 1 | 0.0 | 0 | `b8c4cefbb57549fc8bc6d8276a4c0cc7` |
| 180.2 | 1 | 1 | 0.0 | 0 | `1f3910ec40124e1d99c2a6363d6bcd04` |
| 181.4 | 1 | 1 | 0.0 | 0 | `887a7ac8513e48cc8e23782744eda625` |
| 182.4 | 1 | 1 | 0.0 | 0 | `7698ea46d12341a3b8597d300910e335` |
| 183.4 | 1 | 1 | 0.0 | 0 | `f4cf9c2fcdfc481d8d8ff2d368f10634` |
| 184.4 | 1 | 1 | 0.0 | 0 | `4540d0106c3740958588ff090bfcd9e3` |
| 185.4 | 1 | 1 | 0.0 | 0 | `debfa407b3f245fd9f9d920271259758` |
| 186.6 | 1 | 1 | 0.0 | 0 | `65d65f8640cc43f8be819b9808395ed9` |
| 187.6 | 1 | 1 | 0.0 | 0 | `26c78aa8f94e4d3ab9a55e5e671f2158` |
| 188.6 | 1 | 1 | 0.0 | 0 | `27d2cf379d054325a9722ddfbfe091bf` |
| 189.8 | 1 | 1 | 0.0 | 0 | `ab8d8f30de9440a4a54e884455c23e60` |
| 190.8 | 1 | 1 | 0.0 | 0 | `528914c32d8e42dd94ecd5b09c8c56e8` |
| 191.8 | 1 | 1 | 0.0 | 0 | `2aff335f838a49f6bb0db9689802607a` |
| 192.8 | 1 | 1 | 0.0 | 0 | `0baf6a45ae214eb3aaf60832eee7f0a2` |
| 193.8 | 1 | 1 | 0.0 | 0 | `f52f18617e3647d6b492ef9669c7d2e2` |
| 195.0 | 1 | 1 | 0.0 | 0 | `23f9bcc4364442718e40faa66483648c` |
| 196.0 | 1 | 1 | 0.0 | 0 | `b09deb393bba42eaa2b3502d8913580e` |
| 197.0 | 1 | 1 | 0.0 | 0 | `9e80d06630c246c0a191d9312804a93a` |
| 198.2 | 1 | 1 | 0.0 | 0 | `d04cdd3db89b4bb4b6cc6d46a44f31fc` |
| 199.2 | 1 | 1 | 0.0 | 0 | `d603b98dd3a3404e802c9cd3e2830a04` |
| 200.2 | 1 | 1 | 0.0 | 0 | `6c4d105e9e2b4ce7ad36f4c42e5d04d5` |
| 201.2 | 1 | 1 | 0.0 | 0 | `1ac0406a001f474eb569bf0175d01656` |
| 202.2 | 1 | 1 | 0.0 | 0 | `ff37878f97924a7e8be9083071c5fe34` |
| 203.4 | 1 | 1 | 0.0 | 0 | `3e84bb52490147b898f6e653d514b6b9` |
| 204.6 | 1 | 1 | 0.0 | 0 | `71b6c49da2794b53b61f192c7dd8df6e` |
| 205.6 | 1 | 1 | 0.0 | 0 | `595be5a60f504be299be9ed669fd130b` |
| 206.6 | 1 | 1 | 0.0 | 0 | `d9aa173243494a2e8f756e52d2b51cac` |
| 207.6 | 1 | 1 | 0.0 | 0 | `52c3e23aac444b7d8e7f5241d4efddcd` |
| 208.6 | 1 | 1 | 0.0 | 0 | `c15ef07ee78748f5b3c20b931a18cc8c` |
| 209.8 | 1 | 1 | 0.0 | 0 | `4f1e9785452d4dadadbaf7094da1b63c` |
| 210.8 | 1 | 1 | 0.0 | 0 | `3d48872e371a42aea86d4bee48dc9674` |
| 212.2 | 1 | 1 | 0.0 | 0 | `01da2aae7c464bc38620a786fbeaeb7c` |
| 213.2 | 1 | 1 | 0.0 | 0 | `b278d8ec335847e196ec09993427f7f4` |
| 214.2 | 1 | 1 | 0.0 | 0 | `80a971b1ebad4ca9b94c7b46698c1e9c` |
| 215.2 | 1 | 1 | 0.0 | 0 | `2017e89a80974fffb50380c3b3ea8bae` |
| 216.2 | 1 | 1 | 0.0 | 0 | `3170ce819bc34bf28221343568eeb03d` |
| 217.4 | 1 | 1 | 0.0 | 0 | `474363f391584aefa5f456d6c32f5c5a` |
| 218.4 | 1 | 1 | 0.0 | 0 | `b60dfcea951a49c49ada3bb07613f8ad` |
| 219.4 | 1 | 1 | 0.0 | 0 | `75c67082637945078ed1b53d2c9866ff` |
| 220.6 | 1 | 1 | 0.0 | 0 | `5b6db392edfa4aee8a98e96da80337fd` |
| 221.6 | 1 | 1 | 0.0 | 0 | `a05bbb118d264e7f93c40b29b7c59cf7` |
| 222.6 | 1 | 1 | 0.0 | 0 | `59d9520a609c4d93a9d33e644addee3d` |
| 223.6 | 1 | 1 | 0.0 | 0 | `d594fceb425b4799a652ce35dea3d7a6` |
| 224.6 | 1 | 1 | 0.0 | 0 | `f55feea3126d4e9fbc500d618afa1dfe` |
| 225.8 | 1 | 1 | 0.0 | 0 | `bcb86816000e41b9aec548677bbbb888` |
| 226.8 | 1 | 1 | 0.0 | 0 | `3a90346232fd45578ffdd344fd79a393` |
| 227.8 | 1 | 1 | 0.0 | 0 | `e08915a149de43cc814f4ebe3107d60a` |
| 229.0 | 1 | 1 | 0.0 | 0 | `9b3b2d13081c4750937690b72dbfa700` |
| 230.0 | 1 | 1 | 0.0 | 0 | `d8736f424423461c9e0735335ab5a51e` |
| 231.0 | 1 | 1 | 0.0 | 0 | `a5f2a9cc8d8e443f93bf21846bada3b6` |
| 232.0 | 1 | 1 | 0.0 | 0 | `930ffec18ea74e17917bd881b42af6d4` |
| 233.0 | 1 | 1 | 0.0 | 0 | `222e9573b90340179e6be6735bebb906` |
| 234.2 | 1 | 1 | 0.0 | 0 | `eb39238307784c248c6829f5b543006e` |
| 235.4 | 1 | 1 | 0.0 | 0 | `973bbad3db194eb595558fdf071ace83` |
| 236.4 | 1 | 1 | 0.0 | 0 | `029b1dd2ab444b5a8cc0f0339404ea18` |
| 237.4 | 1 | 1 | 0.0 | 0 | `aa31325cece64ed49cf237d73043fa2c` |
| 237.8 | 1 | 1 | 0.0 | 0 | `689e6180109a4e5c9c85399f9fd8e00a` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=152
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** insufficient_outcome_evidence=1, invalid_or_erroneous_recommendation=20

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
| blarglike | 0 | 0 | 0 | 0 | 0 | 1 / 152 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=151.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v400-blarglike-final_r01_01_blarglike_blarglike

- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: 9f6ceb0ab6034c529e53a2a9492e3da4
- **3.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 77e9bc14e220481595ddb6193b83b481
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ad46fb8e0450447e804db184c698cd38
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:64; action={"tool": "skip"}; visual=unclear; refs: 6893a7a930e040af91890bc989ff2edc
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 320d03bf46c445e0924041488498876e
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 60621b5257bb490fbca37409212da324
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 48ad2cc9e7e54667a594ee0e3019ee5a
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:72; action={"tool": "skip"}; visual=unclear; refs: 60e13c7388ae49e6900c98679d608f6f
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: b540462f159248c1aa2a67909fe8409f
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 20f97646b3b54e2fab5de26fb6fa2b68
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 232c5ec8c61b43cdb33317e6388c9213
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:80; action={"tool": "skip"}; visual=unclear; refs: 23cb87cffc5d44f28ca381ea258ec0e8
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: e588baaa4bee438aabceea3810d16e3a
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: e28695c2f22c49639c6b9dbc609a6125
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2807978544194bc7b506519715874f13
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:88; action={"tool": "skip"}; visual=unclear; refs: 7d16825affd1437997747c1f6a5fe212
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 0479f36cd0024739a382bb8ad0130f7a
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: dc26b4371da04eda9d2b0cfcb0758faa
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6d4e8f01cba04d1a9362adefecd5179d
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:96; action={"tool": "skip"}; visual=unclear; refs: 287012abd8864b28a53f322150455fe5
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: cd27e9a4061e4c17a626638f9988901d
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 4b5e0083b2834b2ab58cb6a94561340f
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7074e8750b394f41b496026d401cb5cd
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:104; action={"tool": "skip"}; visual=unclear; refs: fb7108acd49046a68eb94f215af8bef2
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 1fed861e67a143328ead87394b5252b9
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 07126f99e7b94d4eb414a31261a1e8fe
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee4fb4497fa54f0cb0cbf78d8af3d397
- **5.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:112; action={"tool": "skip"}; visual=unclear; refs: 9a067876d08346e68247f326deba66e6
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 6ff7ca177adb4413941efe8333e69ff1
- **5.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: 0c195164414d4f309900aeefe933aff1
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5351db94775e40e1ae736362c683f65e
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:120; action={"tool": "skip"}; visual=unclear; refs: cf933a13dc0d4d86a12c19f36b7eaf0e
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 44c9f65968464656a599c41aa89f312d
- **6.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 5e3ad4fb051e4c4fbaaa6dac1ec6e839
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d91c978eb6a4e95841c1c5f088209b3
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:128; action={"tool": "skip"}; visual=unclear; refs: c9810960d8b34ac5ac4622948fb01a1e
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: c509fc596462492a9bdcb5072518f31b
- **6.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: 77f4317fe4fa44ada1b58e92d4297de4
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b333a1785fa34c54af8c090f357bd6e3
- **6.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:136; action={"tool": "skip"}; visual=unclear; refs: 2b287d167ed8421fa5e967be715ca9d7
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: eb7e6f77000140f082660327ecd76460
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: ea766abb79024ed8b15b61075451cd3f
- **7.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e31dda23499408b80a7f9501e3fece7
- **7.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:144; action={"tool": "skip"}; visual=unclear; refs: a021be92c285400b99390aecf94313cc
- **7.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 21e1e8b0bced496ab01803690966c680
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 95bb63c18c8e49c2b65220cbdfb08bc0
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cdf4deeb74e349dc9dbb8849cebb3f54
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:152; action={"tool": "skip"}; visual=unclear; refs: 5c5f957b619941f5bbecb6f99638f739
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 43e325384c9643c4b9eeea0eb340ae62
- **7.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: 247fb2084cf04279b277a18229f3725e
- **8.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be4d6a235c13450b807f245962a6e34b
- **8.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:172; action={"tool": "skip"}; visual=unclear; refs: 906ce0fc4421445a99a5b5342d781173
- **8.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: d7ff6b63a73a4f5ab4a227352c3cdafc
- **9.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 3b009481597243e5b49d63615ec69750
- **9.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02f16644f6fa45a3ad4252e6e5c15b40
- **9.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:196; action={"tool": "skip"}; visual=unclear; refs: 3a23556fce354a0aa640db9ec9dd2ab7
- **10.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: f6172dbc7d704817b587a6445627380b
- **10.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 319b72b973cb4a98b6c33cc617a58eac
- **10.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ba33b4502674d6cb9d68156bcd02750
- **11.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:220; action={"tool": "skip"}; visual=unclear; refs: 7dc20074ba2b497ca8e95a9716c85fb3
- **11.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 149a0e526a004d759edd3ed2fc1d488f
- **11.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 8beb5429387d417ba8e893847340fffa
- **11.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2615d2b88f274425b5a3df235f7f4837
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:244; action={"tool": "skip"}; visual=unclear; refs: 5ee3d7bb3f6d42cca541b24c944638ae
- **12.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 2ad995f1251c41fa830b4694fba7dbd2
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: 8c32fc666f62430a91c47bc8f1453533
- **13.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a8c488f8a63a405daed88e164da7c077
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:268; action={"tool": "skip"}; visual=unclear; refs: a94627502cd649988b308327f224258f
- **13.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 9f236d5ec904495abbae951f458ecc6a
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 848b8dd3a99e45ac8d3d817415eb2299
- **14.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a4dea89c802e4943ac8d332405c6bfe4
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:292; action={"tool": "skip"}; visual=unclear; refs: 167f2fa5182f4f4e8fa041092ae3f06f
- **14.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 94725354cb4041f3a3f8b89aaebfe85c
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: a1ffd6eae455415191a679e5f5b6e232
- **15.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3fc0bc9c87fb4b859b9522e828732dc0
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:316; action={"tool": "skip"}; visual=unclear; refs: d442ac745d3b4e988d6f31cc892ff7f0
- **16.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 27bc9c38b791470d90e7e80e568d395f
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: e38c36705a574561b6c8bbb2327d7ef0
- **16.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a8e64f0909f2482c9b351ff071d099a9
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:340; action={"tool": "skip"}; visual=unclear; refs: 633d850d89904a61a160933db53b1056
- **17.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 48601ff6ec8f4be58bb13483969e6850
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: f17ff7527a42496c8a5d323d3963127a
- **17.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d9a293763004669a733de9f14a26d5d
- **18.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:364; action={"tool": "skip"}; visual=unclear; refs: 1b5a224e120647318e0529e03a2e94f2
- **18.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 597e2af7b1a44b5f96c61045631caec9
- **18.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: bb08668d19934a77927567a7838f7d95
- **19.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f3e3b4e5e25414ab1dc79ee6a8f6a4d
- **19.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:388; action={"tool": "skip"}; visual=unclear; refs: eefb785ac72c4373bfddee1258684fa9
- **19.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 52d5eb063fcb4d09b3ff22044ddd2614
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: f79f21433d31420d999f3a3f8e842282
- **20.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 895d62143d75424889c0e53ef261832d
- **20.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a3f9abf74bc496da7b9a67f4499f27a
- **21.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:424; action={"tool": "skip"}; visual=unclear; refs: 37d8564174a14a9ea1a3d93975655181
- **21.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 51f43f5100964893af9ba3e3e8dbe54f
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: c6c5513887f5495ca578d3727988187b
- **22.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 69f5b78030b94638b6a741b7b49349af
- **22.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 743f12c4c4ff4323b1c29bc2908c5df6
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:460; action={"tool": "skip"}; visual=unclear; refs: 41784d74b6a8428197e5f694ae451f5f
- **23.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 65144f8c57154fd1bde65ec02d276df4
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 071ec4af1f3a41679f2f7d3cb9c5f155
- **24.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5f0b7ae634f84482b11694308d51c58b
- **24.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9568894e54dd4e13a32acdf7f418b350
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:500; action={"tool": "skip"}; visual=unclear; refs: 49acc23b665c4578b5eefbabec6b5b03
- **25.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 84942535968a4a24a1b50e8be9639719
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: 3cb06de423ab45fbaf6ae82f7a741463
- **25.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 315cf50b48474b4f872ca401128f9cee
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"tool": "skip"}; visual=unclear; refs: b890aaab364248c79175440bb8a243ec
- **26.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 63f9a2e0874646d8bd869412c3db36ad
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: ef077de9bc984473b3182f8e0aabab4f
- **27.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3a5b0fa3b826464094af8ba58634850e
- **27.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3af9b83f04854a6cbc12d2fa122402e5
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:568; action={"tool": "skip"}; visual=unclear; refs: 31bf22ed7285463a88885ae5b9feca42
- **28.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 3885648cf0564f0b9c20f6491791235d
- **28.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: c634518d1fc44506b11c867ee7a5c5c6
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 8b89f1a2fd0943268ebdf185d05de8e2
- **30.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c0d05a2669d3441f8b405d70044f13a4
- **30.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c61f223558c04e9f875260ac4d29db6c
- **30.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:604; action={"tool": "skip"}; visual=unclear; refs: 2d97fa719a1f45f9a9ae250ff32220e6
- **30.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: eba13268de0d41c381c8c50732462f27
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: 5a59ff127e074e48bb53f1e5f11e1c62
- **31.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe7b88e7d5554ffc878f8d11190880a3
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:640; action={"tool": "skip"}; visual=unclear; refs: c0ca06caa4964a22824fe3414d9c70e2
- **32.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 8e9cb507649f4399bbab83464dfb4b9b
- **32.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 8d0bc286c1fa4330bed1aa1bd3279a3b
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: 7628a18de3f8427586c6ef70993a3b47
- **33.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e4acbd845e0d4ee2ba9dd1d4b507eeb3
- **33.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3250c8651d0945239137761236fe47f3
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:680; action={"tool": "skip"}; visual=unclear; refs: 638ff636ac68490cbbfa5f6591782985
- **34.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 0a6a6d475287479eb8fe656ba1e38329
- **34.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 19cec42568664b23b0c011b652b4e2e8
- **35.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 1cbe7b61c90d42268a6f0f36da13dc73
- **35.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fd0c1af03e1c4d179432fc28943b24ef
- **35.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cde5bc61352c4487ba2e733db506c40f
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:716; action={"tool": "skip"}; visual=unclear; refs: 8c0cce527e9f4e178bd2f72f05101f5e
- **36.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 00b91ee1b9e34b5ca1c41f92144ffe1f
- **36.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: f8a7e5ee196e46aea880b91d1ce51bf3
- **37.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1bea9c5ae4f546b2a8cc57c624c1c745
- **37.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a8366251414743aaac6fda68ca30c83c
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:756; action={"tool": "skip"}; visual=unclear; refs: 8e67f864cdf746f6a08be3eeb8c445fd
- **38.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: b86d0fd6e6924e50b85d87f41ff3d4a2
- **38.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 1f22061522e04920b29fd35661aa4e31
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: f7136a52bc8d419b9c77c3f5c6e298f3
- **40.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 28a0e98dcadf455ca878db3cb8c615aa
- **40.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b2c3dd0283247b29a19adbe4ba6f4b0
- **41.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:820; action={"tool": "skip"}; visual=unclear; refs: 1eed3484886d400d8f9eb1f7609acfb7
- **41.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: adfee9c3d817447fa5c1d64d0455cea5
- **41.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: cabfe1e5eecc41d6a202d412fde083cc
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 66e0a1b53a6a45fca22082f307b200e8
- **43.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 812f4a1ff9d74d369cfd264dbb871e1c
- **43.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 606ad1ff2d714cd898a2902c7c0937ba
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:884; action={"tool": "skip"}; visual=unclear; refs: d83b6629f1fe4c09a77896cf2ec39d86
- **44.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 5255b2cfb79c4e37803a0662ed7a17c7
- **44.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 6047f5ce0fb34921bdba9c1169bed5b9
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: fa822beb836749f2a7211dd0b149a97d
- **46.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 34c70c50823b45bca67e0afd2fbc0c63
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e1aeb8a842f248bc8384b4359899eef4
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:928; action={"tool": "skip"}; visual=unclear; refs: 8fe663049f6d4d1a99d0341b76158c94
- **46.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 3dc470b89fb546a9a03722aa7c2dcedd
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 673b5d7eb89e4f859552350cce26e221
- **49.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 92ce71d165354c0f9ff0887b55b97030
- **49.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c064268d6804cf0b7c8111711171586
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1004; action={"tool": "skip"}; visual=unclear; refs: 50960a96e05643389210a9a9ad716d58
- **50.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: c7696359e8ab4193806dabfd704aea4a
- **50.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 6205661752704b2498634d73799ac8c8
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: 8ece498c28db4809ab45eef073eceb62
- **52.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a98c9b245e88444d8212f1856fb786dc
- **52.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f10c128c4da48fe8a6652df33285d89
- **52.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1052; action={"tool": "skip"}; visual=unclear; refs: e658a06fc97b418e928cd65f58929c0c
- **52.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 0fce4b15dea14e868041161b70d72a51
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 1f5e671d2136408f9ecd1940ea7db161
- **55.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 419a63286cd84f2f9427d7dfd47000e9
- **55.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 057b7b54f160407f917bd618216b8c64
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1128; action={"tool": "skip"}; visual=unclear; refs: a03754b18a7b4557835a6ce68afa10d9
- **56.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 399259cf83d04afdafdc0f42140e53a3
- **56.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: ceb58a32218141a0b9aa6874271e0b89
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 6e9919851bc04818b4c2a7403df95c0b
- **58.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4dfed83932cc4ed097823e176b30f2b7
- **58.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e291349708424226b91f96d0ea4d4ca2
- **58.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1176; action={"tool": "skip"}; visual=unclear; refs: 04f7bda19e824ca7a61140e7d900e2a8
- **59.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: d3557502037642f4bacadccd83ef192a
- **59.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 0, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["r"]}, ; visual=unclear; refs: 6d1ff56d8ddf4944bdf208a8c0f7eeeb
- **59.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 315dd042b2004de7a30fe2e7645d62a1
- **59.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1192; action={"tool": "skip"}; visual=unclear; refs: dcc2a5fa5c214b71b59de4b792f7c9e9
- **60.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 584265d1aed94aeeac484ded3b2c966b
- **60.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1212; action={"params": {"steps": [{"buttons": [], "duration_ms": 0, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["r"]}, ; visual=unclear; refs: d3d5adb84f5b4c8aa987d0dadf145bec
- **60.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3720cf7b1e8044b49f053ebc7a1e100d
- **61.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1228; action={"tool": "skip"}; visual=unclear; refs: 831980384bdf43efb69e59bbf76ebc06
- **61.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 3b4c59da57334a9188a9c6470ab20896
- **62.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1244; action={"params": {"steps": [{"buttons": [], "duration_ms": 0, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["r"]}, ; visual=unclear; refs: ad6bdf223e1d4d178b0b3873779738cf
- **62.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ace4f3d215924faa9b3497f82b58d6e9
- **63.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1260; action={"tool": "skip"}; visual=unclear; refs: a3c8a222112945dd9906f220dbe65902
- **63.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 172a1c7991e94bd6ba3cb366cf3024da
- **63.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1276; action={"params": {"steps": [{"buttons": [], "duration_ms": 0, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["r"]}, ; visual=unclear; refs: 62f48812d8ca4516a0f4f1bfc09106c2
- **64.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 234e36e4f7314af581e4b66bef183d1f
- **65.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1304; action={"tool": "skip"}; visual=unclear; refs: e0729b28774d4546bb73fd33107c7f44
- **65.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 5, "canonica; refs: 42cd9215c18743248e1d416b25faf3e2
- **65.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 2527bc54bce74555bf77df18a106e07f
- **66.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1332; action={"params": {"steps": [{"buttons": [], "duration_ms": 0, "keys": []}, {"buttons": [], "duration_ms": 33, "keys": ["r"]}, ; visual=unclear; refs: c200b662e453401bb3f903a55a24e10e
- **66.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 1, "canonica; refs: f5dee1871316412685ea4de0b1e618e1
- **66.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f69d729187be4f80a2fc16b6594a39de
- **66.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1336; action={"tool": "skip"}; visual=unclear; refs: b61965404cd34fca968278c3f9af890b
- **67.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 84ff9f55451348be9bd484e872a1029d
- **67.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=appropriate; refs: 2e008f8f3ecd41babc7d5924bc88b3a4
- **67.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 47f625cd657644a0b613559d9ebd9043
- **68.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1376; action={"tool": "skip"}; visual=unclear; refs: 3f27cf0945714b3985a3c3e07089ea00
- **69.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 98507b6875d1424c965865a46b82e535
- **69.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: ff0465382c514ebb912790d4e95e429e
- **71.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: f8b87bced3ac485a957ae09d632f6523
- **71.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c3f1e36d2da44a8ca851ab3648f13575
- **71.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1cee1da9cd8b4321b0f0f09ee88f60f0
- **71.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1436; action={"tool": "skip"}; visual=unclear; refs: fcb032e7a15d4185ade06e88b05b6e1e
- **72.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: ef8884a9182644bb96953dbe5fd1dacc
- **75.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: 0013eff6bd554d1ea6061bb0016b76a3
- **75.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3c7c5cf38a824dba9cccc5b53bcbd207
- **75.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6bac0a969ff14729aee2700f670fdb62
- **75.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1508; action={"tool": "skip"}; visual=unclear; refs: 92d9e192752749ecad01bb6a941b3b16
- **75.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 67a9e894346743b2a9c44398d9ecb4d1
- **79.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 03d469b39375428fa7cdbd7f8c0b0da9
- **79.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 201b7b1ab76c41a1a47f6aba1b9e6878
- **79.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0dab3c2709fa4888b829eb24829759ab
- **79.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1584; action={"tool": "skip"}; visual=unclear; refs: 3a98ed06420848ac94b9652171d53f8b
- **79.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: faf57bee95e24b8a8e705d93a332b8bc
- **82.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: ba67e5cdda7f41abbce38f8b068ec6ab
- **82.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a84456d513d04419aacda386fcce2446
- **82.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c23479a318eb41d4a4cd200a481ce815
- **83.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1660; action={"tool": "skip"}; visual=unclear; refs: 99dc3d41ebd248a0a6a576a3aa8a018b
- **83.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 3e410184dcc1405a9672572d9baaadc7
- **86.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 4ca07ba63ae74d3b9db47eeb4ecc1a2a
- **86.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e29f969a50cb4c7198cea1ddf00178f9
- **86.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f73e08638b06403f963d2f647057779e
- **86.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1732; action={"tool": "skip"}; visual=unclear; refs: 24411d59897645abba965bc4dc89d069
- **86.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 1a3edddaa03c49a3aebe4713fccca0ba
- **90.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: c879e5837b1940ff903a0302e4c819d9
- **90.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 98285511fcdb4fb9bef4f4a59bac4557
- **90.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b144521497b347d19a4d9a1960420630
- **90.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1804; action={"tool": "skip"}; visual=unclear; refs: f4e9c73c5b484373bccd2300c0275137
- **90.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 2fe2340f032342309c27b5722ce2a3ed
- **93.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 863d3addf5224305a80687cc2900a6a7
- **93.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cdb71e610dcd45af83fb17e970a309cd
- **93.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18a1c98942094662aaecf810eea08913
- **95.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1900; action={"tool": "skip"}; visual=unclear; refs: 729cd7614fd94e34893fd33796fdebef
- **95.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: e3dc76f116104af38e9b633913ced8f9
- **95.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: ebf8fc8e02f34805bd0ec7f431fe726f
- **97.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 625569f52bbb45828cc9c19a235a0530
- **98.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b8b250fa69d04e03a3917aaa3b973d63
- **98.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f10119310b94a768b547d0c5855a99a
- **100.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2000; action={"tool": "skip"}; visual=unclear; refs: 2c8d700fb5b14d60b74214d997d778dd
- **100.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 3803b72437f04b58842468c1ff4c9832
- **100.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 64c8d05464b34392958fc77e02279a11
- **103.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: 582d2a3060ba4405a83b43973fdd35f8
- **104.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 13334e046bdf4209b177a68cfc01b8dd
- **104.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d61183499dd5441285093de1ad98a28d
- **105.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2112; action={"tool": "skip"}; visual=unclear; refs: e845af12790247af891b326964211633
- **105.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 85fc8375a1ca4f6bb12bd353fbf1eda1
- **105.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: fdca113d873b49259edd1d4f14365d43
- **108.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: 7357ef3c381a4caba1576b979ea7ec5d
- **108.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 476a3c57837641e8b1cb1d788a739c8b
- **108.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f6f7634c6b346a68c6e941075874d38
- **109.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2184; action={"tool": "skip"}; visual=unclear; refs: 8a4433df5be84652bc1400ba4d003ac6
- **109.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 19753d01f36240d78bfe34b05d3af8b8
- **112.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 2f8fc91abc394c6a96b9cc8b0c254254
- **113.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f1fc3090f5894d06a8779c44cdd1ebde
- **113.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46895a8378d541069e32fc3d82965011
- **113.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2260; action={"tool": "skip"}; visual=unclear; refs: 5f95d0335e004f91a03eaa583ac582f4
- **113.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 637fc054bfa3495abccdc7bcd5675d68
- **116.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 1db5a0bea20c47a0a0d0edade1237c9c
- **116.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 93d8a3b72d4c4aa99de0308d79968f3d
- **116.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 41d3145a29d94fe696a061ba3913eef1
- **116.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2332; action={"tool": "skip"}; visual=unclear; refs: 48119cf4f0c741fc8da7908b2b6b7e3d
- **116.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: ac2c3bcfaaf845e4a62b3901a300ab6d
- **120.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 1f0bd50857224cf4869ef222d33467f3
- **120.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8f3f9a93e062496687986fc169492222
- **120.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2b5a84477d24857a2fd23238e351dc3
- **121.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2436; action={"tool": "skip"}; visual=unclear; refs: ccf200432a954a20b696edb8c4a09878
- **122.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: b07d656d7d694a5bb7196107342b56bb
- **122.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 5ac00f61974c4b7997b02e2e6eb3b23f
- **126.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: 1def183d114c407d8a78910e1d791655
- **126.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 03cf865c9d394185bd6a1ebd1ff9f236
- **126.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d572f736893b4b88a85bbf174c87e010
- **126.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2528; action={"tool": "skip"}; visual=unclear; refs: 839341ef4f404397b601dc8ba54224c7
- **126.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 777b3b06e74143f1b48703efb4cf1761
- **130.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: e58c155e5920491db805e2b18e840783
- **130.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 768959879dea4652af9f35ba68496413
- **130.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a81defa2e6d4f8fa5bece88c2209bfe
- **132.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2652; action={"tool": "skip"}; visual=unclear; refs: 76be2c719a094a4ebdc1522a142baa5b
- **132.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 4cc88094c77a40a898ba3406498084f4
- **132.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: f4486d24923d4898a9f4a4f9b20f381f
- **137.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: e3c8a8b3fb7748fe8c5b00b0edbe2d2e
- **137.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3ffb0035150447a3a5782e19a396d5d7
- **137.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4d3c56e442fe4f12966214cee45b4a90
- **138.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2760; action={"tool": "skip"}; visual=unclear; refs: 36f0289a439542ebb258b0de2f988d18
- **138.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 60e6ee428b184541af8e485e1767c21e
- **139.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: dfd6293b050043328e0e9f8a76386c74
- **139.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9f8959962c6b47f782575b64b9656b6d
- **139.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 039829fe33884e06b190b9ddfb03c211
- **140.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2800; action={"tool": "skip"}; visual=unclear; refs: b3efa56d130047ad879643162e175056
- **140.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: d70da1a273f142e3beaad9fafd3a1034
- **143.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 00e21e382b5c49c0ae8f767707bd20a8
- **144.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c7b6f4b7c13042198bc5f6ac9a0cf632
- **144.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 778ccb8d77654d65b6a86d014b483f3d
- **146.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2932; action={"tool": "skip"}; visual=unclear; refs: e9f5c6411e8b4a7f88068a7fb8089d11
- **146.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 204b070ee36d4f3599705bc1bab0ac20
- **146.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 4f6c1bd73d154c96abf9074f9991d1b9
- **151.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: 83c3aed594784c819479940e1870d4de
- **151.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 56236e5acdf64c7d948863e6eb1027ba
- **151.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9a29a4ea515347d48c6079feced85796
- **152.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3044; action={"tool": "skip"}; visual=unclear; refs: 413909fc1df745679850450e01837847
- **152.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 7b6db9464580447b8942c10a56ce0b6a
- **156.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 566684a1c9244beb8177f8959949f8dc
- **156.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6d50a49461df4d0892e7cd96b285406d
- **156.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7392f38c5f54d8eb0d5aa4d83cf2fa8
- **157.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3140; action={"tool": "skip"}; visual=unclear; refs: beb24b59c8da4f578774b05433b31678
- **157.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: ea74f09581d84aa38121bbd834fe7b07
- **161.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: 62990a6bff404d9da1e7cef42e2b6b4b
- **161.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e43e5ef57dfa4d3e8a11d3574b981a25
- **161.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7129300dc7e24797a3ae169bad01e052
- **161.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3228; action={"tool": "skip"}; visual=unclear; refs: 13b370d1fb504f0fad146cbc6fd25306
- **161.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: b7e74d77e702485688a82e03f16fb490
- **167.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: 4a0fd8b8d9334b10ab07a750f166a908
- **167.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a597c2e006fc40b4905de1066f1d058a
- **167.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f974ba36d1594a0f8c13ea44f5532e91
- **169.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3392; action={"tool": "skip"}; visual=unclear; refs: 2607ae2fb87643b6a3b584c5518391a4
- **169.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 899ee91ce42040469214a0287ccc2a2f
- **169.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 8fd0dd5557034de48e7c0e588dab5edf
- **174.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: 284e762643f0457291be16809c656eb3
- **174.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3d2e03677ee84002a9105adeb47c9a51
- **174.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b7933466225a4a10a324ed95e92f1dc6
- **174.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3492; action={"tool": "skip"}; visual=unclear; refs: 4093eb707cc14e86902e3ff22fba18ea
- **174.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: d528107a7a61406cb4759d4bf21cf80d
- **179.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: bd26bef77d52452497772c09f418081c
- **179.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 32d5246f8f6d488aaf3e6cb230c658c2
- **179.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc6ce0e4f5eb46a8913c954cf9faad4e
- **180.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3600; action={"tool": "skip"}; visual=unclear; refs: d2283728d9ca41f2b72503b3294f69c7
- **180.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 091b4fc3a0ec41a99a6095a338490f30
- **185.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 849964bf393d400eb3dc22d0224487de
- **185.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 527d8459950a4c02a1913f706dff79dd
- **185.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5fe083030acf40a98debd37c2b6a2e67
- **188.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3768; action={"tool": "skip"}; visual=unclear; refs: 916d79f1dc594c4d9cc12e2bb80e279a
- **188.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 0ab0753145a24c46ac56f088d5e5c3b6
- **188.60s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 17fb9eecf2284765be463c4bb52bcb1f
- **193.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 33, "ke; visual=unclear; refs: 419f0cf0e1bb43aca253a5d972f23d20
- **194.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ef8a54c263cb446dbfe8eea8611cec8d
- **194.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f8201cad22e14e66b848ac2aab9c1f66
- **196.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3936; action={"tool": "skip"}; visual=unclear; refs: f81ed95069614983823599948c5db2c5
- **197.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 1a63f9b9c76a46b5815e36ca2a304463
- **197.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: dd2d9e7b586e460ba5aa4de439f5d89a
- **202.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 33, "keys"; visual=unclear; refs: 19fa93c3eb034abf839722db4eb45ba9
- **202.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 62bf98e5e9de452ab5f5d45d1eba43ad
- **202.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 03a713bef2bc4757843aa79b87049eef
- **203.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4064; action={"tool": "skip"}; visual=unclear; refs: cdd4e5d108564a7f85ce727f6e8f443f
- **203.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 9c9ff58814124a4cbbf4db35b5ed3e14
- **208.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 504694b309d34c288ebeb36f5f5dba12
- **208.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1a1e0fbea8c649a2833b98d0cde4a383
- **208.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 57b8046c327544768a81f810bdc3cfe6
- **210.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4216; action={"tool": "skip"}; visual=unclear; refs: 44348facee0c4b8986565a3a2a7bc7a8
- **211.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: fa16a8e933b64b139b85430c698ab668
- **211.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: d5535fa7a17842a79a4f04c6184336d1
- **216.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 33, "key; visual=unclear; refs: f603c7654c284e11b0d0c74cba1817b7
- **216.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fb701b88d28c466ea8827ca8ad181575
- **216.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1bbb9713ab92436db05580445929d4ce
- **219.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4384; action={"tool": "skip"}; visual=unclear; refs: e9b6a39b360b4fef82a2aa3ae14e92b7
- **219.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 8ed048f342fc4befa936d5a3a077f213
- **219.40s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: 88a4a066e02d4519903d04338282614e
- **224.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_; visual=unclear; refs: f8cd3f572f4d40fd96b47109f6668cd6
- **224.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: efb5e3beac6f4318bbafee97ce6cb582
- **224.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88f6da257c2e404da1db7b3d6b04a9a7
- **227.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4552; action={"tool": "skip"}; visual=unclear; refs: cae4006812c345949d27fd6f5ba6a94c
- **227.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 6, "canonica; refs: 7f991f84bb9f4d69a9d1d42ab1a4db1d
- **227.80s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: d294e18a1c52412ba9a5e4c63ad1a5e2
- **233.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration; visual=unclear; refs: 6a0447e093ea48718e8bbc2c8ff0a704
- **233.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 96102c23203042e395517c3abff945c6
- **233.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72bf158bf65a46e78286f99dd75e9963
- **233.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4676; action={"tool": "skip"}; visual=unclear; refs: b6127a1a6bf045db9df01e9c631e9ef6
- **234.20s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: b5d8a5300d3e46678f2fd2c5297c7223
- **494.66s | G4** Inputs released during interruption; refs: 6249c15ddf754920abbad11a2acf70c5

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | strategic_llm | 1 | 0 | 0 | 0 | 1 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | strategic_llm | appropriate | inconclusive | 0.66 | unresolved | `2e008f8f3ecd41babc7d5924bc88b3a4` / `gga-1:blarglike:1344` | Inspected the supplied pre/post pair: the selected down-right movement points through the visible open corridor. The player has no discernible displacement in the post frame; this supports a visual direction judgment only, not an effectiveness or causal claim. | 2e008f8f3ecd41babc7d5924bc88b3a4, 564896e241264fbb88a85e0104ab32d3, 3ff17d5c5aa0419284afb642248523c2, bcdfcce2b93843c38efaba40a3513406, episodes/v400-blarglike-final_r01_01_blarglike_blarglike/screenshots/frame-000001344.jpg, episodes/v400-blarglike-final_r01_01_blarglike_blarglike/screenshots/frame-000001352.jpg, episodes/v400-blarglike-final_r01_01_blarglike_blarglike/screenshots/frame-000001344.jpg, episodes/v400-blarglike-final_r01_01_blarglike_blarglike/screenshots/frame-000001352.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 4; Not applicable: 6; Partial: 9; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 3, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 3, "timed_out": 1}

Classification freshness: `current`; classification duration: `56.392s`; investigation duration this resume: `454.734s`; cumulative investigation duration: `454.733s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1242.879s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V81-02 | incomplete | incomplete | 93.807 | 200.0 |  |
| V81-05 | incomplete | incomplete | 80.966 | 200.0 |  |
| blarglike:long_inter_dispatch_gap | timed_out | timed_out | 200.382 | 200.0 | TimeoutError: investigation exceeded 200.0s wall-clock budget |
| V4-B01 | incomplete | incomplete | 79.578 | 200.0 |  |

Codex reported 4 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


