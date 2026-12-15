# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2", "benchmark_version": "V10.2.64-lumine2", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "Lumine2-EN", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "lumine2_blarglike_60_seed67_corrected2_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.64-lumine2"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 1302, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_attempts": 126, "inference_events": {"count": 126, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.24050926500058267, "latency_s": 0.2617232799966587, "observation_id": "gga-1:blarglike:8", "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.16507713800820056, "latency_s": 0.17982111299352255, "observation_id": "gga-1:blarglike:20", "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.1666995879932074, "latency_s": 0.182286341994768, "observation_id": "gga-1:blarglike:28", "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.15801106100843754, "latency_s": 0.17329550499562174, "observation_id": "gga-1:blarglike:36", "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.15808653400745243, "latency_s": 0.17392051400383934, "observation_id": "gga-1:blarglike:44", "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 126, "tokens": null}, "bytes_written": 1532364, "dropped": 0, "dropped_essential": 0, "events": 1265, "finalized": true, "flush_complete": true, "flush_duration_s": 8.321698987856507e-05, "instrumentation_overhead_s": 0.058761070045875385, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 38, "saturation": 0, "serialization_s": 0.02524396411899943, "total_instrumentation_overhead_s": 0.058761070045875385, "trace_bytes": 1532364, "trace_writer": {"bytes_written": 1532364, "dropped": 0, "dropped_essential": 0, "events": 1265, "flush_complete": true, "flush_duration_s": 8.321698987856507e-05, "instrumentation_overhead_s": 0.058761070045875385, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 38, "saturation": 0, "serialization_s": 0.02524396411899943, "total_instrumentation_overhead_s": 0.058761070045875385, "trace_bytes": 1532364, "write_errors": 0, "writer_busy_s": 0.05584840780647937, "writer_terminated": true, "written": 1265}, "write_errors": 0, "writer_busy_s": 0.05584840780647937, "writer_terminated": true, "written": 1265}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 174, "mean_s": 0.080692, "p95_s": 0.0929, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 120, "mean_s": 0.2856709855835409, "p95_s": 0.545235223005875, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 174, "mean_s": 0.243617, "p95_s": 0.3139, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 41, "trace_errors": 41}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `afae30595f6c4fcb9a3d49a947290bc2` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c151a74ad6924f809aab1d5147490fd6` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `466d73e1a537491ea83e5be7a7b6a5c4` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bfdd22ef0b8f48c38c3b7638eb76e2e8` at `8.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `66b5805b04154ee0946ca607340102bc` at `10.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cfe2a26efde14084bde632da9344c05f` at `10.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9c3b3c95562a4c87a185b5fd9cebda6a` at `11.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `db04a0e3924e4e6ba58fa24043765972` at `12.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `71234a8c29614e06b2a82304f2a912e7` at `12.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7fe0cac0ae5848daa7817ceee70715f7` at `13.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a7d1f0b83a444ef9a1551749e5e80e54` at `14.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0a428ab7edcb4393891641d0a6fc8e73` at `21.4s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 126, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 126, "valid_empty_actions": 97}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: INSUFFICIENT_EVIDENCE
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Lifecycle evidence not available.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 0, "responses": 0, "unmatched": 0}`

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "official_executor_teardown": {"count": 0, "samples": []}, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `{"count": 3, "samples": [{"duration_s": 14.2, "end_s": 15.0, "first_observation_id": "gga-1:blarglike:16", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:292", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.8}, {"duration_s": 11.0, "end_s": 26.4, "first_observation_id": "gga-1:blarglike:308", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:520", "lifecycle_owned": false, "preceding_execution_id": "ce72e7b92e9c44a38633b58101a0b5c0", "start_s": 15.4}, {"duration_s": 8.4, "end_s": 54.0, "first_observation_id": "gga-1:blarglike:912", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1068", "lifecycle_owned": false, "preceding_execution_id": "b2cf588865c449da9a7bc30996516f6d", "start_s": 45.6}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b25da4fdf9d74fee85d3e1ab5f136ea4` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `252e4b2165714fec8470b6fc9ebeb91d` at `15.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `223fe3c0760a4828b2f15ef518ee0d17` at `45.6s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"blarglike": {"decision_count": 120, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 7, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 120, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 25, "effective_actions": 7, "physical_inputs": 251, "selected_action_decisions": 120, "selected_decisions": 120}}`

### R-13 — Action persistence and cancellation: INSUFFICIENT_EVIDENCE
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: No terminal action execution evidence was available.
Value: `{"cancelled_fraction": null, "execution_states": {"started": 120}, "terminal_executions": 0}`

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
Value: `{"episodes": {"lumine2_blarglike_60_seed67_corrected2_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 120 | 93.493 | 0.2856709855835409 / 0.545235223005875 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"lumine2": 25}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 120 | 0.2856709855835409 / 0.545235223005875 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 62 | 0 / 0 | 38 | 0 | 0.0 | 0 |
| 30.0–60.0 | 58 | 0 / 0 | 213 | 7 | 0.0 | 0 |
| 60.0–77.01138009299757 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `de110ae65ab149409f53e043de8097f6` |
| 1.8 | 0 | 0 | 0.0 | 0 | `0d7b8932b3174a1881fb7b84d29cb106` |
| 3.8 | 0 | 0 | 0.0 | 0 | `dab646cf50714eda8465a28f77d3d770` |
| 5.8 | 0 | 0 | 0.0 | 0 | `fe4111e2e5ea45ee98d6223dededc436` |
| 7.6 | 0 | 0 | 0.0 | 0 | `8c7b07d088fa42f8bd22bc1d3d1042f8` |
| 9.2 | 0 | 0 | 0.0 | 0 | `d1c40886634447aa93c83aec92de2f69` |
| 11.0 | 0 | 0 | 0.0 | 0 | `013a45269ff6449aa68a24c10f51152d` |
| 12.6 | 0 | 0 | 0.0 | 0 | `be0e51340b034aa598960753d38131bc` |
| 14.0 | 0 | 0 | 0.0 | 0 | `b832954415764bdf9d4d54c37bae28ef` |
| 15.8 | 0 | 0 | 0.0 | 0 | `f5264cfa7edb4cdf88850474297efd95` |
| 17.8 | 0 | 0 | 0.0 | 0 | `b9479275f52f4be6aaceee37366470e2` |
| 19.8 | 0 | 0 | 0.0 | 0 | `e7a0847bd1564c4ab4c59d7eeb58bcf5` |
| 21.8 | 0 | 0 | 0.0 | 0 | `9f1124f1cf7c44af9e904a73407d2ecc` |
| 23.4 | 0 | 0 | 0.0 | 0 | `5fb6deaeb3274481b9c3c940143579ea` |
| 25.4 | 0 | 0 | 0.0 | 0 | `4ffcd64b778c4530a462f5fc076116ce` |
| 27.2 | 0 | 0 | 0.0 | 0 | `60614b82bb764e39bbb58efd71f936f2` |
| 28.6 | 0 | 0 | 0.0 | 0 | `a69b986f4785480ba95561d29ff534a1` |
| 30.2 | 0 | 0 | 0.0 | 0 | `df34efbed1ef4e61807eaee9783d412f` |
| 31.8 | 0 | 0 | 0.0 | 0 | `14968dad946944069627c97bcfbf67e2` |
| 33.8 | 0 | 0 | 0.0 | 0 | `55f27df99cab4a929ff935141794f6af` |
| 35.2 | 0 | 0 | 0.0 | 0 | `9e3ad7af8f5f43e5a3f84b04c9ee61b0` |
| 36.8 | 0 | 0 | 0.0 | 0 | `248c961024b249b483200bfddf913923` |
| 38.2 | 0 | 0 | 0.0 | 0 | `f6db6e9247c0432d999c934a5fc94474` |
| 40.0 | 0 | 0 | 0.0 | 0 | `b8880f5cd9da45b3a8ec66b8efbcc492` |
| 41.6 | 0 | 0 | 0.0 | 0 | `28d18a0399fd4ac59b576fea52b8b1d2` |
| 43.4 | 0 | 0 | 0.0 | 0 | `a4048f6a63f54de687fca1317dfbd575` |
| 45.2 | 0 | 0 | 0.0 | 0 | `af82ef23ad434606835e79fde9be4403` |
| 47.2 | 0 | 0 | 0.0 | 0 | `2f31a00bb9784fdb89869f97b12d39f9` |
| 49.0 | 0 | 0 | 0.0 | 0 | `ae091256f3214d2c89193d9f7446cdfd` |
| 50.8 | 0 | 0 | 0.0 | 0 | `66f3cfe58bd745d2992b4c2ada239faf` |
| 52.4 | 0 | 0 | 0.0 | 0 | `51be2408864e4f7aa5ab58d837df6205` |
| 54.0 | 0 | 0 | 0.0 | 0 | `2bc58232bf404598bb5babd9f6098fe6` |
| 55.4 | 0 | 0 | 0.0 | 0 | `afa897c01cba4b4bb2ef7d3a37142d1b` |
| 57.2 | 0 | 0 | 0.0 | 0 | `3c90b933dbb541ceb788c6097c56521c` |
| 58.6 | 0 | 0 | 0.0 | 0 | `7a60d71a633744ce88fb13dfea1e06f2` |
| 60.0 | 0 | 0 | 0.0 | 0 | `71944cb11e744e6abfcb7fe6b8285ce3` |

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
- **Strategic LLM:** no explicit component failure classification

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
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 34 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=34.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — lumine2_blarglike_60_seed67_corrected2_r01_01_blarglike_blarglike

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 29 times through 13.8s; refs: b25da4fdf9d74fee85d3e1ab5f136ea4, c3c1c63ef4dc4a0295b53cf2303d6ee9, 989154238ef44e1f9995e7c3fc7410fc, +26 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: dac65345e5d84b3c8ef94535fdea6cab
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["f12"], "x": 800, "y": 500}, {"buttons": [], "duration; visual=unclear; refs: 04bcb8f4f83c49148730fcb323993306
- **15.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 0f4344e7f8eb49f0b375da34dabfa29f
- **15.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 28 times through 26.4s; refs: 89b9a14fb28849ea871ea0d748477564, 252e4b2165714fec8470b6fc9ebeb91d, bfc4130a4d7948938dea84499e4780ed, +25 trace refs
- **27.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: dda236ad2e0047c090f626c195af21a0
- **28.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: eca6920f7ce644baa35659cbadb6ad41
- **28.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 076ff1aab56d4d848a493d341be1a662
- **28.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 15b1649140e34b60955c4ad56f6f5a6f
- **29.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 468}, {"buttons": [], "duration_ms":; visual=unclear; refs: 288f8cbc50b44a3fbe2dc2029302574c
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: a1f98c1308934982a2921a449c9ee29c
- **30.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 475}, {"buttons": [], "duration_ms":; visual=unclear; refs: 46491b0cfa104adba44388c94a10286a
- **31.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; refs: 99fc4873e22a43078ff3cc4daf0a7ea3
- **31.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; refs: b19564df63284708b7fc74e9e1320322
- **31.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0bfd48eb58741dbb1f562b37a3a1d62
- **32.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 33.4s; refs: d8ede89c9bf0424a916a15702f4165d8, 187811c75323463ebd741598e0b798d5, 130fd6b41784442f99e7a78ae830605a, +1 trace refs
- **35.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 805, "y": 489}, {"buttons": [], "duration_m; visual=unclear; refs: 4724924d024748e8b82ae3de94c2839b
- **35.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [805, 489], "release_at_end": false, "start_f; refs: 08ba2547bd434774ae756614366437a3
- **35.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ebdadf4fee0942eaa3151d420abaa8b8
- **35.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 805, "y": 489}, {"buttons": [], "duration_m; visual=unclear; refs: 3c521cf52479417a8ba513751a910f65
- **36.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a2ce252bf63741c8aa1bb837b28a34f0
- **36.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1655c350527445db994b75656255861e
- **36.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9eb6520fe9b641d481c4619559edef8c
- **36.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 805, "y": 489}, {"buttons": [], "duration_m; visual=unclear; refs: 5587a6e034e144d487732cd774652ebd
- **37.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0c7bd0beeff34042b8bcc9d2c73b415d
- **37.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8e96f6da98fd4864a2e2b51e4d9ae815
- **37.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7953f7b194d246b882ba9e338a6edeb0
- **37.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ea5bf267fc1b4dca87e56c68b7ba37f8
- **38.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: da84d2566dc64e82851fd82c172f3461
- **38.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 805, "y": 489}, {"buttons": [], "duration_m; visual=unclear; refs: 1d7105c297184b538befaaf8460258ca
- **38.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fde7005c93a741b182206393d786fc69
- **38.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ad4bf29de01e4b95a48271d449c0ef16
- **38.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 805, "y": 489}, {"buttons": [], "duration_m; visual=unclear; refs: 60ffc6fdaf064b7fbaec848eb4e01013
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 08ef15236cb344eca6503a6764de3aa3
- **38.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 39.6s; refs: ea345090a66049288b857cac9150800c, 5dc1a32e58b043bba9188a2bd64ced87, 359d3496f56c4e27bc5efa26f072cb63
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 805, "y": 489}, {"buttons": [], "duration_m; visual=unclear; refs: 3f9aac59f7fe44dbb6b6d00b6964f74e
- **41.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [805, 489], "release_at_end": false, "start_f; refs: fa4626a291f045d8be41e30c570037b9
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 41.6s; refs: 264ff54355e54524bc8f6e6501a0e610, 17ff42bf28ad4458af49b42187ba35ef
- **42.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad8b2410694e445f8e372e4c9855735b
- **42.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [805, 489], "release_at_end": false, "start_f; refs: f41b16cb310d417eaf1896d8f1152019
- **42.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 805, "y": 489}, {"buttons": [], "duration_m; visual=unclear; refs: 4ca32dd3fb38415ca79082bf4a45c580
- **43.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 43.8s; refs: e900d16d69534c51bb3041e762d08c59, 6678947ab7bc4bf3b79a312e40c056fa, 66ab5359a5c74682b36997d2d6b19ad0
- **44.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 805, "y": 489}, {"buttons": [], "duration_m; visual=unclear; refs: 5fe63f0814964a35a99ce0635a7a81d3
- **44.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [805, 489], "release_at_end": false, "start_f; refs: dcba889400764a32bfe2ba64aada384c
- **44.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 805, "y": 489}, {"buttons": [], "duration_m; visual=unclear; refs: 409861ed026a41058cbdca01c26a7ee3
- **45.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; repeated 19 times through 54.0s; refs: e84853a6bc9043239abd87c5b495e87e, 223fe3c0760a4828b2f15ef518ee0d17, 81c27d03bd9b49f8939c654a50b27ed8, +16 trace refs
- **55.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["enter"], "x": 805, "y": 489}, {"buttons": [], "durati; visual=unclear; refs: a191a722eec644b8923913b52ea93efb
- **55.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [805, 489], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 92a455354d2342d2b90b7443a48885bd
- **55.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 56.4s; refs: 5f69b88974194d3587f6c0a6fe12f2b3, 7cea2e86b3a043cd88ad66c03b79d922, 8cfeea5ef94344a9b2e445f6c410be7c
- **57.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; refs: da9b5c2acf0e44128ae221b60c9c5d98
- **57.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [805, 489], "release_at_end": false, "start_f; refs: be84ac0817bd4448a16e34528033d531
- **58.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3bf02dc256cf4c48bcdb7f7cc74f31a7
- **58.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 805, "y": 489}, {"buttons": [], "durati; visual=unclear; refs: 0fc3e77fefeb4379b2ee6c58a3ea73c5
- **58.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90440a11f00c44fdbc786a24137e018f
- **58.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 59.8s; refs: a17fe49fee624269877877ed635d3094, 641e12db88da4f7588b1ab61b9350c35, a4962dca8d5f4bdd969e86a9de4f1407, +1 trace refs
- **77.01s | G4** Inputs released during interruption; refs: e1591c85e921400390c5f6c8eb17d184

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 2, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `41.693s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `1458.3s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| blarglike:visual_quality_not_assessed | deferred | None | N/A | N/A |  |
| blarglike:long_inter_dispatch_gap | deferred | None | N/A | N/A |  |

Codex reported 2 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


