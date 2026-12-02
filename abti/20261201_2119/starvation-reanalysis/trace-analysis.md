# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V8.1", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.055141378574477165, "errors": [], "expected_aggregate": 0.055141378574477165}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.0"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V8.0-corrected"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 20149, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 5037, "instrumentation_overhead_s": 0.23775957935140468, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 21236242, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 5064, "instrumentation_overhead_s": 0.22988980133959558, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 27660399, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 4972, "instrumentation_overhead_s": 0.24175059637491358, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 30427639, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 5072, "instrumentation_overhead_s": 0.15979773826984456, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 24536862, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5948, "mean_s": 0.06697212827841291, "p95_s": 0.124933, "threshold_s": 0.5}`
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `f762be01df5e4c2686e071ca76d7b1d3` at `1.3057s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5948, "mean_s": 0.04522639004707465, "p95_s": 0.065968, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 32, "mean_s": 0.2172714068121877, "p95_s": 0.40056146399729187, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 48 decision boundaries were missed.
Value: `48`
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `e60aee2401a744f6baee5a791bd363fa` at `57.04280217499763s`.
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `0db474daee1345c897aad8bb61ea18df` at `77.20066933399357s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `15878c0e417e432a8502ddedf13a682b` at `1.400678648999019s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `60ada1b8955b468f8fdb7c1fec396d5f` at `23.80124081899703s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `f4e295cc531848019e0d480da37e5afc` at `24.801263379995362s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `a1ace3b683bd442589b6340cffff2cb2` at `26.001040540999384s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `abeb71c1d0104d1ab579c3860fb419fa` at `27.20096779499727s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `d971283c06654730868f8e1434aaadd1` at `28.001290160995268s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `ab052e173f924da8a163b44e077f4033` at `29.800476505995903s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `cca9b273796a4a389ca761a8936c502b` at `35.80065761199512s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `e4a7168404a044dd969a54e6c5ef96ba` at `46.60032038600184s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `dd2cefadc4fd4c3bb174ecc3389d5dae` at `54.00072390100104s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 8, "parse_failures": 0}`
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `edaa1d4dc4c94e1e8cc669973bce882a` at `300.5836673189988s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `3fc52a09d56349f09651a8823d2b911e` at `300.32447013300407s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `08b7591a9c2b49c2a03f1daf0caec33e` at `300.3245202770049s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `5a981cf512864303a4ef4be3653c6714` at `300.3245384309994s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `5e6b012f551c4721ae7dfde354ebb53b` at `300.3245577070047s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `365a143f7f4f4f03b60b87b261085fc3` at `300.3245766330001s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `45374739306e4387ae06432f1a8e11d5` at `300.3245957590043s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `190552ae57a743dfb16597f2d01b6601` at `300.3246524050046s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 42, "requests": 54, "responses": 54, "unmatched": 0}`

