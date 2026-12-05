# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E11", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: FAIL
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 0/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": false, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 0, "expected": 4, "missing": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "run_id": "V889E11-20261205T000517Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.031665446964486275, "errors": [], "expected_aggregate": 0.031665446964486275, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_reference", "compatible": false, "reference": "V8.8.9-E10"}, {"classification": "incomplete_current_run", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 10094, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 2743613, "dropped": 0, "dropped_essential": 0, "events": 1307, "flush_complete": true, "flush_duration_s": 5.731801502406597e-05, "instrumentation_overhead_s": 0.06033709761686623, "producer_overhead_s": 0.004381886508781463, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.04147227486828342, "total_instrumentation_overhead_s": 0.0647189841256477, "trace_bytes": 2743613, "write_errors": 0, "writer_busy_s": 0.11642539442982525, "writer_terminated": true, "written": 1307}, {"bytes_written": 4183690, "dropped": 0, "dropped_essential": 0, "events": 2220, "flush_complete": true, "flush_duration_s": 6.073398981243372e-05, "instrumentation_overhead_s": 0.09486955066677183, "producer_overhead_s": 0.0066282383049838245, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 21, "saturation": 0, "serialization_s": 0.06634130154270679, "total_instrumentation_overhead_s": 0.10149778897175565, "trace_bytes": 4183690, "write_errors": 0, "writer_busy_s": 0.16522718453779817, "writer_terminated": true, "written": 2220}, {"bytes_written": 9810589, "dropped": 0, "dropped_essential": 0, "events": 5087, "flush_complete": true, "flush_duration_s": 5.626596976071596e-05, "instrumentation_overhead_s": 0.23194789560511708, "producer_overhead_s": 0.015002591127995402, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 36, "saturation": 0, "serialization_s": 0.16026129393139854, "total_instrumentation_overhead_s": 0.24695048673311248, "trace_bytes": 9810589, "write_errors": 0, "writer_busy_s": 0.4668928396422416, "writer_terminated": true, "written": 5087}, {"bytes_written": 2971988, "dropped": 0, "dropped_essential": 0, "events": 1476, "flush_complete": true, "flush_duration_s": 5.464302375912666e-05, "instrumentation_overhead_s": 0.062162286427337676, "producer_overhead_s": 0.003968536271713674, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 29, "saturation": 0, "serialization_s": 0.036327561479993165, "total_instrumentation_overhead_s": 0.06613082269905135, "trace_bytes": 2971988, "write_errors": 0, "writer_busy_s": 0.07803526369389147, "writer_terminated": true, "written": 1476}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1370, "mean_s": 0.055841453284671536, "p95_s": 0.102312, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1370, "mean_s": 0.008002128602215167, "p95_s": 0.017467, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1016, "mean_s": 0.2679419944505803, "p95_s": 0.31079572736052796, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 4, "trace_errors": 0}`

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
Value: `{"missing_terminals": [{"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "74e740dde9bb4227808f848f9bdc7a0b"}, {"episode_id": "V889E11-20261205T000517Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "d78d76383b194068b723eb59fb4c958e"}, {"episode_id": "V889E11-20261205T000517Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "755322e8f3cd4c31a584b0afc08caf65"}, {"episode_id": "V889E11-20261205T000517Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "8e89ea4a46a1445dad29ddc7140630bc"}, {"episode_id": "V889E11-20261205T000517Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "71d12d474ae24b39ba2c2df47b801f8e"}, {"episode_id": "V889E11-20261205T000517Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "aad281df1d21458cbc83d9592cf059be"}, {"episode_id": "V889E11-20261205T000517Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "4c32251e30e94136a46db1c1656a621f"}, {"episode_id": "V889E11-20261205T000517Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "105b39c8ba0641d3b9d95404922b6a67"}, {"episode_id": "V889E11-20261205T000517Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "70e90efc46ec43b1a9800e5de9878641"}, {"episode_id": "V889E11-20261205T000517Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "bfa4d79232494b92a9f730812722dfa0"}], "proposals": 19, "requests": 19, "responses": 19, "unmatched": 10}`
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `7e1d8d13502e44f1bb92921b48e66ab4` at `35.29436630097916s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_blarglike/trace.jsonl` event `86f88e38433b44649b128e98214af15a` at `60.92586181598017s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_blarglike/trace.jsonl` event `2394975f825b4d75b9da7e05ef988e99` at `60.925911198952235s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_cavebots/trace.jsonl` event `2b6fae9ef0b74d4fa9444b8e0f37b089` at `131.05010031803977s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_cavebots/trace.jsonl` event `d8ecf09d5bab4e008b7bac82f29b1fb9` at `131.05046668701107s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_cavebots/trace.jsonl` event `014ccb46d243480e8dfa7a088b5bd05c` at `131.05053660803242s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_cavebots/trace.jsonl` event `f1b86d1d85b142f5ab9ff98536fb0293` at `131.0505701309885s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_off_line/trace.jsonl` event `a6c28b569c61400897dd8f63499772dd` at `49.9625040179817s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_off_line/trace.jsonl` event `e9a7f87da3d64c2aaf8598a739999298` at `49.96254277101252s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_off_line/trace.jsonl` event `5b56a6ba45c34f9daab97780993a7152` at `49.96256252803141s`.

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

