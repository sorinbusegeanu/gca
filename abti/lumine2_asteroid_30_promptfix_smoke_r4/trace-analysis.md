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
Value: `{"configured_games": {"count": 1, "samples": ["asteroid_capitalist"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "lumine2_asteroid_30_promptfix_smoke_r4_r01"}]}}`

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
Value: `{"event_count": 627, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_attempts": 69, "inference_events": {"count": 69, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.2603551180072827, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.01129846999538131, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2721571409929311, "observation_id": "gga-1:asteroid_capitalist:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.16434830000798684, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007710186997428536, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17249940100009553, "observation_id": "gga-1:asteroid_capitalist:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.15007789200171828, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005280236000544392, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.15560473599180114, "observation_id": "gga-1:asteroid_capitalist:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.6149798950063996, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005313059009495191, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.6211910340061877, "observation_id": "gga-1:asteroid_capitalist:36", "observation_index": 3, "raw_output": "<|thought_start|>The screen is currently on the title, and it displays game background and control prompts. No playable action is available yet; I need to click the “Play” button to enter the game and start operating my ship. So I move the mouse, aim it at the Play button in the center, and press the left mouse button to begin the game.<|thought_end|><|action_start|>-70 185 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": true, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.6, "http_request_latency_s": 0.1707513480068883, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005164036003407091, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17616933600220364, "observation_id": "gga-1:asteroid_capitalist:52", "observation_index": 4, "raw_output": "<|action_start|>25 255 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 69, "tokens": null}, "bytes_written": 711800, "dropped": 0, "dropped_essential": 0, "events": 609, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0007677230023546144, "instrumentation_overhead_s": 0.026029977030702867, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 69, "saturation": 0, "serialization_s": 0.011840362931252457, "total_instrumentation_overhead_s": 0.026029977030702867, "trace_bytes": 711800, "trace_writer": {"bytes_written": 711800, "dropped": 0, "dropped_essential": 0, "events": 609, "flush_complete": true, "flush_duration_s": 0.0007677230023546144, "instrumentation_overhead_s": 0.026029977030702867, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 69, "saturation": 0, "serialization_s": 0.011840362931252457, "total_instrumentation_overhead_s": 0.026029977030702867, "trace_bytes": 711800, "write_errors": 0, "writer_busy_s": 0.033222951111383736, "writer_terminated": true, "written": 609}, "write_errors": 0, "writer_busy_s": 0.033222951111383736, "writer_terminated": true, "written": 609}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 80, "mean_s": 0.060583, "p95_s": 0.0676, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 65, "mean_s": 0.1937739158470112, "p95_s": 0.1989922339998884, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 80, "mean_s": 0.221174, "p95_s": 0.2678, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 7, "trace_errors": 7}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a2a311b43a394aa889599f58d419229d` at `0.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f3d4f2e7e7b64d7badd22402e49c04dc` at `1.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `6c102761a5f3456b888636d91faefe2f` at `9.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `1359b3dd6fd3451db52c1d9e156376fe` at `10.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `2cd27c08a6da410c90d9aabf4461269e` at `18.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `44a4091197ed4ef695b9de98871646ec` at `27.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f836ba537e44491cac89a27909608a9f` at `29.4s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 69, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 69, "valid_empty_actions": 8}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "asteroid_capitalist": {"completed_actions": 0, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 65, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 6, "effective_actions": 0, "physical_inputs": 28, "selected_action_decisions": 65, "selected_decisions": 65}}`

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
Value: `{"episodes": {"lumine2_asteroid_30_promptfix_smoke_r4_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 65 | 112.019 | 0.1937739158470112 / 0.1989922339998884 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"lumine2": 6}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 65 | 0.1937739158470112 / 0.1989922339998884 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 65 | 0 / 0 | 28 | 0 | 0.0 | 0 |
| 30.0–34.815554180997424 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `d990cf6bc7a241a4b3b42dc9558d9033` |
| 1.8 | 0 | 0 | 0.0 | 0 | `fc6d4fdaabff403a96745d5cab356198` |
| 3.4 | 0 | 0 | 0.0 | 0 | `cabe38eb5428481492d1792966823c03` |
| 5.4 | 0 | 0 | 0.0 | 0 | `4a92486a37594e8f850dd9084a77e89f` |
| 7.4 | 0 | 0 | 0.0 | 0 | `14220f1cf20a4a788d7909724c3f8e89` |
| 9.4 | 0 | 0 | 0.0 | 0 | `b1dbc11c1e934c78acd0dc21bcefff71` |
| 11.0 | 0 | 0 | 0.0 | 0 | `b0d125ed80dc41cd8e3a73ff24bde221` |
| 13.0 | 0 | 0 | 0.0 | 0 | `4514f407bcc34a14a3e74cf26129d2b9` |
| 15.0 | 0 | 0 | 0.0 | 0 | `17ec9592eb3b40d095e434946a973ac6` |
| 17.0 | 0 | 0 | 0.0 | 0 | `79cad15defe3486c90a1ed043399e8e7` |
| 19.0 | 0 | 0 | 0.0 | 0 | `c3345bbf22224f39a05f0004674e910c` |
| 20.6 | 0 | 0 | 0.0 | 0 | `60344e09b60c424bad5bea969b069e7b` |
| 22.6 | 0 | 0 | 0.0 | 0 | `5bcb69ac6f9645a4b4ff682d3a599999` |
| 24.6 | 0 | 0 | 0.0 | 0 | `72a86a9add4340c59aeafdfaf8342868` |
| 26.6 | 0 | 0 | 0.0 | 0 | `b18a53eed8104601ad617ba685a65702` |
| 28.2 | 0 | 0 | 0.0 | 0 | `567d0c09871344f692094222def7e3b1` |
| 30.0 | 0 | 0 | 0.0 | 0 | `a93d8b16b7a844ec9eba9390185f0a48` |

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 60 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=60.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2_asteroid_30_promptfix_smoke_r4_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 1.4s; refs: 169f8329ac1740a3a8d556dd836c96a1, 957945675cc04398a982c646cf447ac3, d14641413226451ca6c1f97977976a71
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a7e3208a4a024375b377694ee6533697
- **2.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 560}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc47d835ab8a4289868bcca3444f57c1
- **3.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 835, "y": 550}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1f3656a9a32a49ae975e8fecda2f7e0c
- **3.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 535}, {"buttons": [], "duration_ms":; visual=unclear; refs: e4d980a993094b989477842c08203ac5
- **3.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 531}, {"buttons": [], "duration_ms":; visual=unclear; refs: bea6b1725be14ee593e97e3e8d9a9a92
- **4.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ac97a3ebf5446c2b4c2d37cce594024
- **4.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e7bd29488344315a7d97b89edf6ae9b
- **5.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: a3dc8fbecbae4275b0df4401b4b10de9
- **5.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [776, 527], "release_at_end": false, "star; refs: 9ae336cae1c245ffa9272ae6c65dcea5
- **5.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 6.2s; refs: a859ec32ff6f4ce4a6a179771649ac16, bec9d2eec3404f2caf7411bef6e7a627, d9f14ca9dfc74d299e7a07965d13cb3b
- **6.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: 22fafd4c7da24cc283946384c4dfab05
- **7.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 832, "y": 507}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9941e2d8de444342be3ad0de21c6bcbf
- **7.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 714, "y": 554}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6de98162ba774d26bf1ed77d39959262
- **7.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 783, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6b0e6ce28f014a8793a22077eeaabcd3
- **8.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2f6b6050679746d29e133d8cb59837f7
- **8.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:172; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 776, "y": 519}, {"buttons": ["left"], "d; visual=unclear; refs: c0ba5c5547ef42918dae6b51a84ec033
- **9.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [776, 519], "release_at_end": false, "star; refs: 689d2155387347c093f7fe60e78ee1a1
- **9.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: 72d18583c0784db8b2e982ae3d1b6709
- **9.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 577}, {"buttons": [], "duration_ms":; visual=unclear; refs: a1605669f9fc4e83a0f965cb2387e461
- **10.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 539}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9e1457496f624675b783604ede37bbfa
- **11.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 693, "y": 331}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5c67d5e538a4ce1a9d504ab6690afe7
- **11.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 700, "y": 295}, {"buttons": [], "duration_ms":; visual=unclear; refs: f32d0387fd8944aa9c44b151eb0f9daf
- **11.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 683, "y": 288}, {"buttons": [], "duration_ms":; visual=unclear; refs: 22173ea5676649a59e3e533e94a80836
- **12.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 650, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8c4cb8d6decd42118c7b3feec253b618
- **12.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 638, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: ae72de6d70284cf1a7916fb61b9314e9
- **13.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 605, "y": 336}, {"buttons": [], "duration_ms":; visual=unclear; refs: ca929bb9169049a0b1eae8f27aa0e8b7
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 627, "y": 333}, {"buttons": [], "duration_ms":; visual=unclear; refs: 480a97f16e9d489a8ca91e97415b6bd5
- **13.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 631, "y": 326}, {"buttons": [], "duration_ms":; visual=unclear; refs: d9d64fc8da184fedb651d210c87fb602
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 630, "y": 326}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7bb83d984097479ab6ae59efe3246a36
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:292; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 630, "y": 326}, {"buttons": ["left"], "d; visual=unclear; refs: d6eb360d063e4402bb509a850406cc16
- **15.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [630, 326], "release_at_end": false, "star; refs: d7df3748359e411cbb6ee2da1a0eb971
- **15.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 630, "y": 327}, {"buttons": [], "duration_ms":; visual=unclear; refs: 12b8dcd5a37846ed98287a632f91e426
- **15.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 615, "y": 351}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5be65d8c0ded4818821b73a58e78efbd
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 591, "y": 407}, {"buttons": [], "duration_ms":; visual=unclear; refs: f4e62f2b8edf477b8dc3b8429f44138e
- **16.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 551, "y": 408}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce45b82d8f204ef19144319bcb072d90
- **16.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 650, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1811ecdee7da438fb363851026e97be1
- **17.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 651, "y": 371}, {"buttons": [], "duration_ms":; visual=unclear; refs: 18424a92160b477dba935cb4ee9e9099
- **17.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 637, "y": 360}, {"buttons": [], "duration_ms":; visual=unclear; refs: 41ac7779cd05435282bf870b4952b26b
- **17.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 637, "y": 360}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 18.2s; refs: f2b428afd3834edebed449ac8b058b09, a32628efa9b240b68f38c23bf2b13a9f
- **19.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 627, "y": 368}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5abdbae185c34f59b87108f7b86a146f
- **19.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 558, "y": 426}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5bd6f2f8bfa74d69abd2bca4a1f6f584
- **20.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 529, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: dbbdf9e154b74fe187045a21964e28a6
- **20.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 500, "y": 485}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0f7514c3fe614e39ba3d94ae7253d45e
- **21.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 419, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; refs: 69cab657daf84de6941e6101b7f0e9f4
- **21.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 381, "y": 550}, {"buttons": [], "duration_ms":; visual=unclear; refs: 71a77128befc404d84a84dcdc6e04068
- **21.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 335, "y": 600}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7a99ab3618d84c39ac05615300090c52
- **22.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 363, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d512f9d634e44b8ba9f97ee58f3f3da
- **22.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 420, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: ef38a6d0e30f4cf5a70028f6165789c8
- **23.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 427, "y": 531}, {"buttons": [], "duration_ms":; visual=unclear; refs: a520602f73ae41b3a4fdaec45844f42b
- **23.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 439, "y": 549}, {"buttons": [], "duration_ms":; visual=unclear; refs: fcbd47ddc27b4b3c8a0f4ae7e9d0efdc
- **23.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 550}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7704b241337549d2a1ab0ea9ce4eb491
- **24.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 457, "y": 529}, {"buttons": [], "duration_ms":; visual=unclear; refs: ed5923888baf4e7790bf31db8858125d
- **24.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 457, "y": 529}, {"buttons": [], "duration_ms":; visual=unclear; refs: c3e9cb6dce2345f4a2a90e72405dc90c
- **25.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [457, 529], "release_at_end": false, "star; refs: f4de94f6afcd4b5e99898c17f5cb0e8e
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:500; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 457, "y": 529}, {"buttons": [], "duratio; visual=unclear; refs: a736dc04b0d44a47a462c086fb7f67e5
- **25.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 464, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0385e2db531a4d6b9cd9948b1bff0e0e
- **25.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 525, "y": 446}, {"buttons": [], "duration_ms":; visual=unclear; refs: 45b6f4831a204265912d1fba80cf42b6
- **26.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 479, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: b8f082f93e394b92b3203c176c484e61
- **26.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 440, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: ef7205c23e7f48339d125be76a779635
- **27.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:556; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 290, "y": 760}, {"buttons": [], "duratio; visual=unclear; refs: e6955723a272493f9198c9ee1f0ac08f
- **28.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [500, 799], "release_at_end": false, "star; refs: 61a5c543d39e490fa5e7be8a173c3dae
- **28.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 215, "y": 770}, {"buttons": [], "duration_ms":; visual=unclear; refs: a01e72de251d4abb82fe9684354b8dff
- **28.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 237, "y": 756}, {"buttons": [], "duration_ms":; visual=unclear; refs: 232ac233d5cb482c9d305d84340e3b46
- **29.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 230, "y": 753}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49c0e912291a442fac82af6c16a2d189
- **29.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 262, "y": 750}, {"buttons": [], "duration_ms":; visual=unclear; refs: 804a5dd0fc664dcfab0a1c1ca4510e15
- **34.82s | G4** Inputs released during interruption; refs: 9247ff115ab943d29def61c41c9163dc

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 2, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `23.818s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `1476.174s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| asteroid_capitalist:long_inter_dispatch_gap | deferred | None | N/A | N/A |  |
| asteroid_capitalist:visual_quality_not_assessed | deferred | None | N/A | N/A |  |

Codex reported 2 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


