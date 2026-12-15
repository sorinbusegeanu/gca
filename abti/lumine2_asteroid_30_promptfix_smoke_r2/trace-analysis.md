# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2", "benchmark_version": "V10.2.71-lumine2", "duration_override_s": 30.0, "duration_s_per_game": 30.0, "games": {"count": 1, "samples": ["asteroid_capitalist"]}, "headless": true, "model": "Lumine2-EN", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["asteroid_capitalist"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "lumine2_asteroid_30_promptfix_smoke_r2_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "historical_context", "compatible": false, "reference": "V10.2.65-lumine2"}, {"classification": "historical_context", "compatible": false, "reference": "V1"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 656, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_attempts": 70, "inference_events": {"count": 70, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.26874879900424276, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.011770052995416336, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2814095060020918, "observation_id": "gga-1:asteroid_capitalist:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.16416567499982193, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0075730460084741935, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17201797099551186, "observation_id": "gga-1:asteroid_capitalist:20", "observation_index": 1, "raw_output": "<|action_start|>-5 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.16077447899442632, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005229629998211749, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16625526700227056, "observation_id": "gga-1:asteroid_capitalist:28", "observation_index": 2, "raw_output": "<|action_start|>-25 25 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.5459147799992934, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005238577999989502, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.551404484998784, "observation_id": "gga-1:asteroid_capitalist:36", "observation_index": 3, "raw_output": "<|thought_start|>I'm at the title screen of Asteroid Capitalist and am getting ready to play. There is a game introduction and a Play button at the bottom of the screen. The controls are simple: use the WASD or arrow keys to move and the mouse to aim and shoot. So I move the mouse and click to start the game.<|thought_end|><|action_start|>-20 110 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": true, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.4, "http_request_latency_s": 0.17309664699132554, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005358805996365845, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1786963909980841, "observation_id": "gga-1:asteroid_capitalist:48", "observation_index": 4, "raw_output": "<|action_start|>15 215 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 70, "tokens": null}, "bytes_written": 770576, "dropped": 0, "dropped_essential": 0, "events": 638, "finalized": true, "flush_complete": true, "flush_duration_s": 9.559199679642916e-05, "instrumentation_overhead_s": 0.02830914591322653, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 68, "saturation": 0, "serialization_s": 0.012568520905915648, "total_instrumentation_overhead_s": 0.02830914591322653, "trace_bytes": 770576, "trace_writer": {"bytes_written": 770576, "dropped": 0, "dropped_essential": 0, "events": 638, "flush_complete": true, "flush_duration_s": 9.559199679642916e-05, "instrumentation_overhead_s": 0.02830914591322653, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 68, "saturation": 0, "serialization_s": 0.012568520905915648, "total_instrumentation_overhead_s": 0.02830914591322653, "trace_bytes": 770576, "write_errors": 0, "writer_busy_s": 0.03274678793968633, "writer_terminated": true, "written": 638}, "write_errors": 0, "writer_busy_s": 0.03274678793968633, "writer_terminated": true, "written": 638}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 80, "mean_s": 0.060739, "p95_s": 0.0677, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 65, "mean_s": 0.19010304678522516, "p95_s": 0.19768756700796075, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 80, "mean_s": 0.222434, "p95_s": 0.2647, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 8, "trace_errors": 8}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `c9e11e2f4d644a1eaae31c043b78a3b2` at `0.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `1260160999bf42bead4ca25376a32f0a` at `1.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d739cfb1b1e84224891e3a1b14e49683` at `10.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `6db27eaf37744388a0a6c135166d2323` at `17.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d548df6057dc44b798500c1d8d05f989` at `18.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `5afa53983f424e589713fe37995c98df` at `19.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f456aa3a009b42218b22a8a5cfa9d1f2` at `27.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `616a0ff2763941368fe6ff4d97e0692e` at `28.2s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 70, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 70, "valid_empty_actions": 11}`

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

