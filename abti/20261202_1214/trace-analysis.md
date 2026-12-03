# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V8.1b", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.16895642452174905, "errors": [], "expected_aggregate": 0.16895642452174905}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.1"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V8.0"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 50754, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 11979, "instrumentation_overhead_s": 0.3530359866999788, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 60089353, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12791, "instrumentation_overhead_s": 0.3531909127777908, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 58683067, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12847, "instrumentation_overhead_s": 0.37052959768334404, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 69473335, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 13133, "instrumentation_overhead_s": 0.2464130535518052, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 51625864, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5905, "mean_s": 0.06814594733276884, "p95_s": 0.116972, "threshold_s": 0.5}`
Evidence: `episodes/20261202_1214_r01_cavebots/trace.jsonl` event `d14bd745c0ce4b71be9c7ea0cde34dec` at `1.3068s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5905, "mean_s": 0.046162309229466555, "p95_s": 0.066403, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4909, "mean_s": 0.20361211156071324, "p95_s": 0.21451192800304852, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 91 decision boundaries were missed.
Value: `{"attribution": [{"clock": "recorded", "event_id": "d298a810473e4c6ab9f69e927ee1246c", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1214_r01_asteroid_capitalist:102", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_asteroid_capitalist:101"}, {"clock": "recorded", "event_id": "b28cfde4f32247eb82f946ecfa68381b", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1214_r01_asteroid_capitalist:462", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_asteroid_capitalist:461"}, {"clock": "recorded", "event_id": "05e9d1d82d644502920fe69d50689581", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1214_r01_asteroid_capitalist:566", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_asteroid_capitalist:565"}, {"clock": "recorded", "event_id": "09c121556c464d979130d0578f7a62da", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1214_r01_asteroid_capitalist:604", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1214_r01_asteroid_capitalist:603"}, {"clock": "recorded", "event_id": "b18eb2998152401480e4d5d56c516ec5", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1214_r01_asteroid_capitalist:1260", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_asteroid_capitalist:1259"}, {"clock": "recorded", "event_id": "4d8c2d4d2e7f4c57b1cac62bd437a734", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1214_r01_asteroid_capitalist:1426", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1214_r01_asteroid_capitalist:1425"}, {"clock": "recorded", "event_id": "d60fad9439ce46819a8605e9deaa018d", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1214_r01_asteroid_capitalist:1434", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1214_r01_asteroid_capitalist:1433"}, {"clock": "recorded", "event_id": "57c4329e34e5422ca968837fec2a2457", "game": "blarglike", "missed": 1, "observation_id": "20261202_1214_r01_blarglike:899", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_blarglike:898"}, {"clock": "recorded", "event_id": "20bd7700429a4935836f811b2dfa5d02", "game": "cavebots", "missed": 5, "observation_id": "20261202_1214_r01_cavebots:1", "phase_overlap": {"startup_capture": 5}, "previous_observation_id": "20261202_1214_r01_cavebots:0"}, {"clock": "recorded", "event_id": "45ca7d74447743808bd37a6d1098ea3b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:12", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:11"}, {"clock": "recorded", "event_id": "bf6533a7d1b14b58aa6109f98f9ade83", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:18", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:17"}, {"clock": "recorded", "event_id": "eddbc8436de742d6920402135f0935c5", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:19", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:18"}, {"clock": "recorded", "event_id": "5765850cfc0843e089aaf8e49ae7d7bd", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:21", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:20"}, {"clock": "recorded", "event_id": "276145febab34858a420bbcdd0719cf3", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:23", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:22"}, {"clock": "recorded", "event_id": "f357295618c9432f8905afca2d848f70", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:25", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:24"}, {"clock": "recorded", "event_id": "8e7666e9f69e4d119d0a53ef3e30d121", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:26", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:25"}, {"clock": "recorded", "event_id": "aab1451d4b0e428fbeafc3bf59f0eba8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:33", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:32"}, {"clock": "recorded", "event_id": "510119b729aa4d02808b99c9695a04fe", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:37", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:36"}, {"clock": "recorded", "event_id": "fc58bdfbb7f947fa9efb01857209ee8b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:39", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:38"}, {"clock": "recorded", "event_id": "506283e556e147dd9153419f6bda659e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:41", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:40"}, {"clock": "recorded", "event_id": "db88183fda714d75a8d6e9db9a60e63c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:43", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:42"}, {"clock": "recorded", "event_id": "e4e658e44ca2484784d3cb4cce3dea72", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:44", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:43"}, {"clock": "recorded", "event_id": "3784def2d9ad485bb99893f37fe17a1a", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:45", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:44"}, {"clock": "recorded", "event_id": "3bdcd25fa8e94802bc40296590bbb9b3", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:48", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:47"}, {"clock": "recorded", "event_id": "f2f4c270bd354fdba0a3190546e16ef7", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:49", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:48"}, {"clock": "recorded", "event_id": "ba1547f7836f4aa595667c22b2adae7f", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:50", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:49"}, {"clock": "recorded", "event_id": "f73cac1cffe640bab1f7fb6f62cb423e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:52", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:51"}, {"clock": "recorded", "event_id": "f4fa22446b074e4a888d3d7d862799c2", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:55", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:54"}, {"clock": "recorded", "event_id": "232e46a20a214992a9521ebcad151130", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:57", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:56"}, {"clock": "recorded", "event_id": "786741078ecb40e7a932a49d8d5de5d1", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:61", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:60"}, {"clock": "recorded", "event_id": "be8f904b44384d2ca03820aa1037f453", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:64", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:63"}, {"clock": "recorded", "event_id": "619241ddd21a4f0f83d563195e367978", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:69", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:68"}, {"clock": "recorded", "event_id": "bbb3faa9848f4870b58c5870d31e97f8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:74", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:73"}, {"clock": "recorded", "event_id": "224826ca200645e5a21f8ef6e191e777", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:114", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:113"}, {"clock": "recorded", "event_id": "7ef621c9b02049da97ed2698bf33c08f", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:152", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:151"}, {"clock": "recorded", "event_id": "c7540002eb64416eba147c079a82ec05", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:153", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:152"}, {"clock": "recorded", "event_id": "f3cc42339828445abcc23fae50df962c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:201", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:200"}, {"clock": "recorded", "event_id": "b5408d5c9c964734aed7a9e4e8d0648a", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:203", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:202"}, {"clock": "recorded", "event_id": "8610ba9709e248dab0c42e6c54ed60bf", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:231", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:230"}, {"clock": "recorded", "event_id": "95a991bc0c1a4cbfbac1c26554db50ce", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:271", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:270"}, {"clock": "recorded", "event_id": "e8a14bcd943f4acbb99de1439945b7dd", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:272", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:271"}, {"clock": "recorded", "event_id": "2620188f73224032b47c4e5c78615d01", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:312", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:311"}, {"clock": "recorded", "event_id": "3633304b88764d39b1d9621e4120b21f", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:347", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:346"}, {"clock": "recorded", "event_id": "7132bf4b423b461ba2374b7a1ee33762", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:349", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:348"}, {"clock": "recorded", "event_id": "fe1e13b76cae48e19e1ef0443b58907e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:351", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:350"}, {"clock": "recorded", "event_id": "71aca72a8f1244f6a0753cbe159cdecf", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:352", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:351"}, {"clock": "recorded", "event_id": "0560c492e83244fa87d503d3b4919769", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:360", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:359"}, {"clock": "recorded", "event_id": "e238093ec4114d14877513a3f0e5e20f", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:412", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:411"}, {"clock": "recorded", "event_id": "3e10949d5e0f4078af1338d2156ec5c7", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:514", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:513"}, {"clock": "recorded", "event_id": "044971430a4246ac8df7e1a4df45f330", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:650", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:649"}, {"clock": "recorded", "event_id": "2f39350aa19244d4bb42a0f6b8269be3", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:652", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:651"}, {"clock": "recorded", "event_id": "5c793851d46c41699972930294f0ccf5", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:654", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:653"}, {"clock": "recorded", "event_id": "6129e44f310a4e4ab2e6ebc0223d0719", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:660", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:659"}, {"clock": "recorded", "event_id": "bb6dfd3270444fc990c2b11ce0843b3d", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:663", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:662"}, {"clock": "recorded", "event_id": "425d82b6a2884528928e53195033c38e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:668", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:667"}, {"clock": "recorded", "event_id": "222f96aa41ea4b2a80894b1984d466e4", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:669", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:668"}, {"clock": "recorded", "event_id": "5f3d9451233946eaaa2fce0fd94d15c8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:678", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:677"}, {"clock": "recorded", "event_id": "91662d85e2d1474a98c187f7a6e7c6e9", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:684", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:683"}, {"clock": "recorded", "event_id": "d4dd2a37354948efb728580ddd9b7ad4", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:687", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:686"}, {"clock": "recorded", "event_id": "80be5be9375c49018f59c7c7a413af95", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:698", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:697"}, {"clock": "recorded", "event_id": "785ffc24f94b439482a783b2cd5a75e2", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:736", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:735"}, {"clock": "recorded", "event_id": "1cc064dac17a4901825da9941fc4b4be", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:737", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:736"}, {"clock": "recorded", "event_id": "7c90b01371364a8d8f823cbf92ab8745", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:771", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:770"}, {"clock": "recorded", "event_id": "fb2c3fcc986048999d1a6501f9f33d1c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:783", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:782"}, {"clock": "recorded", "event_id": "0e3ea741a1864dfbbe89a013b07d3653", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:834", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:833"}, {"clock": "recorded", "event_id": "ea2bf6aa809a403f877843d030b7cf0b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:901", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:900"}, {"clock": "recorded", "event_id": "45126cbe6b3f4de3a52ceabc63408c51", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:902", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:901"}, {"clock": "recorded", "event_id": "cbab2410f8c64f4e9d38a695414779e6", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:920", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:919"}, {"clock": "recorded", "event_id": "52d6f7ba79c4496f9aceb07389354325", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:921", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:920"}, {"clock": "recorded", "event_id": "87916602785b4a71a17ff5e85d05d1bf", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:933", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:932"}, {"clock": "recorded", "event_id": "db46644dbf6f4d3c8d3940c57f138e9e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:998", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:997"}, {"clock": "recorded", "event_id": "f70d248922f644d7b10bbf5e0cf21387", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1003", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1002"}, {"clock": "recorded", "event_id": "6ca02e83381b4f90ba41d3fca0a4c807", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1006", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1005"}, {"clock": "recorded", "event_id": "62c9ac0f6ec24f29ba0af4532bf0ee14", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1013", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1012"}, {"clock": "recorded", "event_id": "0e385a9cbd3e472dae8cd13219e186f1", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1039", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1038"}, {"clock": "recorded", "event_id": "c89c9d8b10e6407dbcfa29d73ab93b6e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1057", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1056"}, {"clock": "recorded", "event_id": "566a4331eeeb44f59c67c8e08f0c9d31", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1063", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1062"}, {"clock": "recorded", "event_id": "10604d3fa1e74203a8111ec228e28d4b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1077", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1076"}, {"clock": "recorded", "event_id": "d1da0769d2de4d659279d901809d9cc8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1100", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1099"}, {"clock": "recorded", "event_id": "043d4daf192c48fc84edc8e3f8e26bf0", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1136", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1135"}, {"clock": "recorded", "event_id": "a8572b76b36b44e29c4d3948431e9076", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1154", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1153"}, {"clock": "recorded", "event_id": "5c44a322d1ff4a5ba345f59663ffcd46", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1160", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1159"}, {"clock": "recorded", "event_id": "2960d6d91115441b8a0951525fe9e2aa", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1182", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1181"}, {"clock": "recorded", "event_id": "3a1784e858df4ca2b1cb2b5370d0ca87", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1192", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1191"}, {"clock": "recorded", "event_id": "7cbddbd1d7f847de885a6f78c6385917", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1211", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1210"}, {"clock": "recorded", "event_id": "0a833f6e7fe24a80a418dd5639be4af7", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1230", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1229"}, {"clock": "recorded", "event_id": "947353282ee44f8580e338bdd8a309b8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1214_r01_cavebots:1234", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1214_r01_cavebots:1233"}], "count": 91}`
Evidence: `episodes/20261202_1214_r01_asteroid_capitalist/trace.jsonl` event `d298a810473e4c6ab9f69e927ee1246c` at `20.842543074002606s`.
Evidence: `episodes/20261202_1214_r01_asteroid_capitalist/trace.jsonl` event `b28cfde4f32247eb82f946ecfa68381b` at `93.0459680500062s`.
Evidence: `episodes/20261202_1214_r01_asteroid_capitalist/trace.jsonl` event `05e9d1d82d644502920fe69d50689581` at `114.00127832499857s`.
Evidence: `episodes/20261202_1214_r01_asteroid_capitalist/trace.jsonl` event `09c121556c464d979130d0578f7a62da` at `121.84393171600823s`.
Evidence: `episodes/20261202_1214_r01_asteroid_capitalist/trace.jsonl` event `b18eb2998152401480e4d5d56c516ec5` at `253.20158167200861s`.
Evidence: `episodes/20261202_1214_r01_asteroid_capitalist/trace.jsonl` event `4d8c2d4d2e7f4c57b1cac62bd437a734` at `286.6415142390033s`.
Evidence: `episodes/20261202_1214_r01_asteroid_capitalist/trace.jsonl` event `d60fad9439ce46819a8605e9deaa018d` at `288.40099815699796s`.
Evidence: `episodes/20261202_1214_r01_blarglike/trace.jsonl` event `57c4329e34e5422ca968837fec2a2457` at `180.20097281900235s`.
Evidence: `episodes/20261202_1214_r01_cavebots/trace.jsonl` event `20bd7700429a4935836f811b2dfa5d02` at `1.4003141089924611s`.
Evidence: `episodes/20261202_1214_r01_cavebots/trace.jsonl` event `45ca7d74447743808bd37a6d1098ea3b` at `3.803737383990665s`.
Evidence: `episodes/20261202_1214_r01_cavebots/trace.jsonl` event `bf6533a7d1b14b58aa6109f98f9ade83` at `5.201254663988948s`.
Evidence: `episodes/20261202_1214_r01_cavebots/trace.jsonl` event `eddbc8436de742d6920402135f0935c5` at `5.601799634998315s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 0, "parse_failures": 8}`
Evidence: `episodes/20261202_1214_r01_asteroid_capitalist/trace.jsonl` event `8ec6517c3eea49c6921a74ac47d14383` at `300.5775326110015s`.
Evidence: `episodes/20261202_1214_r01_blarglike/trace.jsonl` event `8a1da460688b42c590a70f2566a0bef7` at `300.45702706399607s`.
Evidence: `episodes/20261202_1214_r01_blarglike/trace.jsonl` event `b37397b9e2c94d67aba27b49e29cff53` at `300.45766185299726s`.
Evidence: `episodes/20261202_1214_r01_blarglike/trace.jsonl` event `d6403057ada2496eb0040bc04a28b773` at `300.4586505909974s`.
Evidence: `episodes/20261202_1214_r01_blarglike/trace.jsonl` event `6670118662c94bfcbbb7aac0599b6405` at `300.4588427639974s`.
Evidence: `episodes/20261202_1214_r01_cavebots/trace.jsonl` event `4437fe7b0d3440c9a82f279c61330cf6` at `300.3137168079993s`.
Evidence: `episodes/20261202_1214_r01_cavebots/trace.jsonl` event `31ac029201154bd59f880f02d2aade18` at `300.3142078129895s`.
Evidence: `episodes/20261202_1214_r01_cavebots/trace.jsonl` event `ca4b95e7c1284050a9c0737301b64cd0` at `300.3144335979887s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 109, "requests": 120, "responses": 120, "unmatched": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 1492, "lifecycle_samples": 1492, "recovery": {"confirmed_lifecycle_dispatches": 16, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 10, "restart_attempts": 10, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "blarglike": {"decision_count": 1498, "lifecycle_samples": 1498, "recovery": {"confirmed_lifecycle_dispatches": 52, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 10, "restart_attempts": 10, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}}, "cavebots": {"decision_count": 1416, "lifecycle_samples": 1416, "recovery": {"confirmed_lifecycle_dispatches": 9, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 8, "restart_attempts": 8, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 7, "failed_lifecycle_dispatches": 2, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 4, "restart_attempts": 3, "start_attempts": 4, "successful_transitions": 0, "transitions": 4}}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 857, "completed_without_physical_dispatch": 2, "cpu_opportunities": 1492, "cpu_suppressed_by_lifecycle": 111, "dispatched_actions": 1088, "effective_actions": 857, "physical_inputs": 2640, "selected_decisions": 1379}, "blarglike": {"completed_actions": 1495, "completed_without_physical_dispatch": 48, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": 90, "dispatched_actions": 1457, "effective_actions": 1495, "physical_inputs": 2914, "selected_decisions": 1394}, "cavebots": {"completed_actions": 452, "completed_without_physical_dispatch": 3, "cpu_opportunities": 1415, "cpu_suppressed_by_lifecycle": 42, "dispatched_actions": 1292, "effective_actions": 452, "physical_inputs": 3610, "selected_decisions": 1374}, "off_line": {"completed_actions": 1125, "completed_without_physical_dispatch": 3, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 42, "dispatched_actions": 1122, "effective_actions": 1125, "physical_inputs": 3598, "selected_decisions": 1438}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5905 of 5905 eligible samples. 0 violated the rule.
Value: `{"eligible": 5905, "verified": 5905}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 180 of 180 eligible samples. 0 violated the rule.
Value: `{"eligible": 180, "verified": 180}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 73 of 73 eligible samples. 0 violated the rule.
Value: `{"eligible": 73, "verified": 73}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2317 of 2317 eligible samples. 0 violated the rule.
Value: `{"eligible": 2317, "verified": 2317}`

### F9-04 — Rejection penalty attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 30}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 117, "games": {"asteroid_capitalist": {"count": 28, "median_s": 7.226238, "p95_s": 11.39871}, "blarglike": {"count": 30, "median_s": 4.6792560000000005, "p95_s": 9.126149}, "cavebots": {"count": 29, "median_s": 7.102734, "p95_s": 9.401617}, "off_line": {"count": 30, "median_s": 4.8706035, "p95_s": 8.403893}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": [], "inspected": 5905, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.5.
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6108, "observed_s": 299.6108}, "blarglike": {"fraction": 0.995427220571933, "lifecycle_s": 299.5771, "observed_s": 298.2072}, "cavebots": {"fraction": 1.0, "lifecycle_s": 298.57800000000003, "observed_s": 298.57800000000003}, "off_line": {"fraction": 0.9552774265560976, "lifecycle_s": 299.5892, "observed_s": 286.1908}}`

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.25.
Value: `{"asteroid_capitalist": {"attempts": 10, "fraction": 0.0, "lifecycle_s": 299.6108, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "blarglike": {"attempts": 10, "fraction": 0.0, "lifecycle_s": 299.5771, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "cavebots": {"attempts": 8, "fraction": 0.0, "lifecycle_s": 298.57800000000003, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "off_line": {"attempts": 4, "fraction": 0.026708906729615085, "lifecycle_s": 299.5892, "observed_s": 8.0017, "success_fraction": 0.0, "successful_transitions": 0}}`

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


