# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V8.1e", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "low", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.09394838914737091, "errors": [], "expected_aggregate": 0.09394838914737091}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.1d"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 50561, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 11973, "instrumentation_overhead_s": 0.36134959511400666, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 60500572, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12804, "instrumentation_overhead_s": 0.3674221882392885, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 59278463, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12651, "instrumentation_overhead_s": 0.3768924023315776, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 68660424, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 13129, "instrumentation_overhead_s": 0.25195645869825967, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 51745467, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5870, "mean_s": 0.06959011175468484, "p95_s": 0.122762, "threshold_s": 0.5}`
Evidence: `episodes/20261202_1923_r01_cavebots/trace.jsonl` event `6c1d9e4fb9014649b3d57957a58af083` at `1.3005s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5870, "mean_s": 0.046104215843270874, "p95_s": 0.067042, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4975, "mean_s": 0.2052147875284576, "p95_s": 0.21690437900542747, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 126 decision boundaries were missed.
Value: `{"attribution": [{"clock": "recorded", "event_id": "5ae06fba7262472cb84624a361e8d35d", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1923_r01_asteroid_capitalist:289", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_asteroid_capitalist:288"}, {"clock": "recorded", "event_id": "220da38fea244d9c9bf75cd517daecbf", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1923_r01_asteroid_capitalist:542", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_asteroid_capitalist:541"}, {"clock": "recorded", "event_id": "5ae2522e3a8e4e0abb4b1f6e05267b8d", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1923_r01_asteroid_capitalist:580", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_asteroid_capitalist:579"}, {"clock": "recorded", "event_id": "1a2d72293f164ee98433c0f29ba654bf", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1923_r01_asteroid_capitalist:630", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_asteroid_capitalist:629"}, {"clock": "recorded", "event_id": "4bb56879037f4a588ea7784ca562a504", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1923_r01_asteroid_capitalist:680", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_asteroid_capitalist:679"}, {"clock": "recorded", "event_id": "7cb2542694c346ae992f1943b6a60b45", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1923_r01_asteroid_capitalist:931", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_asteroid_capitalist:930"}, {"clock": "recorded", "event_id": "90d827b018394a648a15f4749d1134b0", "game": "cavebots", "missed": 5, "observation_id": "20261202_1923_r01_cavebots:1", "phase_overlap": {"startup_capture": 5}, "previous_observation_id": "20261202_1923_r01_cavebots:0"}, {"clock": "recorded", "event_id": "83e0be90afec451bb079d22ba8b4214c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:15", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:14"}, {"clock": "recorded", "event_id": "1ecf1e2ffdb448d88e3646f5b4d14b3d", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:16", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:15"}, {"clock": "recorded", "event_id": "b1a0d91aa02a4383aa9c4049b50ecd37", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:18", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:17"}, {"clock": "recorded", "event_id": "c096f3ea65044de98207297734eb806e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:35", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:34"}, {"clock": "recorded", "event_id": "4192d23b553545d1b64dca4e37c90544", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:42", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:41"}, {"clock": "recorded", "event_id": "da5dfb81e5e146f88e344805931d6bde", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:43", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:42"}, {"clock": "recorded", "event_id": "8136597b42c74bb2a2653093602df2c1", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:44", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:43"}, {"clock": "recorded", "event_id": "f087f4e7e3234eb2964a49f4a8315e2d", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:45", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:44"}, {"clock": "recorded", "event_id": "a52a8aa14e2d4232a70b2ce2357340d5", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:51", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:50"}, {"clock": "recorded", "event_id": "b78ace6b7c774674a7f15b2ff861c3b0", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:54", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:53"}, {"clock": "recorded", "event_id": "1133a2045006419092f4983c76f96621", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:67", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:66"}, {"clock": "recorded", "event_id": "714c03e1e07b414e9c80adecc0d199a1", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:69", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:68"}, {"clock": "recorded", "event_id": "e04c1e5e199a485991aaee497f1fe047", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:79", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:78"}, {"clock": "recorded", "event_id": "d8a9458c93284fffaad9c416a6da3cbe", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:94", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:93"}, {"clock": "recorded", "event_id": "a1f589f975d64d1399bb9e2bf0f00ccb", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:104", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:103"}, {"clock": "recorded", "event_id": "86f3b44dfad4404cb906de7557827058", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:107", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:106"}, {"clock": "recorded", "event_id": "d66b331757164ff8be64797ac5de9f66", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:109", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:108"}, {"clock": "recorded", "event_id": "61655d22ddde48a196534b7d10d118d2", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:117", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:116"}, {"clock": "recorded", "event_id": "52802198a0d24db383a464c7b4f6b052", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:185", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:184"}, {"clock": "recorded", "event_id": "a9e69aa9f8294b59930584ad3287c3da", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:196", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:195"}, {"clock": "recorded", "event_id": "293553d44ae647318dc507437d8a5dc3", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:203", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:202"}, {"clock": "recorded", "event_id": "8365d38a787b48118e1e3321893e948b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:204", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:203"}, {"clock": "recorded", "event_id": "af874f535efc419fa73bbab4989eaea1", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:208", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:207"}, {"clock": "recorded", "event_id": "fe344e59265848ca952a4d003ebc4579", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:213", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:212"}, {"clock": "recorded", "event_id": "224796ea8d604435b4073a2dd516ec91", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:216", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:215"}, {"clock": "recorded", "event_id": "e526f7169a21492dae7561cecbb3ade7", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:219", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:218"}, {"clock": "recorded", "event_id": "7c2fc538df0d46899d9580694de2ccb3", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:224", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:223"}, {"clock": "recorded", "event_id": "796529a408c146e5bc018b6e3b810318", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:226", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:225"}, {"clock": "recorded", "event_id": "1b0a4b39c50e47249a523d73ecbc8099", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:239", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:238"}, {"clock": "recorded", "event_id": "43e3ad3875df41b59e73d5b61021d8e3", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:241", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:240"}, {"clock": "recorded", "event_id": "e44c4da3c55f482e92717b1eb7cff3f8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:249", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:248"}, {"clock": "recorded", "event_id": "9991f747d7924a899cf71e9a52279f10", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:250", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:249"}, {"clock": "recorded", "event_id": "97d39107583544afbf9057cb9f4622cc", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:254", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:253"}, {"clock": "recorded", "event_id": "7709a6369f1f41a69273d57005695b58", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:257", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:256"}, {"clock": "recorded", "event_id": "6c6500d013c24a1393d12f032631b21b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:258", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:257"}, {"clock": "recorded", "event_id": "e17c8632ea6d4f9a8a9c6929c19ccb33", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:273", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:272"}, {"clock": "recorded", "event_id": "859d5277b2934cdca0a4a1e7c7cfea2d", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:276", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:275"}, {"clock": "recorded", "event_id": "73a01762af09471eae6530983af7113f", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:295", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:294"}, {"clock": "recorded", "event_id": "23bbba5e7c4a4817b4143c1cdb6f804e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:305", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:304"}, {"clock": "recorded", "event_id": "3fff4d7e0356410eb07153128742f981", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:313", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:312"}, {"clock": "recorded", "event_id": "ea35b904d88b4f9aa4f6e7b9ac1b3ffa", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:323", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:322"}, {"clock": "recorded", "event_id": "5f21fe622ca045a0aecccd82febc6763", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:337", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:336"}, {"clock": "recorded", "event_id": "dd025f70b44a48bab809f4a3eeda5699", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:340", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:339"}, {"clock": "recorded", "event_id": "558228bb366e4d83b50d478d59e5fd88", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:397", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:396"}, {"clock": "recorded", "event_id": "590ea65e20f84ee2891ea64e88d77b38", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:404", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:403"}, {"clock": "recorded", "event_id": "d6de6c0b013f46c78cb28540e925e4b8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:435", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:434"}, {"clock": "recorded", "event_id": "f2adc673cba04a3c903f27542909cfd3", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:446", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:445"}, {"clock": "recorded", "event_id": "6b77caba5f774f23bf6d250901751191", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:455", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:454"}, {"clock": "recorded", "event_id": "73f4bd380cf44abbb54310b15dfddb5c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:514", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:513"}, {"clock": "recorded", "event_id": "cf7507b338424a2ca294c4da74a5c3d3", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:533", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:532"}, {"clock": "recorded", "event_id": "ba9d343490284487a99a9e7dfe42ff36", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:534", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:533"}, {"clock": "recorded", "event_id": "f93eafaf62f84d778f66f4796257e72b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:631", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:630"}, {"clock": "recorded", "event_id": "ddf63e8956ca4e2cae47e75ea931e00d", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:632", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:631"}, {"clock": "recorded", "event_id": "8dabd0ec077e46e486f7b8e6d3c238a9", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:682", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:681"}, {"clock": "recorded", "event_id": "024cb7362a58450583b40ac1e37b6ae2", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:692", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:691"}, {"clock": "recorded", "event_id": "3dac01bba42241208a81aa3721b57a02", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:696", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:695"}, {"clock": "recorded", "event_id": "212a7e1d5196472387000464af699df9", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:709", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:708"}, {"clock": "recorded", "event_id": "e9b29a92b6e94aed9717fe0439c4cfa2", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:726", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:725"}, {"clock": "recorded", "event_id": "05ad10ee5c8a4e3eb714e5d3e7dfd08c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:733", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:732"}, {"clock": "recorded", "event_id": "a184146fcdaf460883680c0908264f45", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:736", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:735"}, {"clock": "recorded", "event_id": "9266c31edc444f7dafb6deedf599b3c2", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:738", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:737"}, {"clock": "recorded", "event_id": "735849de2c6941dc9a91f146eb1716ec", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:745", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:744"}, {"clock": "recorded", "event_id": "1f9e8d3441c24227a9f42caac4619733", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:782", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:781"}, {"clock": "recorded", "event_id": "aca74633ad37476ea5b4a17e69325851", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:783", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:782"}, {"clock": "recorded", "event_id": "64eafe0a79314ef0a13ec8e4a112f5d5", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:789", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:788"}, {"clock": "recorded", "event_id": "8610042f06844980847b5d7eebdf3dbf", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:793", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:792"}, {"clock": "recorded", "event_id": "f10a29962c224679be427c55393eebc7", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:795", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:794"}, {"clock": "recorded", "event_id": "f8940a8510504afd90500d1a34893cda", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:802", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:801"}, {"clock": "recorded", "event_id": "6e2b3e5007f1492fa8209988c584c948", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:816", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:815"}, {"clock": "recorded", "event_id": "f8cdd6e863074b87813a2f3ab2014bb1", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:818", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:817"}, {"clock": "recorded", "event_id": "eabfd565838648678668e1f5e4ecfb22", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:820", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:819"}, {"clock": "recorded", "event_id": "e6f16baa19ba4d4090bbbaf464ccc834", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:824", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:823"}, {"clock": "recorded", "event_id": "af05567702f743d894ff3a7261c35120", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:830", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:829"}, {"clock": "recorded", "event_id": "bd0783a640b449ff95b716dcec35cf87", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:845", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:844"}, {"clock": "recorded", "event_id": "36c46b07c7a342c4abb602207964171f", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:853", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:852"}, {"clock": "recorded", "event_id": "01c99e95f9e14396b6dd4856a69a508a", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:894", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:893"}, {"clock": "recorded", "event_id": "3e129eb1abee4bdd8d68d0986aac67f0", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:904", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:903"}, {"clock": "recorded", "event_id": "642f866e01294cb28f5e7273b42e1d25", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:909", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:908"}, {"clock": "recorded", "event_id": "1afd7641c96d4298881e0ccde854fef8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:910", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:909"}, {"clock": "recorded", "event_id": "b5ba98547874437b987a07dd3f4ad3fe", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:915", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:914"}, {"clock": "recorded", "event_id": "cdd341f8636145c981b665dcb6108c97", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:928", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:927"}, {"clock": "recorded", "event_id": "8da4c5a3296e45b1acf385bd69497de9", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:930", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:929"}, {"clock": "recorded", "event_id": "80a71527b0dd4bfca05ad62705e2e721", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:935", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:934"}, {"clock": "recorded", "event_id": "a33d13f857ed471485f34850560d92a3", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:939", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:938"}, {"clock": "recorded", "event_id": "4bd192f11af14ba9b96f6f9c0a77c7ef", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:941", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:940"}, {"clock": "recorded", "event_id": "59f2b5ef1bde4b598889cb07ff48ccd1", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:954", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:953"}, {"clock": "recorded", "event_id": "6615a19c56f44aa6a567869503c21556", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:959", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:958"}, {"clock": "recorded", "event_id": "3ef5bfad899944d6b6235c7fcc254a56", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:973", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:972"}, {"clock": "recorded", "event_id": "3d53bb383a194b3881f5b2cef1d4728f", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:976", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:975"}, {"clock": "recorded", "event_id": "9f62836e3aca49d484076ab50078d0dc", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:993", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:992"}, {"clock": "recorded", "event_id": "2754998cd70245a6ac2aa65a06099487", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:997", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:996"}, {"clock": "recorded", "event_id": "1b344f1b7e7041fb830e320fa6a4cbd8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:999", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:998"}, {"clock": "recorded", "event_id": "eb72b398e79e4a4d81d70d28df546078", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1002", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1001"}, {"clock": "recorded", "event_id": "a5adfeffbb3c41ecba57c75fbc58cd33", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1004", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1003"}, {"clock": "recorded", "event_id": "8ecd261b2e494ea99f2b17c2be894b0b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1016", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1015"}, {"clock": "recorded", "event_id": "08535c4a23d5412e835bc88f50e6d030", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1020", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1019"}, {"clock": "recorded", "event_id": "ad79edefb3874313ba33f74778d6d433", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1034", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1033"}, {"clock": "recorded", "event_id": "004b9bbae6464fbfb87fb9536b965f22", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1040", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1039"}, {"clock": "recorded", "event_id": "fbec1a50841b4faa85875120575c47b7", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1043", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1042"}, {"clock": "recorded", "event_id": "50eed0015d3e4cffb25ba814ee0ef485", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1049", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1048"}, {"clock": "recorded", "event_id": "30f77995a6b54a7e8670a9083a2e3b6a", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1054", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1053"}, {"clock": "recorded", "event_id": "9d10be0d899242bfaff0fb01f503216b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1058", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1057"}, {"clock": "recorded", "event_id": "535e1bee2cc943d59d846dfaac1b789d", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1059", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1058"}, {"clock": "recorded", "event_id": "3735300b38c546debabfaf0d3e81ec1f", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1063", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1062"}, {"clock": "recorded", "event_id": "ffdb7524329f41d59f893aba504e18b2", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1072", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1071"}, {"clock": "recorded", "event_id": "ba7f52b4cd3a494c8acee87854761b4c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1074", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1073"}, {"clock": "recorded", "event_id": "155e9be42a3940eeadc4d51f10e76143", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1076", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1075"}, {"clock": "recorded", "event_id": "163b36a59c8f449088b46ca6a2f2096f", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1079", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1078"}, {"clock": "recorded", "event_id": "83f56e8064e84786a3457d370ea4e339", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1095", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1094"}, {"clock": "recorded", "event_id": "6419fad57d9f463eb418a9e7e620ebbf", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1097", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1096"}, {"clock": "recorded", "event_id": "79a6a91cb9734438b61af3103cc34af2", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1099", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1098"}, {"clock": "recorded", "event_id": "80dffa3a8d4a426ab242805fcb96e4f8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1109", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1108"}, {"clock": "recorded", "event_id": "2b70ab77fe4e4d9a8223f9db2557193d", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1111", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1110"}, {"clock": "recorded", "event_id": "db1cf9108da44f8cb407c4eadbb0de7d", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1120", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1119"}, {"clock": "recorded", "event_id": "b9f61b18b27541ef922e2636898144ad", "game": "cavebots", "missed": 1, "observation_id": "20261202_1923_r01_cavebots:1134", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1923_r01_cavebots:1133"}], "count": 126}`
Evidence: `episodes/20261202_1923_r01_asteroid_capitalist/trace.jsonl` event `5ae06fba7262472cb84624a361e8d35d` at `58.200598666997394s`.
Evidence: `episodes/20261202_1923_r01_asteroid_capitalist/trace.jsonl` event `220da38fea244d9c9bf75cd517daecbf` at `109.00061815799563s`.
Evidence: `episodes/20261202_1923_r01_asteroid_capitalist/trace.jsonl` event `5ae2522e3a8e4e0abb4b1f6e05267b8d` at `116.8196651420003s`.
Evidence: `episodes/20261202_1923_r01_asteroid_capitalist/trace.jsonl` event `1a2d72293f164ee98433c0f29ba654bf` at `127.04505421999784s`.
Evidence: `episodes/20261202_1923_r01_asteroid_capitalist/trace.jsonl` event `4bb56879037f4a588ea7784ca562a504` at `137.2003834169882s`.
Evidence: `episodes/20261202_1923_r01_asteroid_capitalist/trace.jsonl` event `7cb2542694c346ae992f1943b6a60b45` at `187.60218203699333s`.
Evidence: `episodes/20261202_1923_r01_cavebots/trace.jsonl` event `90d827b018394a648a15f4749d1134b0` at `1.4015352589922259s`.
Evidence: `episodes/20261202_1923_r01_cavebots/trace.jsonl` event `83e0be90afec451bb079d22ba8b4214c` at `4.401123168994673s`.
Evidence: `episodes/20261202_1923_r01_cavebots/trace.jsonl` event `1ecf1e2ffdb448d88e3646f5b4d14b3d` at `4.802463009997155s`.
Evidence: `episodes/20261202_1923_r01_cavebots/trace.jsonl` event `b1a0d91aa02a4383aa9c4049b50ecd37` at `5.400609103002353s`.
Evidence: `episodes/20261202_1923_r01_cavebots/trace.jsonl` event `c096f3ea65044de98207297734eb806e` at `9.00122560399177s`.
Evidence: `episodes/20261202_1923_r01_cavebots/trace.jsonl` event `4192d23b553545d1b64dca4e37c90544` at `10.600532500000554s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 0, "parse_failures": 19}`
Evidence: `episodes/20261202_1923_r01_asteroid_capitalist/trace.jsonl` event `21ed8f64766743969ca4896df55cd165` at `300.58424411999295s`.
Evidence: `episodes/20261202_1923_r01_asteroid_capitalist/trace.jsonl` event `cf8cae7013ba4e0ebe0e52884851b341` at `300.58443776400236s`.
Evidence: `episodes/20261202_1923_r01_asteroid_capitalist/trace.jsonl` event `fbe8ff189cd1416f802191e055f5feb1` at `300.5847655599937s`.
Evidence: `episodes/20261202_1923_r01_blarglike/trace.jsonl` event `371bcc05b456410aa889d973e942b537` at `300.4395333940047s`.
Evidence: `episodes/20261202_1923_r01_blarglike/trace.jsonl` event `bbc24f856ed64942a1144f16a7dcf1fd` at `300.43958087300416s`.
Evidence: `episodes/20261202_1923_r01_blarglike/trace.jsonl` event `6cc91c32b4fd4e0faac0e8d6f002e4f0` at `300.43979424401186s`.
Evidence: `episodes/20261202_1923_r01_blarglike/trace.jsonl` event `e6a136ceac7c4fddac59acbbb89003e5` at `300.4398779220064s`.
Evidence: `episodes/20261202_1923_r01_blarglike/trace.jsonl` event `e61e7a87b96d44b0829b48dea8268f68` at `300.44005510500574s`.
Evidence: `episodes/20261202_1923_r01_blarglike/trace.jsonl` event `215fff5ce2204b9889a92d7dd3885a2f` at `300.4400963920052s`.
Evidence: `episodes/20261202_1923_r01_cavebots/trace.jsonl` event `280ef60a41f346bfa4ba1e8078a053b0` at `300.3139719939936s`.
Evidence: `episodes/20261202_1923_r01_cavebots/trace.jsonl` event `62531787b6984605927dd5d1c0dbf6a4` at `300.3139917310036s`.
Evidence: `episodes/20261202_1923_r01_cavebots/trace.jsonl` event `54836f2a7f2e440db9baa48a1efb8299` at `300.3141750049981s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 100, "requests": 121, "responses": 121, "unmatched": 0}`

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "owner_conflicts": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 1493, "lifecycle_samples": 1493, "recovery": {"confirmed_lifecycle_dispatches": 14, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 7, "restart_attempts": 7, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 27, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 9, "restart_attempts": 9, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}}, "cavebots": {"decision_count": 1379, "lifecycle_samples": 1379, "recovery": {"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 3, "restart_attempts": 3, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 4, "failed_lifecycle_dispatches": 1, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 1, "restart_attempts": 0, "start_attempts": 4, "successful_transitions": 0, "transitions": 4}}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 742, "completed_without_physical_dispatch": 1, "cpu_opportunities": 1493, "cpu_suppressed_by_lifecycle": 49, "dispatched_actions": 1105, "effective_actions": 742, "physical_inputs": 2624, "selected_decisions": 1443}, "blarglike": {"completed_actions": 1486, "completed_without_physical_dispatch": 18, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 47, "dispatched_actions": 1478, "effective_actions": 1486, "physical_inputs": 2956, "selected_decisions": 1439}, "cavebots": {"completed_actions": 406, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1378, "cpu_suppressed_by_lifecycle": 14, "dispatched_actions": 1285, "effective_actions": 406, "physical_inputs": 3641, "selected_decisions": 1365}, "off_line": {"completed_actions": 1132, "completed_without_physical_dispatch": 1, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 28, "dispatched_actions": 1131, "effective_actions": 1132, "physical_inputs": 3590, "selected_decisions": 1448}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5870 of 5870 eligible samples. 0 violated the rule.
Value: `{"eligible": 5870, "verified": 5870}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 160 of 160 eligible samples. 0 violated the rule.
Value: `{"eligible": 160, "verified": 160}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 62 of 62 eligible samples. 0 violated the rule.
Value: `{"eligible": 62, "verified": 62}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2235 of 2235 eligible samples. 0 violated the rule.
Value: `{"eligible": 2235, "verified": 2235}`

### F9-04 — Rejection penalty attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 35}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 119, "games": {"asteroid_capitalist": {"count": 30, "median_s": 4.9431245, "p95_s": 6.775335}, "blarglike": {"count": 30, "median_s": 4.304121500000001, "p95_s": 5.61297}, "cavebots": {"count": 29, "median_s": 4.818824, "p95_s": 6.528145}, "off_line": {"count": 30, "median_s": 4.357234999999999, "p95_s": 6.215844}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": [], "inspected": 5870, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.5.
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6112, "observed_s": 299.6112}, "blarglike": {"fraction": 0.9954364423612988, "lifecycle_s": 299.547, "observed_s": 298.18}, "cavebots": {"fraction": 1.0, "lifecycle_s": 298.6105, "observed_s": 298.6105}, "off_line": {"fraction": 0.980652435417999, "lifecycle_s": 299.60360000000003, "observed_s": 293.807}}`

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.25.
Value: `{"asteroid_capitalist": {"attempts": 7, "fraction": 0.0, "lifecycle_s": 299.6112, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "blarglike": {"attempts": 9, "fraction": 0.0, "lifecycle_s": 299.547, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "cavebots": {"attempts": 3, "fraction": 0.0, "lifecycle_s": 298.6105, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "off_line": {"attempts": 1, "fraction": 0.001334096119005246, "lifecycle_s": 299.60360000000003, "observed_s": 0.39970000000000017, "success_fraction": 0.0, "successful_transitions": 0}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: INSUFFICIENT_EVIDENCE
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{}`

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
| F6-05 | Macro completion and interruption consistency | Partial | R-07 | PASS |
| F6-06 | Generated-controller source validation | Unimplemented | — | — |
| F6-07 | Generated-controller activation and initialization | Unimplemented | — | — |
| F6-08 | Controller action validity and applicability | Unimplemented | — | — |
| F6-09 | Controller failure, termination and fallback | Unimplemented | — | — |
| F6-10 | Actual controller utilization and gameplay contribution | Unimplemented | — | — |
| F7-01 | Decision cadence against the 200 ms target | Partial | R-04 | WARNING |
| F7-02 | Missed decision boundaries and scheduling gaps | Covered | R-04 | WARNING |
| F7-03 | Screenshot capture latency | Covered | R-01 | WARNING |
| F7-04 | Decision computation latency | Covered | R-02 | PASS |
| F7-05 | Observation-to-action latency | Covered | R-03 | PASS |
| F7-06 | Exclusive execution ownership | Partial | R-08 | PASS |
| F7-07 | Intended versus dispatched input consistency | Partial | F7-07 | PASS |
| F7-08 | Execution completion and cancellation | Partial | R-07 | PASS |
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
| F9-04 | Penalty applicability and contextual consistency | Missing evidence | F9-04 | INSUFFICIENT_EVIDENCE |
| F9-05 | Penalty effectiveness against objective progress | Unimplemented | — | — |
| F9-06 | Exploration and exploitation balance | Unimplemented | — | — |
| F9-07 | Utilization of successful actions and strategies | Unimplemented | — | — |
| F9-08 | Behavioural improvement over the episode | Unimplemented | — | — |
| M-01 | Model request and response completeness | Partial | R-07 | PASS |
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
| T-06 | Request, proposal and execution lifecycle reconciliation | Covered | R-07 | PASS |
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