### R-11 — Lifecycle telemetry completeness: WARNING
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 173, "lifecycle_samples": 172, "recovery": null}, "blarglike": {"decision_count": 302, "lifecycle_samples": 301, "recovery": null}, "cavebots": {"decision_count": 647, "lifecycle_samples": 646, "recovery": null}, "off_line": {"decision_count": 248, "lifecycle_samples": 247, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 73, "completed_without_physical_dispatch": 0, "cpu_opportunities": 170, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 86, "effective_actions": 73, "physical_inputs": 210, "selected_decisions": 170}, "blarglike": {"completed_actions": 124, "completed_without_physical_dispatch": 0, "cpu_opportunities": 298, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 125, "effective_actions": 124, "physical_inputs": 251, "selected_decisions": 298}, "cavebots": {"completed_actions": 187, "completed_without_physical_dispatch": 0, "cpu_opportunities": 644, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 263, "effective_actions": 187, "physical_inputs": 614, "selected_decisions": 644}, "off_line": {"completed_actions": 49, "completed_without_physical_dispatch": 0, "cpu_opportunities": 229, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 49, "effective_actions": 49, "physical_inputs": 225, "selected_decisions": 229}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5738188976377953, "execution_states": {"cancelled": 583, "completed": 433}, "terminal_executions": 1016}`
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `fb690acf10aa4a7286724e59c15cbca3` at `1.683694529987406s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `3b7211eda33c4aa1bc55c5de88c82828` at `1.6930327449808829s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `52a57a6b99f3402f8eff5e170534463f` at `2.0825198679813184s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `9ee919f5d5324a2d9fb70a9f31d81937` at `2.091501082002651s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `673af5f175294d85bed2273c8506d96d` at `2.5007652919739485s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `f411af0510204c5b862e27778dda537a` at `2.513763692986686s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `221bdbd9afb1411abbdc16c0328e9791` at `2.888544966990594s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `4ad97202a2b9435c81f767354c257104` at `2.9025805369601585s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `22258303407b409b947182db964b90a6` at `3.2887089499854483s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `a8fe0ebb364f4b4e8269fdd7d17c0fe6` at `3.301288184011355s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `bea9679a162c41febbc2009078158a6b` at `3.681998787971679s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `42a29a90233f48c387c46ca77ab95e96` at `3.6952579490025528s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 1366 of 1366 eligible samples. 0 violated the rule.
Value: `{"eligible": 1366, "verified": 1366}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 9 of 9 eligible samples. 0 violated the rule.
Value: `{"eligible": 9, "verified": 9}`

