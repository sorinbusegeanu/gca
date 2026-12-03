# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V8.1b-control", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.103707589338935, "errors": [], "expected_aggregate": 0.103707589338935}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.1c"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 50836, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 12099, "instrumentation_overhead_s": 0.34751851034525316, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 61814284, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12815, "instrumentation_overhead_s": 0.3499811570509337, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 58990662, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12659, "instrumentation_overhead_s": 0.3576235369546339, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 66189410, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 13259, "instrumentation_overhead_s": 0.25155265419743955, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 52270877, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5887, "mean_s": 0.06850679735009342, "p95_s": 0.11815, "threshold_s": 0.5}`
Evidence: `episodes/20261202_1817_r01_cavebots/trace.jsonl` event `b2562b9643bf493fb529f9fe74d0cf76` at `1.3172s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5887, "mean_s": 0.04588376932223544, "p95_s": 0.066588, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4973, "mean_s": 0.20451468354804897, "p95_s": 0.2166603930090787, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 109 decision boundaries were missed.
Value: `{"attribution": [{"clock": "recorded", "event_id": "605f762f552144ca9305e1e52bb38649", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1817_r01_asteroid_capitalist:101", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1817_r01_asteroid_capitalist:100"}, {"clock": "recorded", "event_id": "c37b313606244eef92042aa3fb0a0121", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1817_r01_asteroid_capitalist:239", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1817_r01_asteroid_capitalist:238"}, {"clock": "recorded", "event_id": "0c4e9b55b2464c3c9a3905363744430a", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1817_r01_asteroid_capitalist:1120", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_asteroid_capitalist:1119"}, {"clock": "recorded", "event_id": "23d3d448106149cc8a1789e0e0250211", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1817_r01_asteroid_capitalist:1489", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_asteroid_capitalist:1488"}, {"clock": "recorded", "event_id": "efcab1647532454c81d95fd57a4f9b7b", "game": "cavebots", "missed": 5, "observation_id": "20261202_1817_r01_cavebots:1", "phase_overlap": {"startup_capture": 5}, "previous_observation_id": "20261202_1817_r01_cavebots:0"}, {"clock": "recorded", "event_id": "f0d952f9f0954c4d891e55d1e8c74a4e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:15", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:14"}, {"clock": "recorded", "event_id": "8faa68479bd846519450a3ce50997e5e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:17", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:16"}, {"clock": "recorded", "event_id": "b6d9144c4d934b44aca3deaa94979eea", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:73", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:72"}, {"clock": "recorded", "event_id": "477679ef125447aa9179b86b8516ea9b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:84", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:83"}, {"clock": "recorded", "event_id": "36cb01c18b9f41feb2469f7a2b0057a1", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:97", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:96"}, {"clock": "recorded", "event_id": "7c357dce7e79460db6ffdc1fe66f180a", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:290", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:289"}, {"clock": "recorded", "event_id": "0c6d76b3333e4a7597762ffcb41e609b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:337", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:336"}, {"clock": "recorded", "event_id": "07aa2596309a446f8ebec4e432d28fc8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:345", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:344"}, {"clock": "recorded", "event_id": "64ade44b59e7454bb698a12ed6fadada", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:346", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:345"}, {"clock": "recorded", "event_id": "b7c9b34872994df8b390dca4c1a8bf3e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:347", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:346"}, {"clock": "recorded", "event_id": "9538e38af80a4bb4b598e9cd8e993bc6", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:358", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:357"}, {"clock": "recorded", "event_id": "33db9d48f3b94396b4ce75bbc88a5c81", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:375", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:374"}, {"clock": "recorded", "event_id": "ce497b44c8a64996819d598e1644aa68", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:379", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:378"}, {"clock": "recorded", "event_id": "e6a870c30faa4c539a6d6e2a07b1a839", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:380", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:379"}, {"clock": "recorded", "event_id": "76ee1ea3c69248398a7d8a86fa83b90b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:381", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:380"}, {"clock": "recorded", "event_id": "f0d35ea80a9148a1afd6d47938d69d0a", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:385", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:384"}, {"clock": "recorded", "event_id": "abc498a94ed148548a567292e32f1528", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:390", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:389"}, {"clock": "recorded", "event_id": "5d7c374c70684a7aa675c5ecb1c3031d", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:401", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:400"}, {"clock": "recorded", "event_id": "b820a9fd020044a191e24cf9bee55f59", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:416", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:415"}, {"clock": "recorded", "event_id": "b9ad95c9cd824b2da3c35449a63e8f5e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:429", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:428"}, {"clock": "recorded", "event_id": "fb4a6250b7974773abcfe9d6b1705d5e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:431", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:430"}, {"clock": "recorded", "event_id": "29a3a16fbee54276b5f738e002bd157d", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:432", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:431"}, {"clock": "recorded", "event_id": "a96eefe9573043ad930514f723a5f843", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:439", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:438"}, {"clock": "recorded", "event_id": "3c259135cf0844d280d5de8d8c136238", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:440", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:439"}, {"clock": "recorded", "event_id": "2ff6a04dac5f44a7a50010f026ae0682", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:461", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:460"}, {"clock": "recorded", "event_id": "f8ca5dc6814447f2aea84d589f0aced7", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:490", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:489"}, {"clock": "recorded", "event_id": "16f48e5afc9b43a6b81fb3651ba34625", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:493", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:492"}, {"clock": "recorded", "event_id": "2b3d33851cf44bc79f8e2b57db39ced6", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:494", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:493"}, {"clock": "recorded", "event_id": "023ba1400b9545c29038e938b268a5f5", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:499", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:498"}, {"clock": "recorded", "event_id": "e46a234a115d47c3988cf9a5f15a13e8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:504", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:503"}, {"clock": "recorded", "event_id": "a7984f6b710d49e2b2a6a1f2508b7b06", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:505", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:504"}, {"clock": "recorded", "event_id": "b4a8b722471b4613a2e19705d73559b3", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:507", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:506"}, {"clock": "recorded", "event_id": "ccd22d5efe36414f83ee81f354f0e37b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:508", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:507"}, {"clock": "recorded", "event_id": "c466b4eb03224696986f83b8191eb1d2", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:509", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:508"}, {"clock": "recorded", "event_id": "c45ce86ecf6e42b7b3b8c93069045cc0", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:510", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:509"}, {"clock": "recorded", "event_id": "d5490aceb6134acaae187f6c32fe7ab6", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:511", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:510"}, {"clock": "recorded", "event_id": "12a929423f1c4b9daa4229979cc3e2c8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:513", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:512"}, {"clock": "recorded", "event_id": "b59ae1eddcc141ea84df37045ea198f5", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:515", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:514"}, {"clock": "recorded", "event_id": "ccb60cfa238245bf933bcc4460f5de4c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:518", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:517"}, {"clock": "recorded", "event_id": "1d1b1105a31f4c2eb4d32b86351d23b5", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:521", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:520"}, {"clock": "recorded", "event_id": "45bea09c650f44dc8ccdcf8f241af8d8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:523", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:522"}, {"clock": "recorded", "event_id": "29213dc567634b8d84dfbb771796d2df", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:524", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:523"}, {"clock": "recorded", "event_id": "b78599ebeb7c471faaea1c66d9867741", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:525", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:524"}, {"clock": "recorded", "event_id": "8904a97b4cf34742be68208fd444b4b8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:531", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:530"}, {"clock": "recorded", "event_id": "784f07e065124e8f8f59005775515f50", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:532", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:531"}, {"clock": "recorded", "event_id": "6488f98e7d3e4bee8effdd4af577fdeb", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:534", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:533"}, {"clock": "recorded", "event_id": "be35d98339d34bd4bc191d46214b33dc", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:536", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:535"}, {"clock": "recorded", "event_id": "6494430c1dbb43e38d304138cedfd2ef", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:539", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:538"}, {"clock": "recorded", "event_id": "75d752d748c64e1396f2b3e76a8eb0fb", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:545", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:544"}, {"clock": "recorded", "event_id": "4a2b6594ec80454cae8391b49f6f5222", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:570", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:569"}, {"clock": "recorded", "event_id": "bf9391c159aa4aa3b02af958b9d073ad", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:578", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:577"}, {"clock": "recorded", "event_id": "d654185ed0734a89a1a1522bc9057d22", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:579", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:578"}, {"clock": "recorded", "event_id": "faded330f1854b9b9e2fd6e5b95435ee", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:581", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:580"}, {"clock": "recorded", "event_id": "100c8c9577f34022a4d789cb888a3531", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:592", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:591"}, {"clock": "recorded", "event_id": "76bde9e868354276923075c0776f6b02", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:643", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:642"}, {"clock": "recorded", "event_id": "d2124128c28f46c4b3ce106c483b268a", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:644", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:643"}, {"clock": "recorded", "event_id": "1e06e1542417437fba2b9902c4d2f1b9", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:689", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:688"}, {"clock": "recorded", "event_id": "ce5d8e4c09794b7194fd75ed9d6c27d8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:701", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:700"}, {"clock": "recorded", "event_id": "d43484e5e2504d24951187e554341b49", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:702", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:701"}, {"clock": "recorded", "event_id": "f05e720e32a04c959cc9117159035981", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:707", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:706"}, {"clock": "recorded", "event_id": "3e6c2921233c4b8b83cb70f1c2891476", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:740", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:739"}, {"clock": "recorded", "event_id": "db0cb58e1cd949399a5b0206d28a92ba", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:744", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:743"}, {"clock": "recorded", "event_id": "1d037f5d9adf4cd3bf76f46c7a4e5a1e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:745", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:744"}, {"clock": "recorded", "event_id": "9e0d5890a1524da4b8c7069de9b91615", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:746", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:745"}, {"clock": "recorded", "event_id": "311c32b5b37c40cda40dbba979cbc07b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:747", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:746"}, {"clock": "recorded", "event_id": "e8ddfab5443e41f5ab2041276965346f", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:750", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:749"}, {"clock": "recorded", "event_id": "d8d61eb1155849ff9a825ffebf2533e3", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:753", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:752"}, {"clock": "recorded", "event_id": "09e11094b04d4cbdaf0acd929b343bdc", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:758", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:757"}, {"clock": "recorded", "event_id": "02be483ef347475abc945fcba761604b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:770", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:769"}, {"clock": "recorded", "event_id": "bc996c34bb164a0796c55720c9e797bb", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:796", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:795"}, {"clock": "recorded", "event_id": "f8c837680d0e41739efc18394ca06869", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:849", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:848"}, {"clock": "recorded", "event_id": "7deacb9b8e464f1f83ef9808ef11c5d4", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:862", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:861"}, {"clock": "recorded", "event_id": "efa74064c2c14a6da770f209950ee98e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:867", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:866"}, {"clock": "recorded", "event_id": "887174cdc02742fd80aa06349598f3b6", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:871", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:870"}, {"clock": "recorded", "event_id": "87e27e8d1a1d4fa99ebcfa33c3730777", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:874", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:873"}, {"clock": "recorded", "event_id": "e6e21e0c52804416a76df2be58770ded", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:888", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:887"}, {"clock": "recorded", "event_id": "f206ba9242e840a5b9d77de5232e0142", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:898", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:897"}, {"clock": "recorded", "event_id": "cda90c30115141a1a052fc1a54cc38bd", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:900", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:899"}, {"clock": "recorded", "event_id": "338abf27f84a4be9a65e092247e10989", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1031", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1030"}, {"clock": "recorded", "event_id": "0e6cde0e72a0405989bd336e6a731b60", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1036", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1035"}, {"clock": "recorded", "event_id": "58ea9427ba6c4e74855030e333d6f566", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1038", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1037"}, {"clock": "recorded", "event_id": "0b6192e6a7404a578fa442f68dc4cbbf", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1066", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1065"}, {"clock": "recorded", "event_id": "d46f1aab56074b9db09a263d29414418", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1103", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1102"}, {"clock": "recorded", "event_id": "705c9c62a7f94d4988e98a61acefd31b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1126", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1125"}, {"clock": "recorded", "event_id": "c4623e590ab64ae0ab8aca9f7acb0142", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1127", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1126"}, {"clock": "recorded", "event_id": "8c3e67921d5d442da84fc4c42f5b39ec", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1148", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1147"}, {"clock": "recorded", "event_id": "6b00e345d50445ce8ca8b71788d9e3a3", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1163", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1162"}, {"clock": "recorded", "event_id": "cd1dde00b8fc4ad9bf69f2a43833faa8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1194", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1193"}, {"clock": "recorded", "event_id": "c93f4dea46e049a5ae832119826bc0c0", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1195", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1194"}, {"clock": "recorded", "event_id": "6a0817ef9a3944fdab657b23e9c280c3", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1225", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1224"}, {"clock": "recorded", "event_id": "594e7464b35148128ae395ab4346c58e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1276", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1275"}, {"clock": "recorded", "event_id": "9b04f0f8cb584d389bc0b399e06bd61b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1283", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1282"}, {"clock": "recorded", "event_id": "a3756179e76548f784792dde2b00cc8a", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1285", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1284"}, {"clock": "recorded", "event_id": "06815376d54e40f7a8002221c54d0bd0", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1287", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1286"}, {"clock": "recorded", "event_id": "ebdb79f94de346a3baed88bf1f02a4d8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1313", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1312"}, {"clock": "recorded", "event_id": "44bb3930a4404ff3a43bba808ad60c9e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1321", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1320"}, {"clock": "recorded", "event_id": "ded5550389354ad99e095a4b7626ad28", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1322", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1321"}, {"clock": "recorded", "event_id": "fe0c82834f9e4eb4bcb4fc62cb11ab3e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1331", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1330"}, {"clock": "recorded", "event_id": "c8e1b748c040408f8164cd7a91656e74", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1377", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1376"}, {"clock": "recorded", "event_id": "5e82069fe22649918206b87e5c8a136f", "game": "cavebots", "missed": 1, "observation_id": "20261202_1817_r01_cavebots:1380", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1817_r01_cavebots:1379"}], "count": 109}`
Evidence: `episodes/20261202_1817_r01_asteroid_capitalist/trace.jsonl` event `605f762f552144ca9305e1e52bb38649` at `20.644894700992154s`.
Evidence: `episodes/20261202_1817_r01_asteroid_capitalist/trace.jsonl` event `c37b313606244eef92042aa3fb0a0121` at `48.442913809994934s`.
Evidence: `episodes/20261202_1817_r01_asteroid_capitalist/trace.jsonl` event `0c4e9b55b2464c3c9a3905363744430a` at `224.8443655269948s`.
Evidence: `episodes/20261202_1817_r01_asteroid_capitalist/trace.jsonl` event `23d3d448106149cc8a1789e0e0250211` at `298.84206597799493s`.
Evidence: `episodes/20261202_1817_r01_cavebots/trace.jsonl` event `efcab1647532454c81d95fd57a4f9b7b` at `1.401132676997804s`.
Evidence: `episodes/20261202_1817_r01_cavebots/trace.jsonl` event `f0d952f9f0954c4d891e55d1e8c74a4e` at `4.401037534000352s`.
Evidence: `episodes/20261202_1817_r01_cavebots/trace.jsonl` event `8faa68479bd846519450a3ce50997e5e` at `5.000944845000049s`.
Evidence: `episodes/20261202_1817_r01_cavebots/trace.jsonl` event `b6d9144c4d934b44aca3deaa94979eea` at `16.40148634200159s`.
Evidence: `episodes/20261202_1817_r01_cavebots/trace.jsonl` event `477679ef125447aa9179b86b8516ea9b` at `18.80136283900356s`.
Evidence: `episodes/20261202_1817_r01_cavebots/trace.jsonl` event `36cb01c18b9f41feb2469f7a2b0057a1` at `21.600288283007103s`.
Evidence: `episodes/20261202_1817_r01_cavebots/trace.jsonl` event `7c357dce7e79460db6ffdc1fe66f180a` at `60.432687742009875s`.
Evidence: `episodes/20261202_1817_r01_cavebots/trace.jsonl` event `0c6d76b3333e4a7597762ffcb41e609b` at `70.00540249500773s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 0, "parse_failures": 3}`
Evidence: `episodes/20261202_1817_r01_blarglike/trace.jsonl` event `55f3db66055e4eeebb2329555a840d69` at `300.44647806299326s`.
Evidence: `episodes/20261202_1817_r01_blarglike/trace.jsonl` event `2e5b504167e242e9bc9b957e10915e2a` at `300.4466870749893s`.
Evidence: `episodes/20261202_1817_r01_blarglike/trace.jsonl` event `1753245ef7d845cd82c242f3d2ea1a39` at `300.44682666799054s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 115, "requests": 121, "responses": 121, "unmatched": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 1495, "lifecycle_samples": 1495, "recovery": {"confirmed_lifecycle_dispatches": 8, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 7, "restart_attempts": 7, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 45, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 11, "restart_attempts": 11, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}}, "cavebots": {"decision_count": 1394, "lifecycle_samples": 1394, "recovery": {"confirmed_lifecycle_dispatches": 9, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 9, "restart_attempts": 9, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 5, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 2, "restart_attempts": 1, "start_attempts": 4, "successful_transitions": 0, "transitions": 4}}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 725, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": 38, "dispatched_actions": 1112, "effective_actions": 725, "physical_inputs": 2750, "selected_decisions": 1454}, "blarglike": {"completed_actions": 1485, "completed_without_physical_dispatch": 31, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 77, "dispatched_actions": 1466, "effective_actions": 1485, "physical_inputs": 2932, "selected_decisions": 1408}, "cavebots": {"completed_actions": 531, "completed_without_physical_dispatch": 1, "cpu_opportunities": 1393, "cpu_suppressed_by_lifecycle": 41, "dispatched_actions": 1273, "effective_actions": 531, "physical_inputs": 3512, "selected_decisions": 1353}, "off_line": {"completed_actions": 1155, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 28, "dispatched_actions": 1155, "effective_actions": 1155, "physical_inputs": 3684, "selected_decisions": 1447}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5887 of 5887 eligible samples. 0 violated the rule.
Value: `{"eligible": 5887, "verified": 5887}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 187 of 187 eligible samples. 0 violated the rule.
Value: `{"eligible": 187, "verified": 187}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 74 of 74 eligible samples. 0 violated the rule.
Value: `{"eligible": 74, "verified": 74}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2242 of 2242 eligible samples. 0 violated the rule.
Value: `{"eligible": 2242, "verified": 2242}`

### F9-04 — Rejection penalty attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 24}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 118, "games": {"asteroid_capitalist": {"count": 29, "median_s": 7.704705, "p95_s": 11.419612}, "blarglike": {"count": 30, "median_s": 5.1403155, "p95_s": 9.223449}, "cavebots": {"count": 29, "median_s": 7.21303, "p95_s": 11.199795}, "off_line": {"count": 30, "median_s": 4.380011, "p95_s": 6.346024}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": [], "inspected": 5887, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.5.
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6346, "observed_s": 299.6346}, "blarglike": {"fraction": 0.9954615483481137, "lifecycle_s": 299.55150000000003, "observed_s": 298.192}, "cavebots": {"fraction": 1.0, "lifecycle_s": 298.5921, "observed_s": 298.5921}, "off_line": {"fraction": 0.9813179601798742, "lifecycle_s": 299.58719999999994, "observed_s": 293.99029999999993}}`

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.25.
Value: `{"asteroid_capitalist": {"attempts": 7, "fraction": 0.0, "lifecycle_s": 299.6346, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "blarglike": {"attempts": 11, "fraction": 0.0, "lifecycle_s": 299.55150000000003, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "cavebots": {"attempts": 9, "fraction": 0.0, "lifecycle_s": 298.5921, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "off_line": {"attempts": 2, "fraction": 0.0007253313893250442, "lifecycle_s": 299.58719999999994, "observed_s": 0.21729999999999983, "success_fraction": 0.0, "successful_transitions": 0}}`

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