### R-09 — Action starvation: PASS
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 65, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "asteroid_capitalist": {"completed_actions": 0, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 65, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 5, "effective_actions": 0, "physical_inputs": 54, "selected_action_decisions": 65, "selected_decisions": 65}}`

### R-13 — Action persistence and cancellation: INSUFFICIENT_EVIDENCE
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: No terminal action execution evidence was available.
Value: `{"cancelled_fraction": null, "execution_states": {"started": 65}, "terminal_executions": 0}`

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
Value: `{"episodes": {"lumine2_asteroid_30_promptfix_smoke_r2_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 65 | 111.987 | 0.19010304678522516 / 0.19768756700796075 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"lumine2": 5}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 65 | 0.19010304678522516 / 0.19768756700796075 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 65 | 0 / 0 | 54 | 0 | 0.0 | 0 |
| 30.0–34.825596796988975 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `d3992d570f4d4d95884a973c55dcdde7` |
| 1.8 | 0 | 0 | 0.0 | 0 | `11eda3e9bd2c408391ae15519e8c2541` |
| 3.6 | 0 | 0 | 0.0 | 0 | `04c2d8d87b674577b5f216b46cf2ad8a` |
| 5.6 | 0 | 0 | 0.0 | 0 | `a304ac58e9f144e88cc42c16c2020e08` |
| 7.6 | 0 | 0 | 0.0 | 0 | `ef829609ff39448fb63c62f40607418f` |
| 9.6 | 0 | 0 | 0.0 | 0 | `fd2831eb8355444bac32f1d963115f48` |
| 11.4 | 0 | 0 | 0.0 | 0 | `d951d99c981c46ff8ab2357116fbe553` |
| 13.4 | 0 | 0 | 0.0 | 0 | `d86942a0bd1c41a7a905d0ff5baabf76` |
| 15.4 | 0 | 0 | 0.0 | 0 | `e5cd70980c554691a71c6f3c94accafb` |
| 17.4 | 0 | 0 | 0.0 | 0 | `c787fb8a55714b3fb5cef00388d8f293` |
| 19.0 | 0 | 0 | 0.0 | 0 | `fb834ee599014edc99faefb8973d2991` |
| 20.8 | 0 | 0 | 0.0 | 0 | `6def4135126142ea9082b07961174337` |
| 22.8 | 0 | 0 | 0.0 | 0 | `e310c4d8a2e54e3db6c510634465c580` |
| 24.8 | 0 | 0 | 0.0 | 0 | `d41eb478097d4bd1b54327326b658c40` |
| 26.8 | 0 | 0 | 0.0 | 0 | `e6af06b99d7448958fddeedb9c63bdbd` |
| 28.6 | 0 | 0 | 0.0 | 0 | `0ad05bf3c6cd4da6a14167fbcdbb393e` |
| 30.0 | 0 | 0 | 0.0 | 0 | `b04a765e794641fba54b2bd038e44f25` |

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
| asteroid_capitalist | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| asteroid_capitalist | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 61 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=61.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2_asteroid_30_promptfix_smoke_r2_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: d11eb996f4fe42e49fd48658a276be78
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 52d93a94386e4148ae08875d6cf83bd3
- **1.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5bf8f1428f6247f9ad3f6f1be0a7e076
- **1.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 507}, {"buttons": [], "duration_ms":; visual=unclear; refs: a09be6b83ce94e7490c59b6c06a72c53
- **2.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:48; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 766, "y": 587}, {"buttons": [], "duration_ms":; visual=unclear; refs: 24f2c8578ba04310a45af81b0e7d37fc
- **2.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 584}, {"buttons": [], "duration_ms":; visual=unclear; refs: 14cbe3923f294735bacfe1b2b0095657
- **3.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 745, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: 89bc4c4a2b2a4fce8a8854d4352e7c8b
- **3.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: 239a64ad394348d3853323f5698fa464
- **4.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 516}, {"buttons": [], "duration_ms":; visual=unclear; refs: a6e8f5ee5a7c4f0fac6a01abf616e703
- **4.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 677, "y": 537}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6e001a09b755452c9bf381b0b1cb4853
- **4.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: a311690399e54ccdb4f2bf3f6704c5ea
- **5.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb5f3098ae93411e80494ccfe284495d
- **5.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3e3ee45b06e4a7dae934499ae0cf015
- **6.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: f4b0794df37a46feb11a08a608712310
- **6.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:128; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 781, "y": 528}, {"buttons": ["left"], "d; visual=unclear; refs: 6c3eb83f5c424958a6acd5c9e616a344
- **6.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [781, 528], "release_at_end": false, "star; refs: 1a5a8fb1ff8746958e78b4d9700bb5b5
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7781637c527a413eb477f3a08d6d5642
- **7.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7b254a5a46114dc797bb1717dc2176e1
- **7.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 729, "y": 575}, {"buttons": [], "duration_ms":; visual=unclear; refs: b1cfb7a3b9824a2a9ac84626e0026f06
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 606}, {"buttons": [], "duration_ms":; visual=unclear; refs: a55093c715b14da9a5cd2f12f4bed6a9
- **8.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 617}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5b57ac15e78d4c51b5666542dcbd0730
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 745, "y": 620}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0b5099bc74934649a376e91655bfed26
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 616}, {"buttons": [], "duration_ms":; visual=unclear; refs: 271c4a55d0f44d848c0b472a3c992d26
- **9.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 605}, {"buttons": [], "duration_ms":; visual=unclear; refs: 13c7b1c11370426eb4b2b67a48c04245
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:212; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 833, "y": 553}, {"buttons": ["left"], "d; visual=unclear; refs: 979c9f197be94324901c3df3bc035b14
- **11.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [833, 553], "release_at_end": false, "star; refs: 4a2813087f784e69999412b183d0f9f3
- **11.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 833, "y": 553}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5737e22f11d44068aef99ef062ce9a32
- **11.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 556}, {"buttons": [], "duration_ms":; visual=unclear; refs: eab26a2779ab4487b4d8a8d31195f422
- **11.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 815, "y": 570}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8ce96de66f064252ab13aa686b47c0eb
- **12.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 582}, {"buttons": [], "duration_ms":; visual=unclear; refs: 224d68dceeef432abfe3eada66c3a2d6
- **12.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 795, "y": 575}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb8dc24f6e424d5bbf4f78f222078e47
- **13.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4fef1ad2b6964974ac932b23d664b251
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 784, "y": 523}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5c3f2abbb87f446a9db0daea68d18cca
- **13.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 572}, {"buttons": [], "duration_ms":; visual=unclear; refs: f3a0f05dd9504ff7b96ad30a92863fd6
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 890, "y": 582}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2a0e8c70c09144dbaf36cd4a075ca0cf
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 520}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8473ac8e29d3492f9ed5058e03b0ef53
- **15.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: 179ccf2b277c4699a8595e51414a6af8
- **15.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 798, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6ec0c6556d544274b52ca917ab45eb41
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 798, "y": 522}, {"buttons": ["left"], "duratio; visual=unclear; refs: d9d4df83a08346768b81ec36a24dc7f5
- **16.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [798, 522], "release_at_end": false, "star; refs: 973f01bf48724d60b1124c556d8794ce
- **16.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 795, "y": 529}, {"buttons": [], "duration_ms":; visual=unclear; refs: edcde2cea9294fd0839b6c70b1512a5f
- **16.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 795, "y": 529}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 17.0s; refs: c19b3586be8e4fc8a7c22335ad9d94cd, 33dea6ef9f8a465faf01ff76459b3c3d
- **18.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 892, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; refs: a82e81850f2b45f6b835284fa9dc8247
- **18.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 554}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8fe3cc107ad24bb28a0928ef29eb7c8f
- **19.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 935, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: 011066c7209a4335a368fce49301088f
- **19.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 886, "y": 533}, {"buttons": [], "duration_ms":; visual=unclear; refs: e17e9b58c2ea4ed488accba1bdb71541
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 722, "y": 703}, {"buttons": [], "duration_ms":; visual=unclear; refs: a1fb2f498d8c48e19900e928af2d0987
- **20.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 660, "y": 696}, {"buttons": [], "duration_ms":; visual=unclear; refs: 35c70c8e8f364cc7910e9c3e5f407f73
- **21.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 702}, {"buttons": [], "duration_ms":; visual=unclear; refs: f5e686db86434231b263787e83e12e3a
- **21.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 702}, {"buttons": [], "duration_ms":; visual=unclear; refs: 639ae312ba794e8a981afb05874f2815
- **22.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [667, 702], "release_at_end": false, "star; refs: 67d2fa8ef6d04e7ab729dda7b06a8779
- **22.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 666, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49e1e33a08734cac9c74c7bb782588f4
- **22.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 673, "y": 682}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7b77bb99bc3349c39e9b0c033051ed26
- **22.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 673, "y": 682}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 24.0s; refs: e9c13e7c16c8465195c81b8856ef4ddc, 5a4b29289e87467cb8dc99680b24b583, 8644686a7222485b9827c3140a8ccdae, +1 trace refs
- **24.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 572, "y": 596}, {"buttons": [], "duration_ms":; visual=unclear; refs: dff12612c71544e68df7c31d7618babc
- **24.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 598, "y": 604}, {"buttons": [], "duration_ms":; visual=unclear; refs: 68a6b1c1da5c40e1a67e438ce403815e
- **25.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 654, "y": 626}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0cf4eb8a3a6c4a0db810fc83471951a6
- **25.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 629, "y": 645}, {"buttons": [], "duration_ms":; visual=unclear; refs: f01939de14424f5bbc1855f786587257
- **26.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 632, "y": 646}, {"buttons": [], "duration_ms":; visual=unclear; refs: 807c0d6df9704b5db2833aa013bd4203
- **26.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 632, "y": 634}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2f01831f20154210beab96d4c6d2abab
- **26.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 632, "y": 634}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3dc56410f7244ca4b15d0b5a6e509586
- **27.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:552; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 632, "y": 634}, {"buttons": ["left"], "d; visual=unclear; refs: 1810f91c66e14c8193031c220296b139
- **27.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [632, 634], "release_at_end": false, "star; refs: 9abbadc78b3048c597933019945eba3e
- **27.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 632, "y": 634}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb697e0fe4174be898c356520ef6ffa5
- **29.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 633, "y": 642}, {"buttons": [], "duration_ms":; visual=unclear; refs: bfff2578e4a04b9892f7da42bdd57ad4
- **29.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 632, "y": 645}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5068d49c81e6417d88cd7788a91f3d55
- **29.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 631, "y": 645}, {"buttons": [], "duration_ms":; visual=unclear; refs: 07ffce9c19dc49c99310e7156507e94e
- **34.83s | G4** Inputs released during interruption; refs: f31d63ab023e48db882214ebe7abdf72

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 2, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `40.049s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `1459.943s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| asteroid_capitalist:long_inter_dispatch_gap | deferred | None | N/A | N/A |  |
| asteroid_capitalist:visual_quality_not_assessed | deferred | None | N/A | N/A |  |

Codex reported 2 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


