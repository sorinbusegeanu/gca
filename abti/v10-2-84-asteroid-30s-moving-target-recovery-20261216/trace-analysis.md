# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: FAIL
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Benchmark configuration does not match the declared profile or its duration is invalid.
Value: `{"count": 1, "samples": [{"actual": "Lumine2-EN", "expected": "gpt-6-luna", "field": "model"}]}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["asteroid_capitalist"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-84-asteroid-30s-moving-target-recovery-20261216_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2.83-lumine2-lifecycle-candidate-fix"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V1"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 638, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 0, "inference_events": {"count": 0, "samples": []}, "model_calls": 0, "owner_transitions": {"count": 0, "samples": []}, "tokens": null}, "bytes_written": 472464, "dropped": 0, "dropped_essential": 0, "events": 606, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0002142240118701011, "instrumentation_overhead_s": 0.02945972909219563, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 8, "saturation": 0, "serialization_s": 0.01620025295414962, "total_instrumentation_overhead_s": 0.02945972909219563, "trace_bytes": 472464, "trace_writer": {"bytes_written": 472464, "dropped": 0, "dropped_essential": 0, "events": 606, "flush_complete": true, "flush_duration_s": 0.0002142240118701011, "instrumentation_overhead_s": 0.02945972909219563, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 8, "saturation": 0, "serialization_s": 0.01620025295414962, "total_instrumentation_overhead_s": 0.02945972909219563, "trace_bytes": 472464, "write_errors": 0, "writer_busy_s": 0.07943558605620638, "writer_terminated": true, "written": 606}, "write_errors": 0, "writer_busy_s": 0.07943558605620638, "writer_terminated": true, "written": 606}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.051281, "p95_s": 0.0531, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.038035, "p95_s": 0.0431, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.089316, "p95_s": 0.0936, "threshold_s": 2.0}`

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
Observed: No inference lifecycle evidence.
Value: `{"completed_requests": 0, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 0, "valid_empty_actions": 0}`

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

### R-08 — Input ownership and cleanup: INSUFFICIENT_EVIDENCE
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Input ownership evidence unavailable.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "official_executor_teardown": {"count": 0, "samples": []}, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: INSUFFICIENT_EVIDENCE
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-10 — Lifecycle ownership: INSUFFICIENT_EVIDENCE
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 0, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "asteroid_capitalist": {"completed_actions": null, "completed_programs": null, "completed_without_physical_dispatch": null, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 0, "physical_inputs": null, "selected_action_decisions": null, "selected_decisions": 0}}`

### R-13 — Action persistence and cancellation: INSUFFICIENT_EVIDENCE
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: No terminal action execution evidence was available.
Value: `{"cancelled_fraction": null, "execution_states": {}, "terminal_executions": 0}`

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
Value: `{"episodes": {"v10-2-84-asteroid-30s-moving-target-recovery-20261216_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 30.0–30.22602491499856 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `4a5b7dca81a544e197ee7fe481937f5c` |
| 1.2 | 0 | 0 | 0.0 | 0 | `e03d2c72f4b34e8cb10f949c7bc367c6` |
| 2.2 | 0 | 0 | 0.0 | 0 | `28b2bcb2964148498360252685b209d0` |
| 3.2 | 0 | 0 | 0.0 | 0 | `1c14aeb8295644d3ac45b3174c81c10d` |
| 4.2 | 0 | 0 | 0.0 | 0 | `81d3c70ba20948ef8cc08641e1af2444` |
| 5.2 | 0 | 0 | 0.0 | 0 | `4147f221c5ec4143b030b03f491b7060` |
| 6.2 | 0 | 0 | 0.0 | 0 | `c50a8c7324fd4777af3d721280956890` |
| 7.2 | 0 | 0 | 0.0 | 0 | `bd2f7e25e241452e9c9724e7c885c3ab` |
| 8.2 | 0 | 0 | 0.0 | 0 | `41a9c54e809d42f4986eae6ce21f52b0` |
| 9.2 | 0 | 0 | 0.0 | 0 | `de6e42eb193243f095d4bc16d67d2b5a` |
| 10.2 | 0 | 0 | 0.0 | 0 | `9d8dc8d491924cfb83d992fb9758ba79` |
| 11.2 | 0 | 0 | 0.0 | 0 | `cf6e0a148cca42a0946d2ba62c095a80` |
| 12.2 | 0 | 0 | 0.0 | 0 | `5b3f8cbfb4fa46efaa5d8e55d5f8755d` |
| 13.2 | 0 | 0 | 0.0 | 0 | `0eed1f9d9583496b8d5291c3e7708ec0` |
| 14.2 | 0 | 0 | 0.0 | 0 | `aecc5e75125349c8bd8628bf3d653db3` |
| 15.2 | 0 | 0 | 0.0 | 0 | `7b651730523245e488ab75f463def09a` |
| 16.2 | 0 | 0 | 0.0 | 0 | `a4dceff5997f4217b900a2ce274ae825` |
| 17.2 | 0 | 0 | 0.0 | 0 | `2b58acf544684823b39c85d13ba60c01` |
| 18.2 | 0 | 0 | 0.0 | 0 | `c9e2fb9c1f074f788803c6ee7cbe6438` |
| 19.2 | 0 | 0 | 0.0 | 0 | `0c2b5ede8eab42ea8ea480f56a525803` |
| 20.2 | 0 | 0 | 0.0 | 0 | `0db665b4154d41a89c0928f8703d702a` |
| 21.2 | 0 | 0 | 0.0 | 0 | `3150e80819fe4825b213608c6af1e3c3` |
| 22.2 | 0 | 0 | 0.0 | 0 | `51713669d4e249288556f6f733f21574` |
| 23.2 | 0 | 0 | 0.0 | 0 | `fb634564e3224581bb13044acd419a7c` |
| 24.2 | 0 | 0 | 0.0 | 0 | `df52dc005d2242609826356436341b09` |
| 25.2 | 0 | 0 | 0.0 | 0 | `a2f3ca90d8044602996874a1b671fd6e` |
| 26.2 | 0 | 0 | 0.0 | 0 | `a3f651e9bd77486ebee9876de536ca5d` |
| 27.2 | 0 | 0 | 0.0 | 0 | `64a38a7bb55c485ab0e9b7ba2c671cbd` |
| 28.2 | 0 | 0 | 0.0 | 0 | `5408351f9ad94ba1ae67719b2508c715` |
| 29.2 | 0 | 0 | 0.0 | 0 | `fc9083df65834571aa465572739bf842` |
| 30.0 | 0 | 0 | 0.0 | 0 | `10415befce8c42138760f921d66f926a` |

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 0 | 0 | 0 |

### asteroid_capitalist evidence details


## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — v10-2-84-asteroid-30s-moving-target-recovery-20261216_r01_01_asteroid_capitalist_asteroid_capitalist

- **30.23s | G4** Inputs released during interruption; refs: 0cce7b423197412395e1e3ca27ea5232

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 11; Not applicable: 6; Partial: 4; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `19.506s`; investigation duration this resume: `101.002s`; cumulative investigation duration: `101.002s`; per-issue limit: `200s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `1428.823s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10.2.84-AST-01 | incomplete | incomplete | 49.354 | 200.0 |  |
| V10.2.84-AST-02 | incomplete | incomplete | 51.648 | 200.0 |  |

Codex reported 2 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


