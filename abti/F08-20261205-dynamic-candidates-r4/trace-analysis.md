# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": ["cavebots"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": ["cavebots"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 1, "expected": 1, "missing": [], "run_id": "F08-20261205-dynamic-candidates-r4_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.09666666666666666, "errors": [], "expected_aggregate": 0.09666666666666666, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.8.9"}, {"classification": "historical_context", "compatible": false, "reference": "experiments"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 4851, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 10425638, "dropped": 0, "dropped_essential": 0, "events": 4850, "flush_complete": true, "flush_duration_s": 5.0193979404866695e-05, "instrumentation_overhead_s": 0.3042748335865326, "producer_overhead_s": 0.006674022355582565, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 36, "saturation": 0, "serialization_s": 0.16057511378312483, "total_instrumentation_overhead_s": 0.3109488559421152, "trace_bytes": 10425638, "write_errors": 0, "writer_busy_s": 0.49699708918342367, "writer_terminated": true, "written": 4850}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.031173337792642142, "p95_s": 0.066165, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.008744254180602007, "p95_s": 0.014349, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 94, "mean_s": 0.23851543130102923, "p95_s": 0.2808102855924517, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "1eeda9eb752d4091995cfe41a3a413d5"}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "5e1637a84cbe495da4db2943203c7b43"}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "c108664a77084163967126ea95faf123"}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "9043c24b8ea4493c86bfb650abb8209f"}], "proposals": 5, "requests": 6, "responses": 6, "unmatched": 4}`
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `0a72ad52b19b447f99dfff43e5a56843` at `61.58791273395764s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `8687baa6688c4ed19f71beb3c22398db` at `61.58792893495411s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `a8834af2e3b24a65b86aaf8a3d544761` at `61.587945455976296s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `00d1cd0b2c524a39b735371dcd790c3f` at `61.5879609749536s`.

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
Value: `{"cavebots": {"decision_count": 299, "lifecycle_samples": 299, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"cavebots": {"completed_actions": 93, "completed_without_physical_dispatch": 0, "cpu_opportunities": 290, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 93, "effective_actions": 93, "physical_inputs": 258, "selected_decisions": 290}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.010638297872340425, "execution_states": {"cancelled": 1, "completed": 93}, "terminal_executions": 94}`
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `3e3512f2e5e741cc9a8d2fbe52ef687f` at `61.58720947196707s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 299 of 299 eligible samples. 0 violated the rule.
Value: `{"eligible": 299, "verified": 299}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 1 of 1 eligible samples. 0 violated the rule.
Value: `{"eligible": 1, "verified": 1}`

### F6-03 — Macro horizon: NOT_APPLICABLE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 83 of 83 eligible samples. 0 violated the rule.
Value: `{"eligible": 83, "verified": 83}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 2}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 5, "games": {"cavebots": {"count": 5, "median_s": 8.551516, "p95_s": 18.269668}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 100, "intentionally_evicted": 104, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"cavebots": {"fraction": 0.023466482326312627, "lifecycle_s": 59.5999, "observed_s": 1.3985999999999998}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.5999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 43, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: INSUFFICIENT_EVIDENCE
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"F08-20261205-dynamic-candidates-r4_r01_cavebots": {"actionable_guidance_delay_s": 53.80629636597587, "first_observation_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `7855a0af52cd4a74bc86ca69dc1f5fcd` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 30, "association_rate": 0.0, "associations": [{"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "da796c2ed2bc4d5c8d905d27b661ddde", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "edfc74e693e04709b044cf5ec1b5870e", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "508343ce696948e5b0134553fdc05d4f", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "cb9acbc06ff04d4c824977ac68395fb6", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "f063350f6bc040a6811ea7b0e2692468", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "28e5e85886dc449e861a9bd704c3b049", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "bbd6cd281fec4f988866a2c2837b09a3", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "d8ef3d419a844513bdcbb43045df9552", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "1469fe942d3e42f38e4b1c056b367003", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "ee1182baad594c10a564ee28cb4c9145", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "dd0fb4b9b158420fb9054e71dfb9b8f2", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "83d1a09d80e74ee888fef80209f590ff", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "08576d8e64ea496fbbe484db3982cc0b", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "c513a8ef7c3c492fa143a9af368fb4f3", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "93e9b95c640743f0b6452c166c9e77f2", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "215147f23aca404eb4e0dc5935464139", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "e6b24be185da4e5bb82c978bc093cc42", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "277b34fb6cf34e0399f28af5d2d31c4a", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "f7dbeb2195aa48a7bdca999b016111ca", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "664c975f96d64ac6aca9163dfd918c43", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "30a097e4945b48d0b81878be853ca2c0", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "3ad39492755d42cbb33479d49457d7e5", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "1242d52415f242bc8bb4be704182088e", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "6551f335950849cbbc096d2c8a34feab", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "fc1982318042430db402f2dfa87ef0d6", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "e368e08b1b51489ea1f6e30988555b49", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "73b41a60f28449a4b8e1eefe91ea8a12", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "fc2591d90719484f8a52613375d410a9", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "42b21f794daa4c43bcc291c06efe490b", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r4_r01_cavebots", "guidance_event_id": "01750d9f299a4a62a99e36ffc377ab11", "guidance_request_id": "33043016a7ec45c1a8310de01bd36bf1", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `da796c2ed2bc4d5c8d905d27b661ddde` at `54.00168143899646s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `edfc74e693e04709b044cf5ec1b5870e` at `54.20101421698928s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `508343ce696948e5b0134553fdc05d4f` at `54.40084475197364s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `cb9acbc06ff04d4c824977ac68395fb6` at `54.60127950197784s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `f063350f6bc040a6811ea7b0e2692468` at `54.800979179970454s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `28e5e85886dc449e861a9bd704c3b049` at `55.00130300200544s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `bbd6cd281fec4f988866a2c2837b09a3` at `55.20102437096648s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `d8ef3d419a844513bdcbb43045df9552` at `55.40077830100199s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `1469fe942d3e42f38e4b1c056b367003` at `55.60079911199864s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `ee1182baad594c10a564ee28cb4c9145` at `55.801101913966704s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `dd0fb4b9b158420fb9054e71dfb9b8f2` at `56.00079661200289s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl` event `83d1a09d80e74ee888fef80209f590ff` at `56.2007433649851s`.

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
Value: `{"context_reuses": 0, "events": 118, "malformed": 0, "scene_transitions": 1, "trial_events": 117}`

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
| F5-03 | Strategic proposal freshness | Partial | F5-03 | PASS |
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
| F6-04 | Macro activation and rejection reasons | Partial | F6-04 | PASS |
| F6-05 | Macro completion and interruption consistency | Partial | R-07 | WARNING |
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
| F7-08 | Execution completion and cancellation | Partial | R-07 | WARNING |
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
| M-01 | Model request and response completeness | Partial | R-07 | WARNING |
| M-02 | Response contract and schema validity | Partial | R-06 | PASS |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Partial | R-06 | PASS |
| M-05 | Inference latency and latency outliers | Covered | M-05 | PASS |
| M-06 | Context budget utilization | Unimplemented | — | — |
| M-07 | Redundant prompts, screenshots and history | Unimplemented | — | — |
| M-08 | Useful proposal generation relative to inference workload | Unimplemented | — | — |
| T-01 | Trace schema and required fields | Covered | T-01 | PASS |
| T-02 | Event ID uniqueness | Covered | T-02 | PASS |
| T-03 | Event sequence integrity | Covered | T-02 | PASS |
| T-04 | Timestamp consistency | Unimplemented | — | — |
| T-05 | Correlation ID and reference integrity | Unimplemented | — | — |
| T-06 | Request, proposal and execution lifecycle reconciliation | Covered | R-07 | WARNING |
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


