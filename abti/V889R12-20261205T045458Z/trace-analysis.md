# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E12", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889R12-20261205T045458Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.07538196958505819, "errors": [], "expected_aggregate": 0.07538196958505819, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E11"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 65635, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 37294882, "dropped": 0, "dropped_essential": 0, "events": 17022, "flush_complete": true, "flush_duration_s": 7.423001807183027e-05, "instrumentation_overhead_s": 1.0746000247308984, "producer_overhead_s": 0.034557901322841644, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 140, "saturation": 0, "serialization_s": 0.5771055499790236, "total_instrumentation_overhead_s": 1.10915792605374, "trace_bytes": 37294882, "write_errors": 0, "writer_busy_s": 2.801152969477698, "writer_terminated": true, "written": 17022}, {"bytes_written": 30272124, "dropped": 0, "dropped_essential": 0, "events": 16401, "flush_complete": true, "flush_duration_s": 7.313798414543271e-05, "instrumentation_overhead_s": 0.8100293426541612, "producer_overhead_s": 0.03431816853117198, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 55, "saturation": 0, "serialization_s": 0.5084781586192548, "total_instrumentation_overhead_s": 0.8443475111853331, "trace_bytes": 30272124, "write_errors": 0, "writer_busy_s": 1.4267453879583627, "writer_terminated": true, "written": 16401}, {"bytes_written": 35941638, "dropped": 0, "dropped_essential": 0, "events": 16453, "flush_complete": true, "flush_duration_s": 6.972096161916852e-05, "instrumentation_overhead_s": 1.0255754134850577, "producer_overhead_s": 0.03388982458272949, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 182, "saturation": 0, "serialization_s": 0.5911327752401121, "total_instrumentation_overhead_s": 1.0594652380677871, "trace_bytes": 35941638, "write_errors": 0, "writer_busy_s": 2.689623648126144, "writer_terminated": true, "written": 16453}, {"bytes_written": 33490704, "dropped": 0, "dropped_essential": 0, "events": 15755, "flush_complete": true, "flush_duration_s": 7.221498526632786e-05, "instrumentation_overhead_s": 0.7753448747098446, "producer_overhead_s": 0.024630923056975007, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 229, "saturation": 0, "serialization_s": 0.40144566918024793, "total_instrumentation_overhead_s": 0.7999757977668196, "trace_bytes": 33490704, "write_errors": 0, "writer_busy_s": 1.0470334473648109, "writer_terminated": true, "written": 15755}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.05732133072048032, "p95_s": 0.105965, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.008357781687791862, "p95_s": 0.017844, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3660, "mean_s": 0.2707244867560246, "p95_s": 0.31815171538619325, "threshold_s": 2.0}`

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
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `335cea93fa4b4dfeb073f439df55ec3f` at `300.68416998599423s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_cavebots/trace.jsonl` event `79efafb85ffd4d2aa10251a47e92669c` at `301.6001396399806s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_cavebots/trace.jsonl` event `00ed680c4e2c49f49db3e815c4bd15bc` at `301.6009639609838s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_off_line/trace.jsonl` event `2367db0866df487ea551104275d1443b` at `300.37693054805277s`.

