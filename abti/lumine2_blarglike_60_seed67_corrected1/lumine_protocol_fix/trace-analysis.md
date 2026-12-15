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
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "lumine2_blarglike_60_seed67_corrected1_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "historical_context", "compatible": false, "reference": "V10.2.62-lumine2"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 1464, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_attempts": 127, "inference_events": {"count": 127, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.25338700800784864, "latency_s": 0.27581851299328264, "observation_id": "gga-1:blarglike:8", "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.1517340380087262, "latency_s": 0.16894825598865282, "observation_id": "gga-1:blarglike:20", "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.16569400500156917, "latency_s": 0.1810570160014322, "observation_id": "gga-1:blarglike:28", "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.1689436880114954, "latency_s": 0.18569825100712478, "observation_id": "gga-1:blarglike:36", "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.1569746599998325, "latency_s": 0.17380238200712483, "observation_id": "gga-1:blarglike:44", "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 127, "tokens": null}, "bytes_written": 1864662, "dropped": 0, "dropped_essential": 0, "events": 1427, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00011744200310204178, "instrumentation_overhead_s": 0.0684541899827309, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 56, "saturation": 0, "serialization_s": 0.027748863823944703, "total_instrumentation_overhead_s": 0.0684541899827309, "trace_bytes": 1864662, "trace_writer": {"bytes_written": 1864662, "dropped": 0, "dropped_essential": 0, "events": 1427, "flush_complete": true, "flush_duration_s": 0.00011744200310204178, "instrumentation_overhead_s": 0.0684541899827309, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 56, "saturation": 0, "serialization_s": 0.027748863823944703, "total_instrumentation_overhead_s": 0.0684541899827309, "trace_bytes": 1864662, "write_errors": 0, "writer_busy_s": 0.05906855007924605, "writer_terminated": true, "written": 1427}, "write_errors": 0, "writer_busy_s": 0.05906855007924605, "writer_terminated": true, "written": 1427}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 172, "mean_s": 0.081592, "p95_s": 0.094, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 122, "mean_s": 0.291547920533287, "p95_s": 0.5327784039982362, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 172, "mean_s": 0.247725, "p95_s": 0.3126, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 44, "trace_errors": 44}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e01b04e2360a46f797afc5dab9029b3e` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ccb4399a25f7430f8b2aaff42f3878be` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `aae580b06fed4de5a160bfd1500de4aa` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c422497b25cb40d684776c13d633c136` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dff2bc90863b49d3b00807b0f7770508` at `14.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5837780b27f5448da343f02a3fa8701a` at `15.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4220823e830f47658cf32fcde252b563` at `17.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `929962ea640a4853984e9ed11a53571e` at `18.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1422731855e748db97599b648ab39872` at `19.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `25773a28d65b4569baac8b077cae3b47` at `20.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5f716581f49a45389922a7f22b18eb1a` at `24.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6c0e270d22fa4e81a8780a02d765d87b` at `25.0s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 126, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 126}`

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
Value: `{"count": 1, "samples": [{"duration_s": 33.8, "end_s": 34.6, "first_observation_id": "gga-1:blarglike:16", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:684", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.8}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9ea3c3da4fd845feaaaef17e2f0c5fc2` at `0.8s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"blarglike": {"decision_count": 122, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 9, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 122, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 25, "effective_actions": 0, "physical_inputs": 407, "selected_action_decisions": 122, "selected_decisions": 122}}`

### R-13 — Action persistence and cancellation: INSUFFICIENT_EVIDENCE
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: No terminal action execution evidence was available.
Value: `{"cancelled_fraction": null, "execution_states": {"started": 122}, "terminal_executions": 0}`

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
Value: `{"episodes": {"lumine2_blarglike_60_seed67_corrected1_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 122 | 95.648 | 0.291547920533287 / 0.5327784039982362 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"lumine2": 25}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 122 | 0.291547920533287 / 0.5327784039982362 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 66 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 30.0–60.0 | 56 | 0 / 0 | 407 | 9 | 0.0 | 0 |
| 60.0–76.5304511479917 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `312b3f68060144049ed4fcad2b5b4fd1` |
| 1.8 | 0 | 0 | 0.0 | 0 | `4fe67cca3ce74523b6bb341d5001b444` |
| 3.8 | 0 | 0 | 0.0 | 0 | `47c09f707a4a43edb75496ea3aff8763` |
| 5.8 | 0 | 0 | 0.0 | 0 | `3d325e83daa74de3a70324a4bc52b957` |
| 7.4 | 0 | 0 | 0.0 | 0 | `1e1cb9fffce64e19af9f5c3d07412ac2` |
| 9.4 | 0 | 0 | 0.0 | 0 | `e6e3560389da44ae966ceeef1d4f3781` |
| 11.4 | 0 | 0 | 0.0 | 0 | `9b295a99b4c641fe814bde48bb61d1bc` |
| 13.4 | 0 | 0 | 0.0 | 0 | `7087cd5e689245b3af2a2aa7cae6606f` |
| 15.2 | 0 | 0 | 0.0 | 0 | `f653945f88694d759657978fcf200bb9` |
| 17.0 | 0 | 0 | 0.0 | 0 | `8eaef4cf6eb5411f86f6a7268d961a87` |
| 18.6 | 0 | 0 | 0.0 | 0 | `3301a7eef50e4627b7fc6b2e8f46ecff` |
| 20.4 | 0 | 0 | 0.0 | 0 | `072b2f216dc74cfe86757f069b5792fb` |
| 22.4 | 0 | 0 | 0.0 | 0 | `ab701dae2cb24b81a5a3c9ba392543dc` |
| 24.4 | 0 | 0 | 0.0 | 0 | `8cd8ad14b60b47b2a63bd9dbd2a17aec` |
| 26.0 | 0 | 0 | 0.0 | 0 | `f753e2fb48f9446983df9797b078b58c` |
| 28.0 | 0 | 0 | 0.0 | 0 | `48a8ee4885e944258ea461a465740227` |
| 29.8 | 0 | 0 | 0.0 | 0 | `6810f7b150874645bb12fe6f3319e62d` |
| 31.4 | 0 | 0 | 0.0 | 0 | `a7517a59c3e647d09f6098a7ac261616` |
| 33.0 | 0 | 0 | 0.0 | 0 | `1d5a8e1fe970487f99f898c67f06fb0c` |
| 34.6 | 0 | 0 | 0.0 | 0 | `1949ffe3eb2a4ff79fce198a7661323c` |
| 36.6 | 0 | 0 | 0.0 | 0 | `b078a87ff630404f93a15fea236a1187` |
| 38.6 | 0 | 0 | 0.0 | 0 | `67fec2ba2f7646a789330b25714e0006` |
| 40.6 | 0 | 0 | 0.0 | 0 | `0f0a8c98b448460ab18a71c7c1a7c6b6` |
| 42.0 | 0 | 0 | 0.0 | 0 | `03c3bec244cf41dc961e7712a305fbec` |
| 43.6 | 0 | 0 | 0.0 | 0 | `e022b19a0aa74df8a4d2f5c535ab1404` |
| 45.0 | 0 | 0 | 0.0 | 0 | `d96fec86c1bf4ab29b29e8652d1467ec` |
| 46.6 | 0 | 0 | 0.0 | 0 | `fa84fd33492c47eebb3bde7c61b21f50` |
| 48.0 | 0 | 0 | 0.0 | 0 | `3bd8ac61987e4b538facf5f2f0ac8273` |
| 49.4 | 0 | 0 | 0.0 | 0 | `20a020896bb0473abf12d59c1ea889b9` |
| 51.0 | 0 | 0 | 0.0 | 0 | `715922e058c8452e84aab68906813e2c` |
| 52.8 | 0 | 0 | 0.0 | 0 | `a6592bd1922444d9b98bffb67e4c15b0` |
| 54.6 | 0 | 0 | 0.0 | 0 | `7ace97e00e8145bea30eabf032f69ade` |
| 56.2 | 0 | 0 | 0.0 | 0 | `61582d9129a94d089e8b31910fb07a2c` |
| 57.6 | 0 | 0 | 0.0 | 0 | `4bf0df58d8ce496da3bee34fcc430f9b` |
| 59.4 | 0 | 0 | 0.0 | 0 | `1964764a10734870ac1c6ecc10e3a8ac` |
| 60.0 | 0 | 0 | 0.0 | 0 | `3c423e46f0a442dd8ddc523ea42187d7` |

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
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 25 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=25.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — lumine2_blarglike_60_seed67_corrected1_r01_01_blarglike_blarglike

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 5.8s; refs: 9ea3c3da4fd845feaaaef17e2f0c5fc2, ab28cbf8e415493c82ea678f26b2122c, 5a63ff4b7dd64dac874a12f7aa180e06, +10 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5a78f3bdc094446d880eee83fd5123c6
- **6.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 69f3ed9db20d4559bed5daae666006f0
- **6.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 59 times through 33.4s; refs: 012b569c83714a7e91d65631cc4e4811, 302f9ea72b5243fa96625b8f41abac6b, 557385f20a6c4ed6a835387cef12509a, +56 trace refs
- **34.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["enter"], "x": 803, "y": 500}, {"buttons": [], "durati; visual=unclear; refs: dfd0deb428dd413c83e986fe9e1827b2
- **34.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [803, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 338647a23654427dba8c6c4452021381
- **34.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 15 times through 40.6s; refs: 988062eb69884ea7a25c5e068f2fd912, e2064d6f75144a9180b5a609da6c13e4, 4c02951489ba48ec8bd5178221945d82, +12 trace refs
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: a4859ed3f4bd41238917c0bfcdcfd1f2
- **41.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [803, 500], "release_at_end": false, "start_f; refs: 997955dc2a1f47c19393b2736b94b8cb
- **41.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e758b67a8c144a0682343802c7739c40
- **41.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 803, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: ef04dcf651df41f0a206e8b8ec7745bb
- **42.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f233e57cdff4085972609439f2b573b
- **42.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 62de63ab43b24c74bb98ba1914d8949a
- **42.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 803, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 34733e2032fa409793a5a905a490bc4b
- **42.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38a81855ed0c4faf8f8bc5f540e59d00
- **43.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bf1c1812ea6b42c4a48cbb7502eae893
- **43.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 803, "y": 500}, {"buttons": [], "durat; visual=unclear; refs: 4dbe1943ca99407294e9e682dbdcd7a1
- **43.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c24cb9894ba446a9b6b14b595b117105
- **43.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 49fa6b84bb174bdab342cda4f99dabe5
- **43.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 803, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: ca0a562ac56a44b08f97fa1dc18c1f04
- **43.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68c91ddce8f1481388ce36cd8e91a483
- **44.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 64159a7c4507400eb346580857d8c492
- **44.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 803, "y": 500}, {"buttons": [], "durat; visual=unclear; refs: 463d88abfba74d59b7f9614d8724dcb3
- **44.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 594bdfe144034796b850d6586d47777a
- **44.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 48.4s; refs: 505dfbea746a4be19c7cc909164e71a9, c6aed077cc334dc1ab7d957ebd96a79b, 834ec35a0f524a14945c9a18e7aa357c, +4 trace refs
- **49.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 79e76024a14a41f19778cd069a8afd18
- **50.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 51.4s; refs: 736c60901f134773adf10a719112ca1e, b9be5bc0429d4f3d89b88736e3022191, dc0c502a30e943b4b99ab635b562c666, +1 trace refs
- **51.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2bb4af3d38544671a08da19fa2a4dc16
- **52.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [817, 500], "release_at_end": false, "start_f; refs: 8c686a7a32e945b885a9a809af57bed1
- **52.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4e7be6ea7caa4d91a227deae2785accf
- **52.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 817, "y": 500}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 53.2s; refs: 5aeec1216af84c81b235cf8811ecdc41, ed16a1a59d214a1883be6f45347a8996
- **52.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d512f74b48a4d9289e9198578e5b41e
- **53.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2ea831f8414340cbace60cd31d485e4e
- **53.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46544a18a1af4faf87637ec2874b2742
- **53.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 53.8s; refs: 4c6f4ec883e64064a22f4c5ceb91dada, ef9dbcd7aee2423caf7e2ab278535b8d
- **54.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 00caac19cdd84f8ea737159fa6172c10
- **54.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [817, 500], "release_at_end": false, "start_f; refs: d094ce070fdd412d9c94e4040e402939
- **55.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a7f83938479348f3ac26d5441b485a5f
- **55.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 817, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: e237378b98254298a9f2e92ddcc9a479
- **55.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f0536c635ea5497bbd608d3c14ade3c5
- **55.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: f0fccff44f2449ad9a32216c11d66aee
- **56.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1c673a56830f495b8d24d47ca6b15d14
- **56.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [817, 500], "release_at_end": false, "start_f; refs: 5f45b975ced944fdbeff8836d2e86786
- **56.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b1410a55847b417396b323e17dec93e1
- **56.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 817, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 5cd76a217b2046b88ca2dd610f71b877
- **57.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb0b0cf6d3a6402b8cad89e252fa2a68
- **57.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 58.0s; refs: f6ff70dc5893430a93a4a657d61f489d, 39019028c6de4b5a8c4da1b1bdf4db1c, 460b7d13eaca4c7eb511c2e8ae556b72
- **58.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 817, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 44bfa7e6fd454a7bab87967a6c498d37
- **59.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [817, 500], "release_at_end": false, "start_f; refs: 8518807eead149fb8ee00949795c68ab
- **59.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: acbc208442934ec3a3f24edcc5c0d3ab
- **76.53s | G4** Inputs released during interruption; refs: bb0404868f7d4f8e94ea9ce70d3ea147

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 4, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `43.763s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `1456.224s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| blarglike:long_inter_dispatch_gap | deferred | None | N/A | N/A |  |
| blarglike:decision_timeouts | deferred | None | N/A | N/A |  |
| R-13 | deferred | None | N/A | N/A |  |
| blarglike:visual_quality_not_assessed | deferred | None | N/A | N/A |  |

Codex reported 4 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


