# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V8.1f", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.09605749977617699, "errors": [], "expected_aggregate": 0.09605749977617699}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.1e"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 49332, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 11876, "instrumentation_overhead_s": 0.3608889161841944, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 59728972, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12842, "instrumentation_overhead_s": 0.35811180069867987, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 59092401, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12508, "instrumentation_overhead_s": 0.36183107309625484, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 64575361, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12102, "instrumentation_overhead_s": 0.24028187204385176, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 48523159, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5911, "mean_s": 0.06910514785992218, "p95_s": 0.11943, "threshold_s": 0.5}`
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `97310a8ae30d43d0aa6a542dddba991d` at `1.3135s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5911, "mean_s": 0.04596364811368635, "p95_s": 0.066911, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4706, "mean_s": 0.20376643503275235, "p95_s": 0.21669509299681522, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 85 decision boundaries were missed.
Value: `{"attribution": [{"clock": "recorded", "event_id": "9f1078a28d1e4a41b65a3395e50559ff", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_2001_r01_asteroid_capitalist:206", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_2001_r01_asteroid_capitalist:205"}, {"clock": "recorded", "event_id": "1b9b9ccd8fe2492bba5dc96e74942e81", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_2001_r01_asteroid_capitalist:484", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_2001_r01_asteroid_capitalist:483"}, {"clock": "recorded", "event_id": "99242f80bd29476aa050c46a6d1f2964", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_2001_r01_asteroid_capitalist:534", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_2001_r01_asteroid_capitalist:533"}, {"clock": "recorded", "event_id": "a99b909e06404d70935efdbbc48a56e2", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_2001_r01_asteroid_capitalist:605", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_2001_r01_asteroid_capitalist:604"}, {"clock": "recorded", "event_id": "f94a31ab8f45409d8c18835ae052d000", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_2001_r01_asteroid_capitalist:650", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_2001_r01_asteroid_capitalist:649"}, {"clock": "recorded", "event_id": "f21043808fc3463288124fd1afaf856f", "game": "cavebots", "missed": 5, "observation_id": "20261202_2001_r01_cavebots:1", "phase_overlap": {"startup_capture": 5}, "previous_observation_id": "20261202_2001_r01_cavebots:0"}, {"clock": "recorded", "event_id": "2cfee7adabd849c68b0b867a7c758c53", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:33", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:32"}, {"clock": "recorded", "event_id": "e5169af630bb4da9b19912e0da27b9ee", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:64", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:63"}, {"clock": "recorded", "event_id": "3a7bf51fc1084df8b86f891887749a5b", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:72", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:71"}, {"clock": "recorded", "event_id": "e543079703034d62908f071c1e70fd74", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:73", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:72"}, {"clock": "recorded", "event_id": "10c059d72cbe438d9fcf4e61cb597056", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:79", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:78"}, {"clock": "recorded", "event_id": "3781eb5c30b54a13a420199126b46cfe", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:137", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:136"}, {"clock": "recorded", "event_id": "cba834297af2425f86260d726b6f5b9d", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:138", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:137"}, {"clock": "recorded", "event_id": "6cd9ca6851974cfcb5a8b08edb9b7716", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:222", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:221"}, {"clock": "recorded", "event_id": "b88653dd2ee745dc8cd4a69aacdaf677", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:223", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:222"}, {"clock": "recorded", "event_id": "a780b703bdbe41a7af8a1f9e149adaa8", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:251", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:250"}, {"clock": "recorded", "event_id": "9989067b7b294e1ab7dbf8d3717ba486", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:435", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:434"}, {"clock": "recorded", "event_id": "19e05dfa5e9848cbb61a7650a750ff1b", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:545", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:544"}, {"clock": "recorded", "event_id": "af004eb0727849aa950c2f2432e33a35", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:546", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:545"}, {"clock": "recorded", "event_id": "0a99f060d37a43cb946d2b090e670bf6", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:561", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:560"}, {"clock": "recorded", "event_id": "3d441e6ff3f14c6a85a2de7b4b49403f", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:759", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:758"}, {"clock": "recorded", "event_id": "1f351ad05d1a43c5b393d0026b8aaada", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:850", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:849"}, {"clock": "recorded", "event_id": "b3b37dd3b0054afab0c7262c7a835a99", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:860", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:859"}, {"clock": "recorded", "event_id": "d93af9641c924191aee832ef540cdb22", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:889", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:888"}, {"clock": "recorded", "event_id": "93f0101a5637458894d2a4a9164fcd31", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:904", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:903"}, {"clock": "recorded", "event_id": "b3402af4e6974aaab4a4f44503789901", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:908", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:907"}, {"clock": "recorded", "event_id": "af96e45a9cd94b3595cad16e98224e9d", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:912", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:911"}, {"clock": "recorded", "event_id": "f98dd41527da4eadba641c4271242478", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:946", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:945"}, {"clock": "recorded", "event_id": "9cd264bcb0e3401a9ceee0a565b8cd52", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:948", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:947"}, {"clock": "recorded", "event_id": "2932b1df66e040908f31a1ee8a107c94", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:950", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:949"}, {"clock": "recorded", "event_id": "2e8102951a5b4967bc3daeafa0372b32", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:959", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:958"}, {"clock": "recorded", "event_id": "7428baa1553747e192cdc8fcbc258ec5", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:963", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:962"}, {"clock": "recorded", "event_id": "4c50064297564e02984e9da5725fb02e", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:964", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:963"}, {"clock": "recorded", "event_id": "691c5f1649164f149a088ba1956b7b36", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:972", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:971"}, {"clock": "recorded", "event_id": "23e28e71ded34cfc9547b4f1bb060cad", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:978", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:977"}, {"clock": "recorded", "event_id": "411096a3bc804ffa84e06b6fc05e1e40", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:981", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:980"}, {"clock": "recorded", "event_id": "cd75437cbe384d23a820d6e6e8311f46", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:990", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:989"}, {"clock": "recorded", "event_id": "e6c5c2987b2b4a80885548d403c8e422", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1011", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1010"}, {"clock": "recorded", "event_id": "4baceb230d604d228beb945593ac5bcb", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1020", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1019"}, {"clock": "recorded", "event_id": "94593909fbc844c6bc7e654916279d76", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1021", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1020"}, {"clock": "recorded", "event_id": "dd817105e60c4b9994bb2a7e110f217a", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1030", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1029"}, {"clock": "recorded", "event_id": "35e0a0683a1646f09a8b3efda241ae99", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1043", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1042"}, {"clock": "recorded", "event_id": "19482f84a950436c8e0564ca4ee6ac58", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1044", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1043"}, {"clock": "recorded", "event_id": "a34ad8a790a842bfbf51a75227a51f2f", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1050", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1049"}, {"clock": "recorded", "event_id": "a9b3ff52299047f4804150f3cc33510a", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1051", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1050"}, {"clock": "recorded", "event_id": "8a9901a874794a4d82d33348b896cb60", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1053", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1052"}, {"clock": "recorded", "event_id": "e94bae9aa2d2452ea754a9160d35564d", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1061", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1060"}, {"clock": "recorded", "event_id": "cbe9ce401fc74163b15a9c7028efa3f8", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1062", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1061"}, {"clock": "recorded", "event_id": "6e223fd5f00e4fba9e2d9ae03d76bb21", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1063", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1062"}, {"clock": "recorded", "event_id": "0d2b659acd8740ef8a4a5979c7be0966", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1071", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1070"}, {"clock": "recorded", "event_id": "472605f46d884b1eb373a888f60cc48f", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1072", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1071"}, {"clock": "recorded", "event_id": "159dbcdffdc042a4ae94efa831ef5e58", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1107", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1106"}, {"clock": "recorded", "event_id": "e33104573aa84eafb4144bee23eba94d", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1113", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1112"}, {"clock": "recorded", "event_id": "1818925c3dc34742a5eb88cf57f8d357", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1115", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1114"}, {"clock": "recorded", "event_id": "ab961a06b68140c5a97000a1d915719b", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1117", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1116"}, {"clock": "recorded", "event_id": "06646ab00776417b96b8e107808f35d8", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1121", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1120"}, {"clock": "recorded", "event_id": "2bf908b8a0a9452d8051e16b649e92bf", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1123", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1122"}, {"clock": "recorded", "event_id": "b457bb6197824b35815b3cb7514e8301", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1125", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1124"}, {"clock": "recorded", "event_id": "ab450d29a2fa473a96c8ad8c0f264b1a", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1128", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1127"}, {"clock": "recorded", "event_id": "25ade3fdbacf41d784f2fa3957923793", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1133", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1132"}, {"clock": "recorded", "event_id": "d5bef74f732246e9867fafe98700a979", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1134", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1133"}, {"clock": "recorded", "event_id": "e0d95e436fef466fb1e07e7452fac510", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1138", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1137"}, {"clock": "recorded", "event_id": "d9ad117a56084061a197c371712dd923", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1141", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1140"}, {"clock": "recorded", "event_id": "93c293d978c545ae8dcb5cd79b202dfc", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1142", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1141"}, {"clock": "recorded", "event_id": "cd6c80efb1fc4bb7bb43e7acf359a80e", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1147", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1146"}, {"clock": "recorded", "event_id": "3bc6e650dc9d48d08bd966edaf30cdc5", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1148", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1147"}, {"clock": "recorded", "event_id": "d923233403854cd2bcaf2115b79dba27", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1151", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1150"}, {"clock": "recorded", "event_id": "990ca5d0ecdd4d189fcc852726b9a148", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1156", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1155"}, {"clock": "recorded", "event_id": "8fa1abb8e61e4de1a26764f3d7723b8a", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1157", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1156"}, {"clock": "recorded", "event_id": "9ed5d32fe62a45709d46fcad60857341", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1160", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1159"}, {"clock": "recorded", "event_id": "f35948042c564cdabdd7117121ca1762", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1166", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1165"}, {"clock": "recorded", "event_id": "842cfc1e63d6467598463e912118e87c", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1170", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1169"}, {"clock": "recorded", "event_id": "e29bd660b53d441d8d2e65da1d81b161", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1172", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1171"}, {"clock": "recorded", "event_id": "3f30947ceaa0403da388e5bc66e27294", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1173", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1172"}, {"clock": "recorded", "event_id": "3e610862523442eea909a00b93775292", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1174", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1173"}, {"clock": "recorded", "event_id": "4afee9f65b5b4cb5b48f603a7e8527b3", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1176", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1175"}, {"clock": "recorded", "event_id": "9a982668d92e4618ac6643749ac03045", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1177", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1176"}, {"clock": "recorded", "event_id": "01173d5771274146ad09d296024fecda", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1178", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1177"}, {"clock": "recorded", "event_id": "2401f79246634278af9087f3c4784133", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1179", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1178"}, {"clock": "recorded", "event_id": "a732af35a4a84f04821a6a221ed26aa0", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1216", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1215"}, {"clock": "recorded", "event_id": "0043d8fe07a94ec2903527e4ae56d638", "game": "cavebots", "missed": 1, "observation_id": "20261202_2001_r01_cavebots:1372", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_2001_r01_cavebots:1371"}], "count": 85}`
Evidence: `episodes/20261202_2001_r01_asteroid_capitalist/trace.jsonl` event `9f1078a28d1e4a41b65a3395e50559ff` at `41.60129729399341s`.
Evidence: `episodes/20261202_2001_r01_asteroid_capitalist/trace.jsonl` event `1b9b9ccd8fe2492bba5dc96e74942e81` at `97.40124600799754s`.
Evidence: `episodes/20261202_2001_r01_asteroid_capitalist/trace.jsonl` event `99242f80bd29476aa050c46a6d1f2964` at `107.64715657799388s`.
Evidence: `episodes/20261202_2001_r01_asteroid_capitalist/trace.jsonl` event `a99b909e06404d70935efdbbc48a56e2` at `122.0224968239927s`.
Evidence: `episodes/20261202_2001_r01_asteroid_capitalist/trace.jsonl` event `f94a31ab8f45409d8c18835ae052d000` at `131.24055820099602s`.
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `f21043808fc3463288124fd1afaf856f` at `1.4002969729917822s`.
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `2cfee7adabd849c68b0b867a7c758c53` at `8.001048428996s`.
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `e5169af630bb4da9b19912e0da27b9ee` at `14.40121531499608s`.
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `3a7bf51fc1084df8b86f891887749a5b` at `16.201350024988642s`.
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `e543079703034d62908f071c1e70fd74` at `16.60810727799253s`.
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `10c059d72cbe438d9fcf4e61cb597056` at `18.001336224988336s`.
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `3781eb5c30b54a13a420199126b46cfe` at `29.835388524996233s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 0, "parse_failures": 33}`
Evidence: `episodes/20261202_2001_r01_asteroid_capitalist/trace.jsonl` event `fb8d7d71e9044b4aa5c3247735910537` at `300.5911998359952s`.
Evidence: `episodes/20261202_2001_r01_asteroid_capitalist/trace.jsonl` event `8b372c6dcfb94c53b7d18814ba1d24ff` at `300.59140913900046s`.
Evidence: `episodes/20261202_2001_r01_asteroid_capitalist/trace.jsonl` event `52a2dd3847904d72bd355fa7c88f8f1a` at `300.5914337349968s`.
Evidence: `episodes/20261202_2001_r01_asteroid_capitalist/trace.jsonl` event `855832e554f44bf49726b241bbc54e6b` at `300.591457439994s`.
Evidence: `episodes/20261202_2001_r01_asteroid_capitalist/trace.jsonl` event `04c4f1d8a17148f0a713b77a588b4260` at `300.5919735399948s`.
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `4b5b468eab17444c94b528ada7ae701c` at `300.3207282569929s`.
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `8a75f724e1f444edad115a42a525f92a` at `300.32084654900245s`.
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `3b4863c791984fd3a8c3e55b92646a6d` at `300.3208654039918s`.
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `c858ffca62344a40b1808f857ae6ffab` at `300.32088453999313s`.
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `f0918c0df37244638e658d60d855e106` at `300.3209036759945s`.
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `24d062488ead49ad8f23a4d3fb08dfbf` at `300.3209220409917s`.
Evidence: `episodes/20261202_2001_r01_cavebots/trace.jsonl` event `c8298b15b6724c64a64bdd80b77f8442` at `300.3209397539904s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 85, "requests": 121, "responses": 121, "unmatched": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 1494, "lifecycle_samples": 1494, "recovery": {"confirmed_lifecycle_dispatches": 6, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 3, "restart_attempts": 3, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 56, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 10, "restart_attempts": 10, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}}, "cavebots": {"decision_count": 1419, "lifecycle_samples": 1419, "recovery": {"confirmed_lifecycle_dispatches": 5, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 5, "restart_attempts": 5, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 7, "failed_lifecycle_dispatches": 1, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 4, "restart_attempts": 4, "start_attempts": 3, "successful_transitions": 0, "transitions": 4}}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 879, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1494, "cpu_suppressed_by_lifecycle": 22, "dispatched_actions": 1134, "effective_actions": 879, "physical_inputs": 2537, "selected_decisions": 1470}, "blarglike": {"completed_actions": 1503, "completed_without_physical_dispatch": 53, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 89, "dispatched_actions": 1461, "effective_actions": 1503, "physical_inputs": 2922, "selected_decisions": 1394}, "cavebots": {"completed_actions": 638, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1418, "cpu_suppressed_by_lifecycle": 21, "dispatched_actions": 1253, "effective_actions": 638, "physical_inputs": 3398, "selected_decisions": 1398}, "off_line": {"completed_actions": 918, "completed_without_physical_dispatch": 4, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 43, "dispatched_actions": 914, "effective_actions": 918, "physical_inputs": 2932, "selected_decisions": 1449}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5911 of 5911 eligible samples. 0 violated the rule.
Value: `{"eligible": 5911, "verified": 5911}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 135 of 135 eligible samples. 0 violated the rule.
Value: `{"eligible": 135, "verified": 135}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 52 of 52 eligible samples. 0 violated the rule.
Value: `{"eligible": 52, "verified": 52}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2380 of 2380 eligible samples. 0 violated the rule.
Value: `{"eligible": 2380, "verified": 2380}`

### F9-04 — Rejection penalty attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 25}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 118, "games": {"asteroid_capitalist": {"count": 30, "median_s": 5.0136210000000005, "p95_s": 9.231946}, "blarglike": {"count": 29, "median_s": 4.988813, "p95_s": 11.027665}, "cavebots": {"count": 29, "median_s": 4.891329, "p95_s": 8.983022}, "off_line": {"count": 30, "median_s": 4.2564125, "p95_s": 7.058082}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": [], "inspected": 5911, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.5.
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6457, "observed_s": 299.6457}, "blarglike": {"fraction": 0.9954707505026843, "lifecycle_s": 299.5419, "observed_s": 298.1852}, "cavebots": {"fraction": 1.0, "lifecycle_s": 298.57390000000004, "observed_s": 298.57390000000004}, "off_line": {"fraction": 0.9466008464506481, "lifecycle_s": 299.60400000000004, "observed_s": 283.60540000000003}}`

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.25.
Value: `{"asteroid_capitalist": {"attempts": 3, "fraction": 0.0, "lifecycle_s": 299.6457, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "blarglike": {"attempts": 10, "fraction": 0.0, "lifecycle_s": 299.5419, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "cavebots": {"attempts": 5, "fraction": 0.0, "lifecycle_s": 298.57390000000004, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "off_line": {"attempts": 4, "fraction": 0.03138075593116246, "lifecycle_s": 299.60400000000004, "observed_s": 9.4018, "success_fraction": 0.0, "successful_transitions": 0}}`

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


