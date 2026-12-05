# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E02", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889R02-20261205T010643Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.07633271535780338, "errors": [], "expected_aggregate": 0.07633271535780338, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_reference", "compatible": false, "reference": "V8.8.9-E01"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 39586, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 20766934, "dropped": 0, "dropped_essential": 0, "events": 10344, "flush_complete": true, "flush_duration_s": 7.687497418373823e-05, "instrumentation_overhead_s": 0.4782074146787636, "producer_overhead_s": 0.03547669138060883, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 5, "saturation": 0, "serialization_s": 0.32769573881523684, "total_instrumentation_overhead_s": 0.5136841060593724, "trace_bytes": 20766934, "write_errors": 0, "writer_busy_s": 0.7913116984418593, "writer_terminated": true, "written": 10344}, {"bytes_written": 20038671, "dropped": 0, "dropped_essential": 0, "events": 10853, "flush_complete": true, "flush_duration_s": 6.763701094314456e-05, "instrumentation_overhead_s": 0.4538999788928777, "producer_overhead_s": 0.03393411042634398, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 9, "saturation": 0, "serialization_s": 0.31296507199294865, "total_instrumentation_overhead_s": 0.4878340893192217, "trace_bytes": 20038671, "write_errors": 0, "writer_busy_s": 0.7912982695852406, "writer_terminated": true, "written": 10853}, {"bytes_written": 19370334, "dropped": 0, "dropped_essential": 0, "events": 9609, "flush_complete": true, "flush_duration_s": 0.0001537890057079494, "instrumentation_overhead_s": 0.46659652033122256, "producer_overhead_s": 0.03238364908611402, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 10, "saturation": 0, "serialization_s": 0.31195438152644783, "total_instrumentation_overhead_s": 0.4989801694173366, "trace_bytes": 19370334, "write_errors": 0, "writer_busy_s": 0.7305776806897484, "writer_terminated": true, "written": 9609}, {"bytes_written": 17331885, "dropped": 0, "dropped_essential": 0, "events": 8776, "flush_complete": true, "flush_duration_s": 8.72539822012186e-05, "instrumentation_overhead_s": 0.35448466578964144, "producer_overhead_s": 0.024423860828392208, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 12, "saturation": 0, "serialization_s": 0.21572972752619535, "total_instrumentation_overhead_s": 0.37890852661803365, "trace_bytes": 17331885, "write_errors": 0, "writer_busy_s": 0.45611348759848624, "writer_terminated": true, "written": 8776}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.05571323132088059, "p95_s": 0.103199, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.007099084723148765, "p95_s": 0.01439, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3866, "mean_s": 0.2682102666777373, "p95_s": 0.3153437725850381, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: INSUFFICIENT_EVIDENCE
Expected: Model inference and response parsing complete successfully.
Observed: No inference lifecycle evidence.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: INSUFFICIENT_EVIDENCE
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Lifecycle evidence not available.
Value: `{"missing_terminals": [], "proposals": 0, "requests": 0, "responses": 0, "unmatched": 0}`

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: PASS
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "cavebots": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 578, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 647, "effective_actions": 578, "physical_inputs": 1438, "selected_decisions": 1495}, "blarglike": {"completed_actions": 648, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1493, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 649, "effective_actions": 648, "physical_inputs": 1299, "selected_decisions": 1493}, "cavebots": {"completed_actions": 371, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 489, "effective_actions": 371, "physical_inputs": 1383, "selected_decisions": 1495}, "off_line": {"completed_actions": 300, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1481, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 300, "effective_actions": 300, "physical_inputs": 1476, "selected_decisions": 1481}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5093119503362649, "execution_states": {"cancelled": 1969, "completed": 1897}, "terminal_executions": 3866}`
Evidence: `episodes/V889R02-20261205T010643Z_r01_asteroid_capitalist/trace.jsonl` event `68daeb55ea254e4a99bed44675b0c955` at `2.1308958220179193s`.
Evidence: `episodes/V889R02-20261205T010643Z_r01_asteroid_capitalist/trace.jsonl` event `18467333309f4f6da38a17febff7224c` at `2.141432204982266s`.
Evidence: `episodes/V889R02-20261205T010643Z_r01_asteroid_capitalist/trace.jsonl` event `2fe2079100684b9e82931ff743fbf267` at `2.5304980450309813s`.
Evidence: `episodes/V889R02-20261205T010643Z_r01_asteroid_capitalist/trace.jsonl` event `b0d9c677f0d84347ba37e9ef32c0dc21` at `2.540092857030686s`.
Evidence: `episodes/V889R02-20261205T010643Z_r01_asteroid_capitalist/trace.jsonl` event `a21a01751d9640cf862abc52772ceb04` at `2.9338146410300396s`.
Evidence: `episodes/V889R02-20261205T010643Z_r01_asteroid_capitalist/trace.jsonl` event `366352c0677c4c45a56688afc2ba54bd` at `2.9447232439997606s`.
Evidence: `episodes/V889R02-20261205T010643Z_r01_asteroid_capitalist/trace.jsonl` event `43bf3ea1c5d0415facbc71f9fc42d12d` at `3.3416947390069254s`.
Evidence: `episodes/V889R02-20261205T010643Z_r01_asteroid_capitalist/trace.jsonl` event `e844800cf9494c6eb441524c1da34007` at `3.354116806993261s`.
Evidence: `episodes/V889R02-20261205T010643Z_r01_asteroid_capitalist/trace.jsonl` event `1e0418769c4c4003a0ce636383fa2cdb` at `3.7326500809867866s`.
Evidence: `episodes/V889R02-20261205T010643Z_r01_asteroid_capitalist/trace.jsonl` event `fbf5d533d81949e796d7ee90e5fb3a8d` at `3.7457641700166278s`.
Evidence: `episodes/V889R02-20261205T010643Z_r01_asteroid_capitalist/trace.jsonl` event `564db11aa77e41cea126106b0e9db177` at `4.135114394011907s`.
Evidence: `episodes/V889R02-20261205T010643Z_r01_asteroid_capitalist/trace.jsonl` event `e4c156bba8034f2b96857f3bbc1c196a` at `4.147853518021293s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: NOT_APPLICABLE
Expected: Recorded acceptance age is within its configured budget.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-03 — Macro horizon: NOT_APPLICABLE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1392 of 1392 eligible samples. 0 violated the rule.
Value: `{"eligible": 1392, "verified": 1392}`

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

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5596, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.199/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.601, "observed_s": 299.601}, "blarglike": {"fraction": 0.9953231005853801, "lifecycle_s": 299.6002, "observed_s": 298.19899999999996}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.5988, "observed_s": 299.5988}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.5999, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.400/299.600s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.601, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6002, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5988, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.985982305067525, "lifecycle_s": 299.5999, "observed_s": 295.4002, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: INSUFFICIENT_EVIDENCE
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889R02-20261205T010643Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": "V889R02-20261205T010643Z_r01_asteroid_capitalist:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R02-20261205T010643Z_r01_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": "V889R02-20261205T010643Z_r01_blarglike:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R02-20261205T010643Z_r01_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": "V889R02-20261205T010643Z_r01_cavebots:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R02-20261205T010643Z_r01_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": "V889R02-20261205T010643Z_r01_off_line:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889R02-20261205T010643Z_r01_asteroid_capitalist/trace.jsonl` event `cda5176494f9451cb07884e3d2192879` at `Nones`.
Evidence: `episodes/V889R02-20261205T010643Z_r01_blarglike/trace.jsonl` event `a7fcf1ec52154f5381e5f44dcc758e0c` at `Nones`.
Evidence: `episodes/V889R02-20261205T010643Z_r01_cavebots/trace.jsonl` event `e6d3bf9cebf54805bcd1fec986b41cbf` at `Nones`.
Evidence: `episodes/V889R02-20261205T010643Z_r01_off_line/trace.jsonl` event `d7ee3124434449a183952c4a8e87c869` at `Nones`.

### E-06 — Strategic intervention effectiveness: INSUFFICIENT_EVIDENCE
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 0, "association_rate": null, "associations": [], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`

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

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 4663, "malformed": 0, "scene_transitions": 2, "trial_events": 4661}`

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Not applicable | F1-01 | NOT_APPLICABLE |
| F1-02 | Objective updates preserve provenance | Unimplemented | — | — |
| F1-03 | Objective consistency across strategy updates | Unimplemented | — | — |
| F1-04 | Intermediate objectives have observable completion criteria | Unimplemented | — | — |
| F1-05 | Objective changes have supporting evidence | Unimplemented | — | — |
| F1-06 | Completed or obsolete objectives are retired appropriately | Unimplemented | — | — |
| F2-01 | Screenshot availability and integrity | Covered | F2-01 | PASS |
| F2-02 | Screenshot freshness at decision time | Partial | F2-02 | PASS |
| F2-03 | Repeated or frozen screenshots | Unimplemented | — | — |
| F2-04 | Black, blank or loading-screen persistence | Unimplemented | — | — |
| F2-05 | Visual feature validity and numerical bounds | Unimplemented | — | — |
| F2-06 | Scene-change detection consistency | Unimplemented | — | — |
| F2-07 | Visual detection confidence and coverage | Unimplemented | — | — |
| F2-08 | Visual processing latency and missed observations | Unimplemented | — | — |
| F3-01 | Episode and scene isolation of world state | Unimplemented | — | — |
| F3-02 | Observation provenance of stored facts | Unimplemented | — | — |
| F3-03 | Stale world-state information | Unimplemented | — | — |
| F3-04 | Contradictory structured knowledge | Unimplemented | — | — |
| F3-05 | Confidence updates and supporting evidence | Unimplemented | — | — |
| F3-06 | Temporal consistency of tracked entities and state | Unimplemented | — | — |
| F3-07 | Relevant memory retrieval and context duplication | Unimplemented | — | — |
| F4-01 | Action-effect attribution to actual executed inputs | Unimplemented | — | — |
| F4-02 | Input-to-effect temporal consistency | Unimplemented | — | — |
| F4-03 | Repeated mechanics experiments without new evidence | Unimplemented | — | — |
| F4-04 | Mechanics claims with supporting observations | Unimplemented | — | — |
| F4-05 | Contradictory mechanics hypotheses | Unimplemented | — | — |
| F4-06 | Predicted versus observed action effects | Unimplemented | — | — |
| F4-07 | Utilization of previously confirmed mechanics | Unimplemented | — | — |
| F5-01 | Strategic request trigger validity | Unimplemented | — | — |
| F5-02 | Event deduplication and cooldown effectiveness | Unimplemented | — | — |
| F5-03 | Strategic proposal freshness | Not applicable | F5-03 | NOT_APPLICABLE |
| F5-04 | Strategic proposal applicability | Unimplemented | — | — |
| F5-05 | Strategy lifetime and premature replacement | Unimplemented | — | — |
| F5-06 | Objective and strategy churn | Unimplemented | — | — |
| F5-07 | Guidance references valid action candidates | Unimplemented | — | — |
| F5-08 | Expected outcomes are subsequently assessed | Unimplemented | — | — |
| F5-09 | Actual influence of strategic guidance | Unimplemented | — | — |
| F5-10 | Strategy continuation, replacement and recovery effectiveness | Unimplemented | — | — |
| F6-01 | Macro response contract validity | Unimplemented | — | — |
| F6-02 | Macro compilation correctness | Unimplemented | — | — |
| F6-03 | Macro timing and execution horizon | Not applicable | F6-03 | NOT_APPLICABLE |
| F6-04 | Macro activation and rejection reasons | Missing evidence | F6-04 | INSUFFICIENT_EVIDENCE |
| F6-05 | Macro completion and interruption consistency | Missing evidence | R-07 | INSUFFICIENT_EVIDENCE |
| F6-06 | Generated-controller source validation | Unimplemented | — | — |
| F6-07 | Generated-controller activation and initialization | Unimplemented | — | — |
| F6-08 | Controller action validity and applicability | Unimplemented | — | — |
| F6-09 | Controller failure, termination and fallback | Unimplemented | — | — |
| F6-10 | Actual controller utilization and gameplay contribution | Unimplemented | — | — |
| F7-01 | Decision cadence against the 200 ms target | Partial | R-04 | PASS |
| F7-02 | Missed decision boundaries and scheduling gaps | Covered | R-04 | PASS |
| F7-03 | Screenshot capture latency | Covered | R-01 | PASS |
| F7-04 | Decision computation latency | Covered | R-02 | PASS |
| F7-05 | Observation-to-action latency | Covered | R-03 | PASS |
| F7-06 | Exclusive execution ownership | Partial | R-08 | PASS |
| F7-07 | Intended versus dispatched input consistency | Partial | F7-07 | PASS |
| F7-08 | Execution completion and cancellation | Missing evidence | R-07 | INSUFFICIENT_EVIDENCE |
| F7-09 | Key and mouse release correctness | Partial | R-08 | PASS |
| F7-10 | Action duration and repeat timing | Unimplemented | — | — |
| F7-11 | Fallback execution after failures | Unimplemented | — | — |
| F7-12 | Episode termination and runtime resource cleanup | Unimplemented | — | — |
| F8-01 | Assessment availability and coverage | Unimplemented | — | — |
| F8-02 | Reward validity and numerical bounds | Unimplemented | — | — |
| F8-03 | Reward attribution to executed actions | Unimplemented | — | — |
| F8-04 | Reward correlation with evaluator-side progress | Unimplemented | — | — |
| F8-05 | Positive rewards during objective regression | Unimplemented | — | — |
| F8-06 | Negative rewards during objective improvement | Unimplemented | — | — |
| F8-07 | Potentially false stagnation assessments | Unimplemented | — | — |
| F8-08 | Strategy success and failure evidence | Unimplemented | — | — |
| F8-09 | Assessment horizon adequacy | Unimplemented | — | — |
| F8-10 | Consistency between expected and observed outcomes | Unimplemented | — | — |
| F9-01 | Learning updates supported by actual execution | Unimplemented | — | — |
| F9-02 | Repeated ineffective actions | Unimplemented | — | — |
| F9-03 | Repeated unsuccessful strategies | Unimplemented | — | — |
| F9-04 | Penalty applicability and contextual consistency | Not applicable | F9-04 | NOT_APPLICABLE |
| F9-05 | Penalty effectiveness against objective progress | Unimplemented | — | — |
| F9-06 | Exploration and exploitation balance | Unimplemented | — | — |
| F9-07 | Utilization of successful actions and strategies | Unimplemented | — | — |
| F9-08 | Behavioural improvement over the episode | Unimplemented | — | — |
| M-01 | Model request and response completeness | Missing evidence | R-07 | INSUFFICIENT_EVIDENCE |
| M-02 | Response contract and schema validity | Missing evidence | R-06 | INSUFFICIENT_EVIDENCE |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Missing evidence | R-06 | INSUFFICIENT_EVIDENCE |
| M-05 | Inference latency and latency outliers | Missing evidence | M-05 | INSUFFICIENT_EVIDENCE |
| M-06 | Context budget utilization | Unimplemented | — | — |
| M-07 | Redundant prompts, screenshots and history | Unimplemented | — | — |
| M-08 | Useful proposal generation relative to inference workload | Unimplemented | — | — |
| T-01 | Trace schema and required fields | Covered | T-01 | PASS |
| T-02 | Event ID uniqueness | Covered | T-02 | PASS |
| T-03 | Event sequence integrity | Covered | T-02 | PASS |
| T-04 | Timestamp consistency | Unimplemented | — | — |
| T-05 | Correlation ID and reference integrity | Unimplemented | — | — |
| T-06 | Request, proposal and execution lifecycle reconciliation | Missing evidence | R-07 | INSUFFICIENT_EVIDENCE |
| T-07 | Trace drops, persistence errors and completeness | Partial | T-03 | PASS |
| T-08 | Consistency between traces and reported aggregate metrics | Partial | R-12 | PASS |
| B-01 | Benchmark configuration matches declared protocol | Covered | B-01 | PASS |
| B-02 | Game and episode coverage | Covered | B-02 | PASS |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | PASS |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


