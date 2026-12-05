# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E04", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889R04-20261205T015356Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.06824561637501779, "errors": [], "expected_aggregate": 0.06824561637501779, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E03"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 46601, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 22648985, "dropped": 0, "dropped_essential": 0, "events": 11625, "flush_complete": true, "flush_duration_s": 0.00013439299073070288, "instrumentation_overhead_s": 0.5299754836596549, "producer_overhead_s": 0.03419692785246298, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 190, "saturation": 0, "serialization_s": 0.34645355108659714, "total_instrumentation_overhead_s": 0.5641724115121178, "trace_bytes": 22648985, "write_errors": 0, "writer_busy_s": 1.0909953101654537, "writer_terminated": true, "written": 11625}, {"bytes_written": 22421565, "dropped": 0, "dropped_essential": 0, "events": 12673, "flush_complete": true, "flush_duration_s": 8.36069812066853e-05, "instrumentation_overhead_s": 0.5117491812561639, "producer_overhead_s": 0.033960471278987825, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 280, "saturation": 0, "serialization_s": 0.34937892184825614, "total_instrumentation_overhead_s": 0.5457096525351517, "trace_bytes": 22421565, "write_errors": 0, "writer_busy_s": 1.0503219690872356, "writer_terminated": true, "written": 12673}, {"bytes_written": 21759137, "dropped": 0, "dropped_essential": 0, "events": 11439, "flush_complete": true, "flush_duration_s": 4.364200867712498e-05, "instrumentation_overhead_s": 0.53204727784032, "producer_overhead_s": 0.033043288392946124, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 174, "saturation": 0, "serialization_s": 0.35643043281743303, "total_instrumentation_overhead_s": 0.5650905662332661, "trace_bytes": 21759137, "write_errors": 0, "writer_busy_s": 1.112598923384212, "writer_terminated": true, "written": 11439}, {"bytes_written": 19596650, "dropped": 0, "dropped_essential": 0, "events": 10860, "flush_complete": true, "flush_duration_s": 5.615496775135398e-05, "instrumentation_overhead_s": 0.41737201472278684, "producer_overhead_s": 0.025041203247383237, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 150, "saturation": 0, "serialization_s": 0.2455105176777579, "total_instrumentation_overhead_s": 0.4424132179701701, "trace_bytes": 19596650, "write_errors": 0, "writer_busy_s": 0.5348428422003053, "writer_terminated": true, "written": 10860}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.05579025533689126, "p95_s": 0.103825, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.007790712141427619, "p95_s": 0.017413, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3752, "mean_s": 0.2689540430952986, "p95_s": 0.31670933158602566, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: 12 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 12, "post_episode_parse_failures": 12}`
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `3db8cea44025476181621b9d029b72b6` at `300.6778781930334s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `f55cabb9d9284b5e8e2058d728be800d` at `300.6779125780449s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `fc829fef3a744d6eaeb9c04ea66df53a` at `300.6779458000092s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `3f5f0a3d100b4aa79e98391d2c31c976` at `300.6779782610247s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_blarglike/trace.jsonl` event `9ca7b8df21f542348bc5c011678a2112` at `300.51823741104454s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_blarglike/trace.jsonl` event `8a022ef7d0dd47788ed444643c985cfe` at `300.5182849300327s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_blarglike/trace.jsonl` event `a776f72356d9466caeff69d207c82556` at `300.51903938903706s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_blarglike/trace.jsonl` event `74e20bd094da40f89fcece81b0cb1320` at `300.5191378550371s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_off_line/trace.jsonl` event `1fc2076256bf482989115b4b1f885e05` at `300.370843615965s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_off_line/trace.jsonl` event `a29002c11ede47ebbcddb89283ea211a` at `300.37096642696997s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_off_line/trace.jsonl` event `40e121d75ea6493fa0019cf4cce7c0ca` at `300.37120169895934s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_off_line/trace.jsonl` event `c386e1d74bb9478290e89d9ddac16ee4` at `300.37127947597764s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "1f245da98c25471dabe97d5ae9445890"}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "f7abd593ea0f4475b00abfcb10e738c8"}, {"episode_id": "V889R04-20261205T015356Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "ca1df394eabe4b1495c67f23d777a2a6"}, {"episode_id": "V889R04-20261205T015356Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "fdcf644a44624927842a1b753b155bc2"}, {"episode_id": "V889R04-20261205T015356Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "7a384e11283a4e92a2147887303c0c58"}, {"episode_id": "V889R04-20261205T015356Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "d0954f86b9ab417e9878e05cfaa96739"}, {"episode_id": "V889R04-20261205T015356Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "2be5978a12254ca58b236c657074a508"}, {"episode_id": "V889R04-20261205T015356Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b2ef9cbe1a4e4a2fb01b983445d2eb20"}, {"episode_id": "V889R04-20261205T015356Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "0f3e98ce395d4c1ba93544ad0289c285"}, {"episode_id": "V889R04-20261205T015356Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "bdb689512551465bb2ec6437934ba08a"}, {"episode_id": "V889R04-20261205T015356Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "aed59246e3d04b68ad51ce43a62f833b"}], "proposals": 100, "requests": 116, "responses": 116, "unmatched": 11}`
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `f7dfa23678df41958973cdf81dd30894` at `300.67872510501184s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `7be74ae79c6b4091bd2aa7e2c26e2798` at `300.6787354440312s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_blarglike/trace.jsonl` event `978f8e859ef948238efa8330837ce51d` at `300.5192634210107s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_blarglike/trace.jsonl` event `96db1e827b8241ecb2bdecd0283a43a4` at `300.5192819960066s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_blarglike/trace.jsonl` event `9fcdde230d3e420a8e10b8493a056a21` at `300.5192918740213s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_cavebots/trace.jsonl` event `6afc37ac8add424789924f39947c4425` at `301.59468070598086s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_cavebots/trace.jsonl` event `6bb984ccf6ba4e1c8a213d01bcbd5c1e` at `301.5946978679858s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_off_line/trace.jsonl` event `8c38cf07bbe64d54824ff0aa2f65ec0c` at `300.3719940689625s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_off_line/trace.jsonl` event `e2354e878a224448a556462ac9b34ced` at `300.37207176495576s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_off_line/trace.jsonl` event `230e217aac474cc798558a9cc318dbfa` at `300.3721151469508s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_off_line/trace.jsonl` event `34d1ed23746d45aaa82faa160676a0e5` at `300.3721912399633s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 519, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1497, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 563, "effective_actions": 519, "physical_inputs": 1490, "selected_decisions": 1497}, "blarglike": {"completed_actions": 683, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1473, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 684, "effective_actions": 683, "physical_inputs": 1369, "selected_decisions": 1473}, "cavebots": {"completed_actions": 409, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1490, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 527, "effective_actions": 409, "physical_inputs": 1414, "selected_decisions": 1490}, "off_line": {"completed_actions": 330, "completed_without_physical_dispatch": 12, "cpu_opportunities": 1460, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 318, "effective_actions": 330, "physical_inputs": 1461, "selected_decisions": 1460}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.48446215139442234, "execution_states": {"cancelled": 1824, "completed": 1941}, "terminal_executions": 3765}`
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `00928231403a48c4a93e48324cfbf696` at `1.672744556039106s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `8934575d5702445d8fb46c7d2e71dd88` at `1.6817393639939837s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `e869bddbd2344ad9a946d9aaef158518` at `2.071035542001482s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `996d3b0f325946c58cbb9a1100a39279` at `2.0816676760441624s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `d4d7b09cb17642e4b57124418755e8f3` at `2.4720657460275106s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `48bae8b486d44de8a2850269088c4544` at `2.4856513619888574s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `d807099b64cc4b118acbbaa5d443b6a5` at `2.876712077006232s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `b9d3f34d4ed04513bf88d8ded1dc91c4` at `2.88725070602959s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `ac096cfb327f49d5abfada9bb010ddda` at `3.271112840040587s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `c3a438353b46493c9a5d6de29cfcbd89` at `3.2840652160230093s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `9a45386d2bda411e9d88efbef2f44e09` at `3.671254974033218s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `543b4eec392c4c968cf0de6e1941222e` at `3.6847200540360063s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 128 of 128 eligible samples. 0 violated the rule.
Value: `{"eligible": 128, "verified": 128}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 42 of 42 eligible samples. 0 violated the rule.
Value: `{"eligible": 42, "verified": 42}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1362 of 1362 eligible samples. 0 violated the rule.
Value: `{"eligible": 1362, "verified": 1362}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 44}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 112, "games": {"asteroid_capitalist": {"count": 27, "median_s": 9.75228, "p95_s": 12.878981}, "blarglike": {"count": 28, "median_s": 7.979024000000001, "p95_s": 14.321595}, "cavebots": {"count": 27, "median_s": 9.843051, "p95_s": 13.318112}, "off_line": {"count": 30, "median_s": 7.554183, "p95_s": 10.470919}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5595, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.598/299.598s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.201/299.601s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.5982, "observed_s": 299.5982}, "blarglike": {"fraction": 0.995327449058881, "lifecycle_s": 299.60080000000005, "observed_s": 298.20090000000005}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.6002, "observed_s": 299.6002}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.60010000000005, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 150.001/299.600s=0.501 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5982, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60080000000005, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6002, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.500670393634715, "lifecycle_s": 299.60010000000005, "observed_s": 150.0009, "program_success_warning": false}}`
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
Value: `{"episodes": {"V889R04-20261205T015356Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 66.20567478000885, "first_observation_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R04-20261205T015356Z_r01_blarglike": {"actionable_guidance_delay_s": 56.206834945012815, "first_observation_id": "V889R04-20261205T015356Z_r01_blarglike:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R04-20261205T015356Z_r01_cavebots": {"actionable_guidance_delay_s": 25.8046459259931, "first_observation_id": "V889R04-20261205T015356Z_r01_cavebots:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R04-20261205T015356Z_r01_off_line": {"actionable_guidance_delay_s": 19.00092191901058, "first_observation_id": "V889R04-20261205T015356Z_r01_off_line:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `737021b98e6847bf863b060a3bb9345f` at `Nones`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_blarglike/trace.jsonl` event `d37fe7a4a421450d861a37b05a2bb81c` at `Nones`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_cavebots/trace.jsonl` event `5024a012e20249a8884b09cf873f9b1b` at `Nones`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_off_line/trace.jsonl` event `52602386bf394b5399f2e5c76cacac80` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 4929, "association_rate": 0.0, "associations": [{"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "543c267998904a90bf1d25241020d77b", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "662b36c4582f4a1281f10f73cedf394d", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "723fe53c7d34458c95affa7fe201c39c", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "4ac28e37c9c24375b3d4a2c8930d338f", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "04d3941266d0489cb4b1819c57b446e9", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "f415e502a86348a2bb2dd89787d715f9", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "35a33101661143b0bd9ef979556e15c7", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "f76fd3a956db4c04bf078cc2f6282302", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "9c0aa545c7154407860577c473607b0b", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "5726579ba2b04176b1b9ed6816742d7c", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "ba191e31c0b54d42943647f30541c895", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "947fedb04460464eb2b29934c88c0699", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "949859175cc84fe4aeca2c2b701b3a53", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "d63b62ced74d42a199b8af1fe06a41c9", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "06665357bbf147a8baec9be889a2c06b", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "4eacfe79b7c844c58b0472e177b7aec9", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "9be4b9bd06b248da9f2d4a195c7e96f4", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "057ed727f7ea4c6abbd3fed1b4c4429f", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "29c7b4b917b344579529d3eee0b1d611", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "87608483eab443ba94aa9959c532feb0", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "855dae6e35214d86994b1e0577d28ca4", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "7bf5a2caff2d4d268ada774fbdcb872d", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "081491130b914828b5f773ec6030e4c8", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "fc45874e8d8342dba3f4646488855983", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "aaf05159e8aa4b9b9d076fe7fe00c251", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "2cd954d336914ba5ab593621259ea60c", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "98ba36aac10a4b86be5c2979bfb5d331", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "8e09e4efea994865804c3b9c3cd25144", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "de73b0c5fb194e289ee52ce1a9fa6973", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "1a95f7c7a57148d69dda13c7c6ab8fc3", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "4dc4ed7cb9de4201adb76bd1b21c6427", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}, {"episode_id": "V889R04-20261205T015356Z_r01_asteroid_capitalist", "guidance_event_id": "0594946145f94d728ef501549048954c", "guidance_request_id": "a2beef5cc06a4654a11dc7dc14ebb783", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `543c267998904a90bf1d25241020d77b` at `66.40149677998852s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `662b36c4582f4a1281f10f73cedf394d` at `66.60065499099437s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `723fe53c7d34458c95affa7fe201c39c` at `66.80040474398993s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `4ac28e37c9c24375b3d4a2c8930d338f` at `67.00223470694618s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `04d3941266d0489cb4b1819c57b446e9` at `67.20173418900231s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `f415e502a86348a2bb2dd89787d715f9` at `67.40219833498122s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `35a33101661143b0bd9ef979556e15c7` at `67.60112249595113s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `f76fd3a956db4c04bf078cc2f6282302` at `67.800759265956s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `9c0aa545c7154407860577c473607b0b` at `68.00134869699832s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `5726579ba2b04176b1b9ed6816742d7c` at `68.20120420894818s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `ba191e31c0b54d42943647f30541c895` at `68.40110455499962s`.
Evidence: `episodes/V889R04-20261205T015356Z_r01_asteroid_capitalist/trace.jsonl` event `947fedb04460464eb2b29934c88c0699` at `68.60054097895045s`.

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
Value: `{"context_reuses": 0, "events": 4555, "malformed": 0, "scene_transitions": 3, "trial_events": 4552}`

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
| F6-03 | Macro timing and execution horizon | Partial | F6-03 | PASS |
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
| M-02 | Response contract and schema validity | Partial | R-06 | WARNING |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Partial | R-06 | WARNING |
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


