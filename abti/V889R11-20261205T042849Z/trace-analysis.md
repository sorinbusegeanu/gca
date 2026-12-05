# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E11", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889R11-20261205T042849Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.07159077862617357, "errors": [], "expected_aggregate": 0.07159077862617357, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E10"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 47171, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 24330377, "dropped": 0, "dropped_essential": 0, "events": 12475, "flush_complete": true, "flush_duration_s": 6.364996079355478e-05, "instrumentation_overhead_s": 0.5536294647026807, "producer_overhead_s": 0.037025393918156624, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 172, "saturation": 0, "serialization_s": 0.3657351918518543, "total_instrumentation_overhead_s": 0.5906548586208373, "trace_bytes": 24330377, "write_errors": 0, "writer_busy_s": 1.1606359088909812, "writer_terminated": true, "written": 12475}, {"bytes_written": 21758244, "dropped": 0, "dropped_essential": 0, "events": 11958, "flush_complete": true, "flush_duration_s": 9.052001405507326e-05, "instrumentation_overhead_s": 0.484554658876732, "producer_overhead_s": 0.033793545968364924, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 102, "saturation": 0, "serialization_s": 0.3417604429414496, "total_instrumentation_overhead_s": 0.5183482048450969, "trace_bytes": 21758244, "write_errors": 0, "writer_busy_s": 0.9187222032924183, "writer_terminated": true, "written": 11958}, {"bytes_written": 22903914, "dropped": 0, "dropped_essential": 0, "events": 12365, "flush_complete": true, "flush_duration_s": 7.587304571643472e-05, "instrumentation_overhead_s": 0.537263072154019, "producer_overhead_s": 0.03328831784892827, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 224, "saturation": 0, "serialization_s": 0.3655234389589168, "total_instrumentation_overhead_s": 0.5705513900029473, "trace_bytes": 22903914, "write_errors": 0, "writer_busy_s": 1.1110520685324445, "writer_terminated": true, "written": 12365}, {"bytes_written": 19572252, "dropped": 0, "dropped_essential": 0, "events": 10369, "flush_complete": true, "flush_duration_s": 6.410101195797324e-05, "instrumentation_overhead_s": 0.39506007032468915, "producer_overhead_s": 0.024221365514677018, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 232, "saturation": 0, "serialization_s": 0.2381257644155994, "total_instrumentation_overhead_s": 0.41928143583936617, "trace_bytes": 19572252, "write_errors": 0, "writer_busy_s": 0.4995613594073802, "writer_terminated": true, "written": 10369}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.05157559072715144, "p95_s": 0.101876, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.007782414609739827, "p95_s": 0.017145, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4274, "mean_s": 0.26746788456752524, "p95_s": 0.31461224670056254, "threshold_s": 2.0}`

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
Observed: 4 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 4, "post_episode_parse_failures": 4}`
Evidence: `episodes/V889R11-20261205T042849Z_r01_off_line/trace.jsonl` event `7813c7dd4a634444a573d480c4119d6b` at `300.36629177001305s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_off_line/trace.jsonl` event `243962505114447eb867ac69ae2ecb9a` at `300.36654681002256s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_off_line/trace.jsonl` event `fbcea33feab043bf867c28c0c88868b5` at `300.36751190398354s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_off_line/trace.jsonl` event `ec83f435cd1a4979b9d74528de2f1545` at `300.36774196702754s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "371fd60e2b7241bc86d05dc30ce82be5"}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "6e4a53109c284569ae8ce633df994544"}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "6a915fa4f6d1447da6c2ea13a81ca8a3"}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "9dcae66eef454b16a8906f32140d3a23"}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "eeff605167a240f18027fc0dc7e16103"}, {"episode_id": "V889R11-20261205T042849Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "4ad53401b44e4c779a57105d2f57e025"}, {"episode_id": "V889R11-20261205T042849Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "a6ac2fc7490640fd9547db5f09d74a5e"}, {"episode_id": "V889R11-20261205T042849Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "05d47495a3404d6d8864f25912bd62b0"}, {"episode_id": "V889R11-20261205T042849Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "4f6b65d5cb2f4ed7bd8da515675fc478"}, {"episode_id": "V889R11-20261205T042849Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "6eb730f5091c497b9c522c2df88450b4"}, {"episode_id": "V889R11-20261205T042849Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "5fb489179624427ab7b8e77070930164"}, {"episode_id": "V889R11-20261205T042849Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "5e863ad18d874039b3c5388e1bb31851"}, {"episode_id": "V889R11-20261205T042849Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "7968b4737d9941c4a62ce51ada118db4"}, {"episode_id": "V889R11-20261205T042849Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "82af33d3e44a4a1f8eba617dee67d700"}, {"episode_id": "V889R11-20261205T042849Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "fc7a04a6d29c4c57994258b3c88e9fa6"}, {"episode_id": "V889R11-20261205T042849Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "dadaf3bc1a78498a80933afc4dd0975d"}, {"episode_id": "V889R11-20261205T042849Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "e9c91b647dd64ffdba3a8624fd1b08b3"}, {"episode_id": "V889R11-20261205T042849Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "60ddd76821de46bf966c477bb784fb6c"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "3502aafaf45148649c07c8cd913e21a1"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "492f5fabcd8a4d0096bf57522d642c12"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "c72ae58d55964a2291bb58b3cf4ed04f"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "76113ca7fea04d76a922922e037bb5b0"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "7777025800d441e788745556a393576e"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "5d367deb4a5042d5817d28fb0a55e46e"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "458d6e21997642979e342c69b84c02b0"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "700a0c11228e41a8ad00f43655e29a6f"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "30af5c35c2a9447b9dd5886b2374571b"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "720d3c1ad92148a288214058e242d129"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "80e7f3a40ba24c00acfb0c39157660d3"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "09477bfdeab4480fa34fe82b03566d0c"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "1d042a1fff8f4570b9e7dcc7f0740b53"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "98edbaca7db24c89bb0958a8ec7e24b6"}, {"episode_id": "V889R11-20261205T042849Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "07b7ddb1046b4f2a9e32a538459cc31a"}], "proposals": 90, "requests": 97, "responses": 97, "unmatched": 33}`
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `d5e636e4c57f4fd1a7d9e7cdb1f2e044` at `300.754405353975s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `14a6c17c0dc64de2be4c8134638a6108` at `300.7544676809921s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `d42fb62d99f240858f10dfb3d08e4a14` at `300.7545142279705s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `62adf83cdadb4c419e57a2f1bdf52f1d` at `300.75458479096415s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `dc854a130235451a8011e203f020dd4a` at `300.7546553039574s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_blarglike/trace.jsonl` event `fd5e8114c63640f7bfa5c3f6df6f38cb` at `300.51092023804085s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_blarglike/trace.jsonl` event `e12f420d8140462abc76226f2f9cc6e1` at `300.51096415001666s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_blarglike/trace.jsonl` event `0280c9bc31974c339de2ce12e3f2fffe` at `300.5110107080545s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_blarglike/trace.jsonl` event `4b01c79f58a24078bfd610e3c1c1218a` at `300.5110590090044s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_blarglike/trace.jsonl` event `21bf4590abce4cbcb4318da1936e6d82` at `300.51110966404667s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_blarglike/trace.jsonl` event `59d698d3e1db4adc8c9c70689fb7adc0` at `300.51112037402345s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_blarglike/trace.jsonl` event `5fcc8c283bf0455b878051756ce4eef0` at `300.51118535600835s`.

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 19.399, "end_s": 261.4008, "first_observation_id": "V889R11-20261205T042849Z_r01_blarglike:1209", "game_id": "blarglike", "last_observation_id": "V889R11-20261205T042849Z_r01_blarglike:1305", "lifecycle_owned": false, "preceding_execution_id": "f2b85bacec7d4564aeb891d7b506db55:46a8d3f2", "start_s": 242.0019}, {"duration_s": 18.798, "end_s": 70.6004, "first_observation_id": "V889R11-20261205T042849Z_r01_cavebots:258", "game_id": "cavebots", "last_observation_id": "V889R11-20261205T042849Z_r01_cavebots:351", "lifecycle_owned": false, "preceding_execution_id": "7a1fe6243c574b709fcadd6a215b2ac1", "start_s": 51.802}]`
Evidence: `episodes/V889R11-20261205T042849Z_r01_blarglike/trace.jsonl` event `8fbdb5df91a84b448896f94d5a70820e` at `242.0019s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_cavebots/trace.jsonl` event `2f2ea5e8449044a6856179869c5a568b` at `51.802s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 626, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 689, "effective_actions": 626, "physical_inputs": 1546, "selected_decisions": 1495}, "blarglike": {"completed_actions": 616, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1489, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 617, "effective_actions": 616, "physical_inputs": 1235, "selected_decisions": 1489}, "cavebots": {"completed_actions": 425, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1494, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 550, "effective_actions": 425, "physical_inputs": 1266, "selected_decisions": 1494}, "off_line": {"completed_actions": 314, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1472, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 314, "effective_actions": 314, "physical_inputs": 1441, "selected_decisions": 1472}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5364997660271409, "execution_states": {"cancelled": 2293, "completed": 1981}, "terminal_executions": 4274}`
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `4b76b3ef6d98453e9e5fbdd719ca2191` at `2.145636098983232s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `b5eb9281780a442d9de9916ffec9217e` at `2.154780932003632s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `259d08128df043dd866f5ddfb7a301f4` at `2.541139776003547s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `67d9fa1e06b94e79974699904940e1a6` at `2.5525449590058997s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `513b1ae6bbf24e4f8c9972a6d98fc18c` at `2.9610309450072236s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `3499173997974742886e37dad4f8d05e` at `2.9739629089599475s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `545fce2604e0465990c5c17c2a2d35f1` at `3.360789021011442s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `9076910182e34a78805c9f3b6bf9d376` at `3.3724373009754345s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `9565dcd4fef84f8bbc5faef42014fc2d` at `3.7454431889927946s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `94805158f9c142deaffe3a0c340ade35` at `3.7562183479894884s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `fedac6b173df423eb4beb3afc8023197` at `4.147978477005381s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `d2a852ea9cd74dd78fe9912421f07223` at `4.160537589981686s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 72 of 72 eligible samples. 0 violated the rule.
Value: `{"eligible": 72, "verified": 72}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 16 of 16 eligible samples. 0 violated the rule.
Value: `{"eligible": 16, "verified": 16}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1559 of 1559 eligible samples. 0 violated the rule.
Value: `{"eligible": 1559, "verified": 1559}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 43}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 94, "games": {"asteroid_capitalist": {"count": 25, "median_s": 9.731981, "p95_s": 17.063394}, "blarglike": {"count": 13, "median_s": 21.203123, "p95_s": 38.322187}, "cavebots": {"count": 27, "median_s": 7.44485, "p95_s": 12.674216}, "off_line": {"count": 29, "median_s": 6.751399, "p95_s": 17.407947}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5596, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889R11-20261205T042849Z_r01_asteroid_capitalist": 20.940366756985895, "V889R11-20261205T042849Z_r01_blarglike": 32.29315417603357, "V889R11-20261205T042849Z_r01_cavebots": 25.970860228990205, "V889R11-20261205T042849Z_r01_off_line": 36.1646446880186}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.599s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.59989999999993, "observed_s": 299.59989999999993}, "blarglike": {"fraction": 0.9953270950051653, "lifecycle_s": 299.5995, "observed_s": 298.1995}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.5992, "observed_s": 299.5992}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.60069999999996, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.401/299.601s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.59989999999993, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5995, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5992, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859813411650907, "lifecycle_s": 299.60069999999996, "observed_s": 295.4007, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889R11-20261205T042849Z_r01_asteroid_capitalist": 20.940366756985895, "V889R11-20261205T042849Z_r01_blarglike": 32.29315417603357, "V889R11-20261205T042849Z_r01_cavebots": 25.970860228990205, "V889R11-20261205T042849Z_r01_off_line": 36.1646446880186}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889R11-20261205T042849Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 20.001599384995643, "first_observation_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.013744991971179843, "provisional_before_first_decision": true, "validated_objective_delay_s": 20.00134999601869}, "V889R11-20261205T042849Z_r01_blarglike": {"actionable_guidance_delay_s": 31.60115003399551, "first_observation_id": "V889R11-20261205T042849Z_r01_blarglike:0", "objective_request_delay_s": 10.209212697984185, "provisional_before_first_decision": true, "validated_objective_delay_s": 31.60090952302562}, "V889R11-20261205T042849Z_r01_cavebots": {"actionable_guidance_delay_s": 24.199870819982607, "first_observation_id": "V889R11-20261205T042849Z_r01_cavebots:0", "objective_request_delay_s": 0.010742707003373653, "provisional_before_first_decision": true, "validated_objective_delay_s": 24.199657919001766}, "V889R11-20261205T042849Z_r01_off_line": {"actionable_guidance_delay_s": 35.60169566300465, "first_observation_id": "V889R11-20261205T042849Z_r01_off_line:0", "objective_request_delay_s": 14.604938846023288, "provisional_before_first_decision": true, "validated_objective_delay_s": 35.60149114904925}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `a8d156082083484aa39cc17b4a7fa2a3` at `Nones`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_blarglike/trace.jsonl` event `813b39f7f1b0499d9b9cd948dff2dfc9` at `Nones`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_cavebots/trace.jsonl` event `5abd0482cb8e43d490ba17e213362041` at `Nones`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_off_line/trace.jsonl` event `3f0a9240844045b8ace80bfbfa4cfc5b` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 3871, "association_rate": 0.0, "associations": [{"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "f3602a2df64141fa813ad1aa09a07c00", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "55547d9fd8214a40be53b9ed45f8fc63", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "52f7c30009a24c799ffcb870635ebf08", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "5397309373524bb6849113c5c3c01533", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "f19fbdaa9cf94aa88aafc55dbfa4677e", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "8082265053af4e34a369c66c3912ae86", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "30bd84f394a24ed3854ee3a953461473", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "f5f652a867224d5ab5f6eefd0942a01b", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "6378ff24964b44c4a85ab195de73e304", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "97c263fb6b334b078de2c7a1940452d5", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "44dfa5cbc7644a4993c960c8324f6f5e", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "0eb7f6e876594fe784477302931fe4c1", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "ac5024a981144e7c805cdad2d63b91a8", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "e5b236f67e144b4b8ddeac644b101ae3", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "a673049cad17436b84f8cd5dc9c19932", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "1a1edf018dbb4cfaa4be35606f217e0b", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "74b0a7467c1b440dbe6f5f3d0e599ec1", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "b78372ac475e413aa82c84a77ec3fe6d", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "0743f2c913db46488a8349d8384a8a2f", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "fe0b25f723384bdf8c3855af9def3035", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "d2dd3171ec1a40ebabe6b91db7ffb247", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "23c15e6fd0b64d81a3ccdf03289313a8", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "c00d53018f244731bed9d2c2c1fd51c2", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "8ff9e664a5d74cf58f2ee4d957f1af31", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "77c2c713d3134336bdafea637bbf0962", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "f59e23ac37d04b34a4772508defa328b", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "c9c4a9a31da44df6992cebdcec4281c0", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "ae9514e9c24f4165ad9fa6ac040e9503", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "dfbc0f8985bb47339d92bef2e8e0da1f", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "3f9cf3618d8043d0996704e7bcdc4be6", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "b1d570dbd49f4c368414bdf4b9f494c3", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}, {"episode_id": "V889R11-20261205T042849Z_r01_asteroid_capitalist", "guidance_event_id": "5b9950e3918a4214bcf20c1148296216", "guidance_request_id": "c86a6c19f6924e42a8786ce8a1f07496", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `f3602a2df64141fa813ad1aa09a07c00` at `44.60205178899923s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `55547d9fd8214a40be53b9ed45f8fc63` at `44.800889328005724s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `52f7c30009a24c799ffcb870635ebf08` at `45.00104680901859s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `5397309373524bb6849113c5c3c01533` at `45.20110924105393s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `f19fbdaa9cf94aa88aafc55dbfa4677e` at `45.40099357801955s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `8082265053af4e34a369c66c3912ae86` at `45.60140784201212s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `30bd84f394a24ed3854ee3a953461473` at `45.800974472018424s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `f5f652a867224d5ab5f6eefd0942a01b` at `46.00141213904135s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `6378ff24964b44c4a85ab195de73e304` at `46.20080546301324s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `97c263fb6b334b078de2c7a1940452d5` at `46.40123430400854s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `44dfa5cbc7644a4993c960c8324f6f5e` at `46.60117048904067s`.
Evidence: `episodes/V889R11-20261205T042849Z_r01_asteroid_capitalist/trace.jsonl` event `0eb7f6e876594fe784477302931fe4c1` at `46.800739974016324s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 18/18.
Value: `{"discovery_events": 18, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 18}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 1192}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 1121, "events": 6267, "malformed": 0, "scene_transitions": 1, "trial_events": 5145}`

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


