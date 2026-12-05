# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E01", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889E01-20261204T210704Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.03703907472613459, "errors": [], "expected_aggregate": 0.03703907472613459, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.8-C"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 45440, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 20130261, "dropped": 0, "dropped_essential": 0, "events": 12689, "flush_complete": true, "flush_duration_s": 5.16570289619267e-05, "instrumentation_overhead_s": 0.630171763827093, "producer_overhead_s": 0.04381803952855989, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 3, "saturation": 0, "serialization_s": 0.36818904272513464, "total_instrumentation_overhead_s": 0.6739898033556528, "trace_bytes": 20130261, "write_errors": 0, "writer_busy_s": 2.571653130231425, "writer_terminated": true, "written": 12689}, {"bytes_written": 20351271, "dropped": 0, "dropped_essential": 0, "events": 12689, "flush_complete": true, "flush_duration_s": 5.592498928308487e-05, "instrumentation_overhead_s": 0.6353671594406478, "producer_overhead_s": 0.04093477415153757, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.36931959609501064, "total_instrumentation_overhead_s": 0.6763019335921854, "trace_bytes": 20351271, "write_errors": 0, "writer_busy_s": 3.56254472094588, "writer_terminated": true, "written": 12689}, {"bytes_written": 18176899, "dropped": 0, "dropped_essential": 0, "events": 11337, "flush_complete": true, "flush_duration_s": 3.460503648966551e-05, "instrumentation_overhead_s": 0.7236938184360042, "producer_overhead_s": 0.04370734450640157, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.37877479090821, "total_instrumentation_overhead_s": 0.7674011629424058, "trace_bytes": 18176899, "write_errors": 0, "writer_busy_s": 2.6983235907391645, "writer_terminated": true, "written": 11337}, {"bytes_written": 16611838, "dropped": 0, "dropped_essential": 0, "events": 8721, "flush_complete": true, "flush_duration_s": 4.2049039620906115e-05, "instrumentation_overhead_s": 0.36828329728450626, "producer_overhead_s": 0.022411695565097034, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 5, "saturation": 0, "serialization_s": 0.20544462831458077, "total_instrumentation_overhead_s": 0.3906949928496033, "trace_bytes": 16611838, "write_errors": 0, "writer_busy_s": 0.5304774940595962, "writer_terminated": true, "written": 8721}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.1317689331220814, "p95_s": 0.230787, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.008203335223482322, "p95_s": 0.014764, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4639, "mean_s": 0.22543416378055622, "p95_s": 0.4003376470063813, "threshold_s": 2.0}`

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

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 11.001, "end_s": 51.0966, "first_observation_id": "V889E01-20261204T210704Z_r01_asteroid_capitalist:199", "game_id": "asteroid_capitalist", "last_observation_id": "V889E01-20261204T210704Z_r01_asteroid_capitalist:253", "lifecycle_owned": false, "preceding_execution_id": "1e7565a730404102b98bdd3354bc5069:22aba340", "start_s": 40.0958}]`
Evidence: `episodes/V889E01-20261204T210704Z_r01_asteroid_capitalist/trace.jsonl` event `3834a7f2918740bebacc66ad11b35ff9` at `40.0958s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 952, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1492, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1433, "effective_actions": 952, "physical_inputs": 3349, "selected_decisions": 1492}, "blarglike": {"completed_actions": 1463, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1481, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 1481, "effective_actions": 1463, "physical_inputs": 2980, "selected_decisions": 1481}, "cavebots": {"completed_actions": 1108, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1486, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1422, "effective_actions": 1108, "physical_inputs": 2317, "selected_decisions": 1486}, "off_line": {"completed_actions": 300, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1478, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 300, "effective_actions": 300, "physical_inputs": 1437, "selected_decisions": 1478}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.1758999784436301, "execution_states": {"cancelled": 816, "completed": 3823}, "terminal_executions": 4639}`
Evidence: `episodes/V889E01-20261204T210704Z_r01_asteroid_capitalist/trace.jsonl` event `771d2bf7e1924e46ad73d7f400254ba5` at `2.7272049940074794s`.
Evidence: `episodes/V889E01-20261204T210704Z_r01_asteroid_capitalist/trace.jsonl` event `85512b639f3b440e9e5410439be6abc4` at `2.8317054950166494s`.
Evidence: `episodes/V889E01-20261204T210704Z_r01_asteroid_capitalist/trace.jsonl` event `086f2f3fa423475f8e235b911fcbff83` at `3.1269544099923223s`.
Evidence: `episodes/V889E01-20261204T210704Z_r01_asteroid_capitalist/trace.jsonl` event `1e3cf16d43834121bfd1c6ee0cf86d70` at `3.228574556997046s`.
Evidence: `episodes/V889E01-20261204T210704Z_r01_asteroid_capitalist/trace.jsonl` event `96fc04e9f20843358bcfd61991333db1` at `3.5269424240104854s`.
Evidence: `episodes/V889E01-20261204T210704Z_r01_asteroid_capitalist/trace.jsonl` event `1e3100670b1f45968a2c4eff139ecc54` at `3.6269901060150005s`.
Evidence: `episodes/V889E01-20261204T210704Z_r01_asteroid_capitalist/trace.jsonl` event `bdae9f3a295d41a99bb301170418244c` at `3.9273850829922594s`.
Evidence: `episodes/V889E01-20261204T210704Z_r01_asteroid_capitalist/trace.jsonl` event `8ac0b7123b0a44b0b8b59753db9db623` at `4.028349257016089s`.
Evidence: `episodes/V889E01-20261204T210704Z_r01_asteroid_capitalist/trace.jsonl` event `af10508b4d1c4ab188100b6be98719fb` at `4.327095314976759s`.
Evidence: `episodes/V889E01-20261204T210704Z_r01_asteroid_capitalist/trace.jsonl` event `f184b207e4044a0a82e542e850edcfcc` at `4.428902173007373s`.
Evidence: `episodes/V889E01-20261204T210704Z_r01_asteroid_capitalist/trace.jsonl` event `402e3275e694489fade9f0a46086cbae` at `4.72737934498582s`.
Evidence: `episodes/V889E01-20261204T210704Z_r01_asteroid_capitalist/trace.jsonl` event `c352849a49b8466f91715f4d3e75adaa` at `4.828826476994436s`.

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
Observed: Verified 3518 of 3518 eligible samples. 0 violated the rule.
Value: `{"eligible": 3518, "verified": 3518}`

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
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5353, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.645/299.645s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.215/299.609s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.611/299.611s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6451, "observed_s": 299.6451}, "blarglike": {"fraction": 0.9953469323998495, "lifecycle_s": 299.6088, "observed_s": 298.2147}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.6113, "observed_s": 299.6113}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.5819000000001, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 294.791/299.582s=0.984 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6451, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6088, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6113, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9840080458799413, "lifecycle_s": 299.5819000000001, "observed_s": 294.79100000000005, "program_success_warning": false}}`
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
Value: `{"episodes": {"V889E01-20261204T210704Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": "V889E01-20261204T210704Z_r01_asteroid_capitalist:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E01-20261204T210704Z_r01_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": "V889E01-20261204T210704Z_r01_blarglike:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E01-20261204T210704Z_r01_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": "V889E01-20261204T210704Z_r01_cavebots:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E01-20261204T210704Z_r01_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": "V889E01-20261204T210704Z_r01_off_line:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889E01-20261204T210704Z_r01_asteroid_capitalist/trace.jsonl` event `5ea5bf19153a4f38b9845d00db5de00e` at `Nones`.
Evidence: `episodes/V889E01-20261204T210704Z_r01_blarglike/trace.jsonl` event `b7ac35f8ce79441fb39d1214e165b51d` at `Nones`.
Evidence: `episodes/V889E01-20261204T210704Z_r01_cavebots/trace.jsonl` event `48a5a7df57224a6aa9599688337e4c9b` at `Nones`.
Evidence: `episodes/V889E01-20261204T210704Z_r01_off_line/trace.jsonl` event `9f896aeebbfb40788b43463ba6a36408` at `Nones`.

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
Value: `{"context_reuses": 0, "events": 5802, "malformed": 0, "scene_transitions": 0, "trial_events": 5802}`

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