### F6-03 — Macro horizon: NOT_APPLICABLE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 356 of 356 eligible samples. 0 violated the rule.
Value: `{"eligible": 356, "verified": 356}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 8}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 19, "games": {"asteroid_capitalist": {"count": 2, "median_s": 17.0972465, "p95_s": 19.874395}, "blarglike": {"count": 3, "median_s": 21.270661, "p95_s": 28.594518}, "cavebots": {"count": 10, "median_s": 6.164956, "p95_s": 19.996521}, "off_line": {"count": 4, "median_s": 10.552954, "p95_s": 22.729501}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 970, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889E11-20261205T000517Z_r01_asteroid_capitalist": 20.881781166011933, "V889E11-20261205T000517Z_r01_blarglike": 32.111178633989766, "V889E11-20261205T000517Z_r01_cavebots": 20.02836999000283, "V889E11-20261205T000517Z_r01_off_line": 28.15853345801588}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 34.401/34.401s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 59.399/60.199s=0.987 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 129.200/129.200s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 34.4008, "observed_s": 34.4008}, "blarglike": {"fraction": 0.9867058475665871, "lifecycle_s": 60.199400000000004, "observed_s": 59.399100000000004}, "cavebots": {"fraction": 1.0, "lifecycle_s": 129.19969999999998, "observed_s": 129.19969999999998}, "off_line": {"fraction": 0.0, "lifecycle_s": 49.4007, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 45.200/49.401s=0.915 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 34.4008, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 60.199400000000004, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 129.19969999999998, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9149728647569771, "lifecycle_s": 49.4007, "observed_s": 45.2003, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889E11-20261205T000517Z_r01_asteroid_capitalist": 20.881781166011933, "V889E11-20261205T000517Z_r01_blarglike": 32.111178633989766, "V889E11-20261205T000517Z_r01_cavebots": 20.02836999000283, "V889E11-20261205T000517Z_r01_off_line": 28.15853345801588}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889E11-20261205T000517Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 20.00126560695935, "first_observation_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.015942782978527248, "provisional_before_first_decision": true, "validated_objective_delay_s": 20.001048669975717}, "V889E11-20261205T000517Z_r01_blarglike": {"actionable_guidance_delay_s": 31.399834220996127, "first_observation_id": "V889E11-20261205T000517Z_r01_blarglike:0", "objective_request_delay_s": 10.009226387017407, "provisional_before_first_decision": true, "validated_objective_delay_s": 31.399601402983535}, "V889E11-20261205T000517Z_r01_cavebots": {"actionable_guidance_delay_s": 18.20100795297185, "first_observation_id": "V889E11-20261205T000517Z_r01_cavebots:0", "objective_request_delay_s": 0.010504895995836705, "provisional_before_first_decision": true, "validated_objective_delay_s": 18.20081205497263}, "V889E11-20261205T000517Z_r01_off_line": {"actionable_guidance_delay_s": 27.60127848800039, "first_observation_id": "V889E11-20261205T000517Z_r01_off_line:0", "objective_request_delay_s": 4.803884232998826, "provisional_before_first_decision": true, "validated_objective_delay_s": 27.60106628900394}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `9a6fc7b85d304962b269dfa63fe6ad0b` at `Nones`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_blarglike/trace.jsonl` event `9e811c8d0a874ac3bcb766882d7ba621` at `Nones`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_cavebots/trace.jsonl` event `aa4675a6c29345dbb0d8ef3765eefb39` at `Nones`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_off_line/trace.jsonl` event `21756795000944a29b8295c53287ef2c` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 617, "association_rate": 0.0, "associations": [{"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "a1afd717ff3a4704aebce2fcf73cf750", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "216e5b4de3914dcb9b0f7026a0a5015b", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "7fb141bad6434b5293829d44265efa51", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "d400a1dd5482402bb51003bdfbedea92", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "bf838a4b616742e09ac63266040243e1", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "62c6b96a83ef4309a29e20935607e15b", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "d89e25adbc774ef9bc10a8d4bcb36a8c", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "2cbe5f7064bf4eb7a73833371ca14b52", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "4f52be645183403abb628c54f7ec29d5", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "477ef66b4857412192ab9970d4040d84", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "39d136c99bdf4219b6c186f90af7af91", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "ef9c617f0e374c2482a357c9e9fbc435", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "08f9c6128ca54aa1a1641059cdea217f", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "81c63c7abb3f476d9707960fc6c8ecbb", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "a50ef02323d249f89a960165add74db1", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "d3533bad6a234f079d5ed68a75acd253", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "c5d55914286a4730946d8a1a05ee5126", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "b76444be408147bb8be7f1571a271f5c", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "520722fcf46b42ea9a1d93d708209daa", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "5fef33ab7f1b41669b82ab2d2cafaef0", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "9c6225e9cde84759b2210940ac21a2f6", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "897d78be49384de184ab6ccb0804996f", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "dbdfcc32b6194b6796e3511cdf760ba9", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "dc931f1d81b44d30a7a7d0cd50d71cde", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "f3e7ecc38d8c4adc8e84c5441d4bfc00", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "f2f6f5b210b54b489e96e3d44c98e10b", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "d806d5924a93470c9917a78aa8158702", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "42c7e67332bc4582a100591f0c4fb170", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "5e2cbabdc0a84da6a07a0a4658a090b7", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "93dd7728f1a3496396e90945170382c7", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "9df1b3dd8fee4bb29ae89b9d79591fcc", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}, {"episode_id": "V889E11-20261205T000517Z_r01_asteroid_capitalist", "guidance_event_id": "2b467164fd89478da43916383a334010", "guidance_request_id": "bd5c28d7d38b47068578db037d154713", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `a1afd717ff3a4704aebce2fcf73cf750` at `20.200962900009472s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `216e5b4de3914dcb9b0f7026a0a5015b` at `20.40091194800334s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `7fb141bad6434b5293829d44265efa51` at `20.6007572109811s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `d400a1dd5482402bb51003bdfbedea92` at `20.80090392997954s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `bf838a4b616742e09ac63266040243e1` at `21.00075724796625s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `62c6b96a83ef4309a29e20935607e15b` at `21.20083386497572s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `d89e25adbc774ef9bc10a8d4bcb36a8c` at `21.400463502970524s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `2cbe5f7064bf4eb7a73833371ca14b52` at `21.600450672965962s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `4f52be645183403abb628c54f7ec29d5` at `21.8012188290013s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `477ef66b4857412192ab9970d4040d84` at `22.000847926014103s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `39d136c99bdf4219b6c186f90af7af91` at `22.20080664200941s`.
Evidence: `episodes/V889E11-20261205T000517Z_r01_asteroid_capitalist/trace.jsonl` event `ef9c617f0e374c2482a357c9e9fbc435` at `22.401261499966495s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 4/4.
Value: `{"discovery_events": 4, "invalid": 0}`

### V82-02 — Indicator measurement integrity: INSUFFICIENT_EVIDENCE
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 0}`

### V82-03 — Indicator temporal consistency: INSUFFICIENT_EVIDENCE
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 0}`

### V82-04 — Objective reward semantics: INSUFFICIENT_EVIDENCE
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 0, "invalid": 0}`

### V82-05 — Reward attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed outcomes reference eligible physical executions.
Observed: Attributed reward events reference a physical-dispatch trace record.
Value: `{"attributed": 0, "unmatched": 0}`

### V82-06 — Objective reward learning influence: INSUFFICIENT_EVIDENCE
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: CPU updates require attributed execution, candidate identity and applied learning evidence.
Value: `{"invalid": 0, "learning_updates": 0}`

### V82-07 — Objective reward duplicate prevention: INSUFFICIENT_EVIDENCE
Expected: Each reward event produces at most one learning update.
Observed: Each reward event is applied no more than once.
Value: `{"duplicate_updates": 0, "learning_updates": 0}`

### V82-08 — Evaluator isolation: PASS
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 4}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 273}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 99, "events": 1269, "malformed": 0, "scene_transitions": 0, "trial_events": 1170}`

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Covered | F1-01 | PASS |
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
| B-02 | Game and episode coverage | Covered | B-02 | FAIL |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | PASS |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