### R-08 — Input ownership and cleanup: INSUFFICIENT_EVIDENCE
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Input events exist, but explicit ownership/cleanup evidence is incomplete.
Value: `{"held_at_end": {}, "owner_conflicts": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 56.856, "end_s": 57.1122, "first_observation_id": "20261201_2119_r01_asteroid_capitalist:0", "game_id": "asteroid_capitalist", "last_observation_id": "20261201_2119_r01_asteroid_capitalist:282", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 0.2563}, {"duration_s": 61.401, "end_s": 118.8805, "first_observation_id": "20261201_2119_r01_asteroid_capitalist:285", "game_id": "asteroid_capitalist", "last_observation_id": "20261201_2119_r01_asteroid_capitalist:590", "lifecycle_owned": true, "preceding_execution_id": "934e342022754fbeaf97769001cca53c:593e31be", "start_s": 57.4794}, {"duration_s": 61.609, "end_s": 180.6749, "first_observation_id": "20261201_2119_r01_asteroid_capitalist:592", "game_id": "asteroid_capitalist", "last_observation_id": "20261201_2119_r01_asteroid_capitalist:899", "lifecycle_owned": true, "preceding_execution_id": "c87691dc57c04c4487318dd01eb21354:e861dc80", "start_s": 119.0656}, {"duration_s": 61.61, "end_s": 242.485, "first_observation_id": "20261201_2119_r01_asteroid_capitalist:901", "game_id": "asteroid_capitalist", "last_observation_id": "20261201_2119_r01_asteroid_capitalist:1208", "lifecycle_owned": true, "preceding_execution_id": "3e8764559dcc4f9489f30e6e8f7ef085:43ce63ad", "start_s": 180.8751}, {"duration_s": 57.226, "end_s": 299.8892, "first_observation_id": "20261201_2119_r01_asteroid_capitalist:1210", "game_id": "asteroid_capitalist", "last_observation_id": "20261201_2119_r01_asteroid_capitalist:1496", "lifecycle_owned": true, "preceding_execution_id": "e46135c91f9040bf8211c39ad7119324:b04b1619", "start_s": 242.6637}, {"duration_s": 9.0, "end_s": 12.4702, "first_observation_id": "20261201_2119_r01_blarglike:16", "game_id": "blarglike", "last_observation_id": "20261201_2119_r01_blarglike:60", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 3.4703}, {"duration_s": 283.198, "end_s": 299.8576, "first_observation_id": "20261201_2119_r01_blarglike:82", "game_id": "blarglike", "last_observation_id": "20261201_2119_r01_blarglike:1498", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 16.6597}, {"duration_s": 18.794, "end_s": 22.8573, "first_observation_id": "20261201_2119_r01_cavebots:14", "game_id": "cavebots", "last_observation_id": "20261201_2119_r01_cavebots:107", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 4.0628}, {"duration_s": 136.502, "end_s": 164.2485, "first_observation_id": "20261201_2119_r01_cavebots:128", "game_id": "cavebots", "last_observation_id": "20261201_2119_r01_cavebots:783", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 27.7462}, {"duration_s": 98.522, "end_s": 266.4496, "first_observation_id": "20261201_2119_r01_cavebots:800", "game_id": "cavebots", "last_observation_id": "20261201_2119_r01_cavebots:1286", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 167.9278}, {"duration_s": 30.184, "end_s": 299.9117, "first_observation_id": "20261201_2119_r01_cavebots:1303", "game_id": "cavebots", "last_observation_id": "20261201_2119_r01_cavebots:1452", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 269.7281}, {"duration_s": 134.413, "end_s": 137.6278, "first_observation_id": "20261201_2119_r01_off_line:15", "game_id": "off_line", "last_observation_id": "20261201_2119_r01_off_line:686", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 3.2145}, {"duration_s": 157.796, "end_s": 299.8215, "first_observation_id": "20261201_2119_r01_off_line:709", "game_id": "off_line", "last_observation_id": "20261201_2119_r01_off_line:1498", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 142.0256}]`
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `60ce2377527543bf865be802908a590e` at `0.2563s`.
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `a39a70f90b2f4ef793a62f5c627b2621` at `57.4794s`.
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `266e3ff81b3e4e358bad6bdb98ce4fb5` at `119.0656s`.
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `ab5fe432f5e248209a25b50d3e3ffa44` at `180.8751s`.
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `93396555ba7c412182651e499554a689` at `242.6637s`.
Evidence: `episodes/20261201_2119_r01_blarglike/trace.jsonl` event `88aa1eff438e406caf30e33101d2530f` at `3.4703s`.
Evidence: `episodes/20261201_2119_r01_blarglike/trace.jsonl` event `7d90cdd77afe4cd1bcf15e13e7ba4c61` at `16.6597s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `0085ab69c26c419db7067c3d8622897b` at `4.0628s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `db333bcb00c949469416c9787acd5bf0` at `27.7462s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `83adfb0ffafb49bf89d7ae5c09921f7d` at `167.9278s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `e65de0b3dd2f4ad78d39228dbf22f3aa` at `269.7281s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `b42300c96fb64e0ebf885ae40ec3590f` at `3.2145s`.

### R-10 — Lifecycle ownership: FAIL
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 56.856, "end_s": 57.1122, "first_observation_id": "20261201_2119_r01_asteroid_capitalist:0", "game_id": "asteroid_capitalist", "last_observation_id": "20261201_2119_r01_asteroid_capitalist:282", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 0.2563}, {"duration_s": 61.401, "end_s": 118.8805, "first_observation_id": "20261201_2119_r01_asteroid_capitalist:285", "game_id": "asteroid_capitalist", "last_observation_id": "20261201_2119_r01_asteroid_capitalist:590", "lifecycle_owned": true, "preceding_execution_id": "934e342022754fbeaf97769001cca53c:593e31be", "start_s": 57.4794}, {"duration_s": 61.609, "end_s": 180.6749, "first_observation_id": "20261201_2119_r01_asteroid_capitalist:592", "game_id": "asteroid_capitalist", "last_observation_id": "20261201_2119_r01_asteroid_capitalist:899", "lifecycle_owned": true, "preceding_execution_id": "c87691dc57c04c4487318dd01eb21354:e861dc80", "start_s": 119.0656}, {"duration_s": 61.61, "end_s": 242.485, "first_observation_id": "20261201_2119_r01_asteroid_capitalist:901", "game_id": "asteroid_capitalist", "last_observation_id": "20261201_2119_r01_asteroid_capitalist:1208", "lifecycle_owned": true, "preceding_execution_id": "3e8764559dcc4f9489f30e6e8f7ef085:43ce63ad", "start_s": 180.8751}, {"duration_s": 57.226, "end_s": 299.8892, "first_observation_id": "20261201_2119_r01_asteroid_capitalist:1210", "game_id": "asteroid_capitalist", "last_observation_id": "20261201_2119_r01_asteroid_capitalist:1496", "lifecycle_owned": true, "preceding_execution_id": "e46135c91f9040bf8211c39ad7119324:b04b1619", "start_s": 242.6637}, {"duration_s": 9.0, "end_s": 12.4702, "first_observation_id": "20261201_2119_r01_blarglike:16", "game_id": "blarglike", "last_observation_id": "20261201_2119_r01_blarglike:60", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 3.4703}, {"duration_s": 283.198, "end_s": 299.8576, "first_observation_id": "20261201_2119_r01_blarglike:82", "game_id": "blarglike", "last_observation_id": "20261201_2119_r01_blarglike:1498", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 16.6597}, {"duration_s": 18.794, "end_s": 22.8573, "first_observation_id": "20261201_2119_r01_cavebots:14", "game_id": "cavebots", "last_observation_id": "20261201_2119_r01_cavebots:107", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 4.0628}, {"duration_s": 136.502, "end_s": 164.2485, "first_observation_id": "20261201_2119_r01_cavebots:128", "game_id": "cavebots", "last_observation_id": "20261201_2119_r01_cavebots:783", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 27.7462}, {"duration_s": 98.522, "end_s": 266.4496, "first_observation_id": "20261201_2119_r01_cavebots:800", "game_id": "cavebots", "last_observation_id": "20261201_2119_r01_cavebots:1286", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 167.9278}, {"duration_s": 30.184, "end_s": 299.9117, "first_observation_id": "20261201_2119_r01_cavebots:1303", "game_id": "cavebots", "last_observation_id": "20261201_2119_r01_cavebots:1452", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 269.7281}, {"duration_s": 134.413, "end_s": 137.6278, "first_observation_id": "20261201_2119_r01_off_line:15", "game_id": "off_line", "last_observation_id": "20261201_2119_r01_off_line:686", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 3.2145}, {"duration_s": 157.796, "end_s": 299.8215, "first_observation_id": "20261201_2119_r01_off_line:709", "game_id": "off_line", "last_observation_id": "20261201_2119_r01_off_line:1498", "lifecycle_owned": true, "preceding_execution_id": null, "start_s": 142.0256}]`
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `60ce2377527543bf865be802908a590e` at `0.2563s`.
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `a39a70f90b2f4ef793a62f5c627b2621` at `57.4794s`.
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `266e3ff81b3e4e358bad6bdb98ce4fb5` at `119.0656s`.
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `ab5fe432f5e248209a25b50d3e3ffa44` at `180.8751s`.
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `93396555ba7c412182651e499554a689` at `242.6637s`.
Evidence: `episodes/20261201_2119_r01_blarglike/trace.jsonl` event `88aa1eff438e406caf30e33101d2530f` at `3.4703s`.
Evidence: `episodes/20261201_2119_r01_blarglike/trace.jsonl` event `7d90cdd77afe4cd1bcf15e13e7ba4c61` at `16.6597s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `0085ab69c26c419db7067c3d8622897b` at `4.0628s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `db333bcb00c949469416c9787acd5bf0` at `27.7462s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `83adfb0ffafb49bf89d7ae5c09921f7d` at `167.9278s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `e65de0b3dd2f4ad78d39228dbf22f3aa` at `269.7281s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `b42300c96fb64e0ebf885ae40ec3590f` at `3.2145s`.

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 1497, "lifecycle_samples": 1497, "recovery": null}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "cavebots": {"decision_count": 1453, "lifecycle_samples": 1453, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 3, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1497, "cpu_suppressed_by_lifecycle": 1497, "dispatched_actions": 4, "effective_actions": 3, "physical_inputs": 12, "selected_decisions": 3}, "blarglike": {"completed_actions": 1, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 1499, "dispatched_actions": 7, "effective_actions": 1, "physical_inputs": 14, "selected_decisions": 6}, "cavebots": {"completed_actions": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1452, "cpu_suppressed_by_lifecycle": 1452, "dispatched_actions": 14, "effective_actions": 0, "physical_inputs": 33, "selected_decisions": 14}, "off_line": {"completed_actions": 1, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 1499, "dispatched_actions": 7, "effective_actions": 1, "physical_inputs": 14, "selected_decisions": 6}}`

## Codex Investigation: Skipped

Deterministic historical replay.