### T-04 — Tactical recommendation age and processing stages: FAIL
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.310896 s; successful requests 5996/5996; stage samples 30256.
Value: `{"recommendation_age_s": {"count": 5991, "max": 0.400129, "mean": 0.260883, "median": 0.252671, "p95": 0.310896, "p99": 0.319737}, "stage_latency_s": {"arbitration_to_dispatch_s": {"count": 281, "max": 0.394902, "mean": 0.202811, "median": 0.20088, "p95": 0.217298, "p99": 0.223019}, "capture_to_arbitration_s": {"count": 5991, "max": 0.400129, "mean": 0.260883, "median": 0.252671, "p95": 0.310896, "p99": 0.319737}, "capture_to_completion_s": {"count": 5996, "max": 0.238487, "mean": 0.122167, "median": 0.118182, "p95": 0.181244, "p99": 0.195207}, "inference_s": {"count": 5996, "max": 0.099652, "mean": 0.043993, "median": 0.042223, "p95": 0.056034, "p99": 0.058742}, "preprocessing_s": {"count": 5996, "max": 0.066382, "mean": 0.012279, "median": 0.012735, "p95": 0.018457, "p99": 0.020234}, "queue_wait_s": {"count": 5996, "max": 0.045304, "mean": 0.001872, "median": 0.00165, "p95": 0.00381, "p99": 0.00559}}, "submitted": 5996, "successful": 5996}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {"no_useful_intervention": 4421}, "changed_cpu_decision": 269, "cpu_agreement": 91, "dispatched": 281, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 5989, "selected": 345, "visual_view_counts": {"overview": 5996}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "f83bd2f3b3dc4e85b5ea387cd2f4ac71"}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "6ce2fe8c4dfe488c97a1d48b8e13005f"}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "e46c811d498446ae9562b55f6074ab6c"}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "e933dc05a5264505a086e6758ebd1a3f"}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "24001364ad9a479581955d7f8d1af78a"}, {"episode_id": "V889R12-20261205T045458Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "12f1b4d94f8545e488eb07a2e3db2618"}, {"episode_id": "V889R12-20261205T045458Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "b8959ed942684ca89641a74a1a88973d"}, {"episode_id": "V889R12-20261205T045458Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "e307aedbb67345abb7fecd964a7f832e"}, {"episode_id": "V889R12-20261205T045458Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "ad7de8a1ac654814a9b94500715b7ec1"}, {"episode_id": "V889R12-20261205T045458Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "8e6a7e8f5d714bb889f44e9d15701a46"}, {"episode_id": "V889R12-20261205T045458Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "7605a9d4708241bd8013188f142230be"}, {"episode_id": "V889R12-20261205T045458Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "edd1489b9458441b932e8bdc8e5a7f14"}, {"episode_id": "V889R12-20261205T045458Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "c1e911f2741e40fe854d6fc17823dbef"}, {"episode_id": "V889R12-20261205T045458Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "6036edce019e45608edc30a4285771ca"}, {"episode_id": "V889R12-20261205T045458Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "e4e69be27fa142548be1dfd482f27203"}, {"episode_id": "V889R12-20261205T045458Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "9ca4af0d823440eb8400d1ed692ebf5e"}, {"episode_id": "V889R12-20261205T045458Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "7375f2c3f1a548889c59d0c1801d0461"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "f44d4216a36948dea6e74910c6f3939d"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "eb780671fd1b43f8a4634d68c27a51ec"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ab7dd1f5539d4b51b2ed21267e9caf4c"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "bd31c1eb3c4d40f2a7f3e873fc1898fb"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "08c723db1c714674931494942238356f"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "4b786272eb9e46c19ca15183a06aa73b"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "7096edf69f434837ade4932977a9deec"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "7101307df7c042c6b0b313ee37ed9ebc"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "caabec9380bd4e13b5ea8642d05f4bbe"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "99f0c2ebf8b449f9a0531f64f69fc1d4"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "a872c9bf11d04d18a490d200831ec082"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "e03f2510e21e4861bbafb52ab1e560f0"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "81343d13643343f2a2634900221443cd"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b44b921d963143abadde038281b814f8"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "17cf673ab7f146628f8198a48ec37cf8"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "108d6689fd8544ed98aaa24e668c0c37"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "bde03c378fac4696908a29ed80ee9e6b"}, {"episode_id": "V889R12-20261205T045458Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "f630760053774a6c9e01093bd7b994e9"}], "proposals": 83, "requests": 91, "responses": 91, "unmatched": 35}`
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `c8b28beac3c6465ab657bd14e9c9c12b` at `300.68465798400575s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `01ce06fd794b4075978c37168e04d6a4` at `300.6847245389945s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `2779f9d5b7b74066be5dbad6ba02b8d8` at `300.6847664079978s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `c4d8a3e384294d5e9ae80a9b88533823` at `300.68483111896785s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `5639933c639b471c88bafb73a7dfa246` at `300.6848764549941s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_blarglike/trace.jsonl` event `71ae91a8e2804d53aa353c0055534be6` at `300.5233255990315s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_blarglike/trace.jsonl` event `60bb9b75c259455a82f32faa9f80ddc4` at `300.5233878060244s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_blarglike/trace.jsonl` event `badf68f740304dc18ab97f5720d12612` at `300.52348220400745s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_blarglike/trace.jsonl` event `102f8ad1e6f64592b9e380992aa9d903` at `300.5234946370474s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_blarglike/trace.jsonl` event `8eebf80ff6f74f04be1b69e8c47ed5bf` at `300.5235523559968s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_blarglike/trace.jsonl` event `bafd8e3435024a84bc1eca6178c823b1` at `300.52359886304475s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_blarglike/trace.jsonl` event `6f48efd20d91459092d58702bf39389b` at `300.523609914002s`.

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 19.2, "end_s": 208.4009, "first_observation_id": "V889R12-20261205T045458Z_r01_blarglike:945", "game_id": "blarglike", "last_observation_id": "V889R12-20261205T045458Z_r01_blarglike:1040", "lifecycle_owned": false, "preceding_execution_id": "520d5ba086734231a6025ec73669e4c5:a43af877", "start_s": 189.2005}, {"duration_s": 19.601, "end_s": 146.6017, "first_observation_id": "V889R12-20261205T045458Z_r01_off_line:634", "game_id": "off_line", "last_observation_id": "V889R12-20261205T045458Z_r01_off_line:731", "lifecycle_owned": false, "preceding_execution_id": "44fe8c363dfc44c38af3a78d28a9e598:668f02da", "start_s": 127.0004}]`
Evidence: `episodes/V889R12-20261205T045458Z_r01_blarglike/trace.jsonl` event `e2a5318ce8324021884d6b462583990e` at `189.2005s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_off_line/trace.jsonl` event `8cd78dc061794b979dc50465520275d4` at `127.0004s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 464, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1497, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 522, "effective_actions": 464, "physical_inputs": 1406, "selected_decisions": 1497}, "blarglike": {"completed_actions": 594, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1490, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 595, "effective_actions": 594, "physical_inputs": 1191, "selected_decisions": 1490}, "cavebots": {"completed_actions": 380, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1497, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 527, "effective_actions": 380, "physical_inputs": 1505, "selected_decisions": 1497}, "off_line": {"completed_actions": 293, "completed_without_physical_dispatch": 1, "cpu_opportunities": 1472, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 292, "effective_actions": 293, "physical_inputs": 1460, "selected_decisions": 1472}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5271783665665118, "execution_states": {"cancelled": 1930, "completed": 1731}, "terminal_executions": 3661}`
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `ff74539361cb4f15befb526668101380` at `1.6920645629870705s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `db80d7aa32e94111befccacbbe2eb0b7` at `1.7016789079643786s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `a559ab9ad06b40e697e991031d747ade` at `2.091423239966389s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `af205dc86fdd423bafd83c612a4b49db` at `2.1034989939653315s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `2cded6939fe34165b316c28c6f24c39e` at `2.489706225984264s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `0cda48ab913549878bda804e437aa644` at `3.8855827799998224s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `e8dbab0c9e804d8aaf1055fd9e800369` at `5.090000815980602s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `a6735ee827884f31bb41ea7c8fcc0b14` at `6.492892779991962s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `c23abeb291c64c1089ce5c2344f6070f` at `6.504785850003827s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `b1592c43469e4c9e917c29e101740207` at `6.889726530993357s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `7bad5dd61bb64456b3013fba8dbb348e` at `8.287951670994516s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `4a9fcb233b7f49cdaf980d98e1f0f64e` at `8.487878379994072s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 60 of 60 eligible samples. 0 violated the rule.
Value: `{"eligible": 60, "verified": 60}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 12 of 12 eligible samples. 0 violated the rule.
Value: `{"eligible": 12, "verified": 12}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1153 of 1153 eligible samples. 0 violated the rule.
Value: `{"eligible": 1153, "verified": 1153}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 31}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 87, "games": {"asteroid_capitalist": {"count": 23, "median_s": 12.411235, "p95_s": 17.799873}, "blarglike": {"count": 12, "median_s": 24.444902499999998, "p95_s": 38.127801}, "cavebots": {"count": 24, "median_s": 7.5398265, "p95_s": 20.635797}, "off_line": {"count": 28, "median_s": 6.582148, "p95_s": 19.148416}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5480, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889R12-20261205T045458Z_r01_asteroid_capitalist": 18.87546571996063, "V889R12-20261205T045458Z_r01_blarglike": 37.70743875502376, "V889R12-20261205T045458Z_r01_cavebots": 19.196986066992395, "V889R12-20261205T045458Z_r01_off_line": 38.57467410701793}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.60020000000003, "observed_s": 299.60020000000003}, "blarglike": {"fraction": 0.995325770810567, "lifecycle_s": 299.60020000000003, "observed_s": 298.19980000000004}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.60110000000003, "observed_s": 299.60110000000003}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.59999999999997, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 265.999/299.600s=0.888 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60020000000003, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60020000000003, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60110000000003, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.8878481308411216, "lifecycle_s": 299.59999999999997, "observed_s": 265.9993, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889R12-20261205T045458Z_r01_asteroid_capitalist": 18.87546571996063, "V889R12-20261205T045458Z_r01_blarglike": 37.70743875502376, "V889R12-20261205T045458Z_r01_cavebots": 19.196986066992395, "V889R12-20261205T045458Z_r01_off_line": 38.57467410701793}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889R12-20261205T045458Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 18.000653691007756, "first_observation_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.014840862015262246, "provisional_before_first_decision": true, "validated_objective_delay_s": 18.000426212965976}, "V889R12-20261205T045458Z_r01_blarglike": {"actionable_guidance_delay_s": 37.00238346197875, "first_observation_id": "V889R12-20261205T045458Z_r01_blarglike:0", "objective_request_delay_s": 10.20863675896544, "provisional_before_first_decision": true, "validated_objective_delay_s": 37.00214035494719}, "V889R12-20261205T045458Z_r01_cavebots": {"actionable_guidance_delay_s": 17.40082167100627, "first_observation_id": "V889R12-20261205T045458Z_r01_cavebots:0", "objective_request_delay_s": 0.01270803197985515, "provisional_before_first_decision": true, "validated_objective_delay_s": 17.400621233973652}, "V889R12-20261205T045458Z_r01_off_line": {"actionable_guidance_delay_s": 38.000903803971596, "first_observation_id": "V889R12-20261205T045458Z_r01_off_line:0", "objective_request_delay_s": 14.403948111983482, "provisional_before_first_decision": true, "validated_objective_delay_s": 38.00064201198984}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `00a59d8ce2924c2c8490df58488dd391` at `Nones`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_blarglike/trace.jsonl` event `de15ccca2bfd4fa89cf9d98aeb792c43` at `Nones`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_cavebots/trace.jsonl` event `2a93494199144b938f7d5988cab619b9` at `Nones`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_off_line/trace.jsonl` event `9244ddec9083432c84bcce86e8d03a0d` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 3437, "association_rate": 0.0, "associations": [{"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "105101d71582447c96c98f4cef996ecc", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "c0941b76217744ff94f2113186f34a79", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "37394b6becd44e9e97014d6dc47222c2", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "9698d595c9c74de08b9707201aa15693", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "9014f098c5bc4cfdb9d2dc47664fdc22", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "4f841c0a247745d18cff2d0a59179149", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "c3bc128b7bad472096bc4a132033fa3f", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "3cd44ef02eca43bb850eec00f93c8240", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "e631f43515394b05845b3be49a52756d", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "3b99906086644d47866572583ae9f9d6", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "6946e1aa2f154240ab37b0fce33cc442", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "783d5e9f5604488caf0786fa1e41f190", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "5b07c7ca773549a09a8fa1156ed4a9f2", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "38f569298372406c8536ad7a32f5557d", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "51c76e7323094680b8831389cc31a0ec", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "4bf3681fdd8945a6a8ab8a58f484fa4a", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "cfb8f5f9291545aa9d12164cfbbc1814", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "f3ffe06ca1054c3199cef82017fcbf1d", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "f1079f1c35964badbbee691e1b8ebef0", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "f4b8a9a5f80d4e2b92cf636c306883c4", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "cc706f096a434151829bcd3ab8b23aad", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "8cb5d8a5c5a24203ab77d6e1dba46e67", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "d383df875315453499ad70d8b3c1c889", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "b49907adb5f749c39e59d20b7451b244", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "5db96ec2ede1471fa3543dd972323dcf", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "691d3310a0dc40abbbe5333989b3e522", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "ffff9696a55441ca943b3f5c922eaca3", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "4057a7ee78014dea90a74040d7af00aa", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "6c40ce29b58e41cca4a908e54b432c68", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "bf6ce394ef6e428bb7cac1f982598cb1", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "81f98bf35bae4b3aa20da37d33770a4e", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}, {"episode_id": "V889R12-20261205T045458Z_r01_asteroid_capitalist", "guidance_event_id": "942bfa8988f143239084469955848af3", "guidance_request_id": "3dc2abe1188e4c16bec97e3b3bb737bc", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `105101d71582447c96c98f4cef996ecc` at `18.201145672006533s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `c0941b76217744ff94f2113186f34a79` at `18.4007054209942s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `37394b6becd44e9e97014d6dc47222c2` at `18.601605279021896s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `9698d595c9c74de08b9707201aa15693` at `18.80134591803653s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `9014f098c5bc4cfdb9d2dc47664fdc22` at `19.001510875008535s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `4f841c0a247745d18cff2d0a59179149` at `19.202110139012802s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `c3bc128b7bad472096bc4a132033fa3f` at `19.401111768034752s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `3cd44ef02eca43bb850eec00f93c8240` at `19.600701463001315s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `e631f43515394b05845b3be49a52756d` at `19.800898841000162s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `3b99906086644d47866572583ae9f9d6` at `20.00205182604259s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `6946e1aa2f154240ab37b0fce33cc442` at `20.200781252991874s`.
Evidence: `episodes/V889R12-20261205T045458Z_r01_asteroid_capitalist/trace.jsonl` event `783d5e9f5604488caf0786fa1e41f190` at `20.40122064598836s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 21/21.
Value: `{"discovery_events": 21, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 116}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 116}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 116, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 253}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 116, "score_samples": 1192}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 1053, "events": 5934, "malformed": 0, "scene_transitions": 0, "trial_events": 4881}`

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


