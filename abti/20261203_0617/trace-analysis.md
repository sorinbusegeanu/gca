# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V8.1f-run2", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.1174814191867085, "errors": [], "expected_aggregate": 0.1174814191867085}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.1b-control-run2"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 49301, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 12303, "instrumentation_overhead_s": 0.36478420221828856, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 63304067, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12827, "instrumentation_overhead_s": 0.3509627028251998, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 59005267, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 11713, "instrumentation_overhead_s": 0.33887388481525704, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 59306357, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12454, "instrumentation_overhead_s": 0.2451496048597619, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 50050570, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5856, "mean_s": 0.07370237892759562, "p95_s": 0.12486, "threshold_s": 0.5}`
Evidence: `episodes/20261203_0617_r01_cavebots/trace.jsonl` event `9b5cecd82be54454895af99c40829e52` at `1.3193s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5856, "mean_s": 0.04585610706967213, "p95_s": 0.066722, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4678, "mean_s": 0.20557452253725575, "p95_s": 0.21788765100063756, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 140 decision boundaries were missed.
Value: `{"attribution": [{"clock": "recorded", "event_id": "3f1e1d1b3102473ea652b6bc41467d00", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0617_r01_asteroid_capitalist:104", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_asteroid_capitalist:103"}, {"clock": "recorded", "event_id": "9dea4d87b2fc489aa4d0c09f90eb3a3c", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0617_r01_asteroid_capitalist:282", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0617_r01_asteroid_capitalist:281"}, {"clock": "recorded", "event_id": "8a15f8f5f2b345a9bfda8cb802ead1d9", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0617_r01_asteroid_capitalist:375", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0617_r01_asteroid_capitalist:374"}, {"clock": "recorded", "event_id": "fea2677f2a2c4bc28fef58edf8b51197", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0617_r01_asteroid_capitalist:439", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0617_r01_asteroid_capitalist:438"}, {"clock": "recorded", "event_id": "60e0405f061442e1a44656b457f4f679", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0617_r01_asteroid_capitalist:531", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0617_r01_asteroid_capitalist:530"}, {"clock": "recorded", "event_id": "da9dc7085a4c4735aa30b38ca14ebf00", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0617_r01_asteroid_capitalist:678", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0617_r01_asteroid_capitalist:677"}, {"clock": "recorded", "event_id": "408f8d49d872439eb97c100d1cb36624", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0617_r01_asteroid_capitalist:877", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0617_r01_asteroid_capitalist:876"}, {"clock": "recorded", "event_id": "4b43cb9721c24a51a326cf5f1fe9436b", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0617_r01_asteroid_capitalist:927", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0617_r01_asteroid_capitalist:926"}, {"clock": "recorded", "event_id": "1ee58a51ad31425da0e354207939b3e8", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0617_r01_asteroid_capitalist:1034", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0617_r01_asteroid_capitalist:1033"}, {"clock": "recorded", "event_id": "e27896b6781e4b25be00e502d01f8a26", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0617_r01_asteroid_capitalist:1078", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0617_r01_asteroid_capitalist:1077"}, {"clock": "recorded", "event_id": "d40eb7d67659458fb0f3200a9d0cf2e5", "game": "cavebots", "missed": 5, "observation_id": "20261203_0617_r01_cavebots:1", "phase_overlap": {"startup_capture": 5}, "previous_observation_id": "20261203_0617_r01_cavebots:0"}, {"clock": "recorded", "event_id": "dafd98c6e5384cd0b798e438d64fd2b9", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:19", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:18"}, {"clock": "recorded", "event_id": "16d6c828711f4c1081192be0ffb15157", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:23", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:22"}, {"clock": "recorded", "event_id": "57858f5b97d74a799205dbf6350b7ec6", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:38", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:37"}, {"clock": "recorded", "event_id": "5ca4ce8ee1184845b76aaf14c7d27efb", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:58", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:57"}, {"clock": "recorded", "event_id": "4fe6a557a24045c4bde0a2426a11c5fa", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:68", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:67"}, {"clock": "recorded", "event_id": "0a68256e7a164042967bfe4b6ee79ed9", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:73", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:72"}, {"clock": "recorded", "event_id": "08add24e3dd1425593bbb596a25d283e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:84", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:83"}, {"clock": "recorded", "event_id": "572d2b9bc6c64603bf3e0ac784ef98b3", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:90", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:89"}, {"clock": "recorded", "event_id": "c88488b22c794ac9b2214e1440de5755", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:93", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:92"}, {"clock": "recorded", "event_id": "14c6f56534734db197a454bfaac31b94", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:97", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:96"}, {"clock": "recorded", "event_id": "fc55997ca63146d4996950ca440dfa52", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:99", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:98"}, {"clock": "recorded", "event_id": "0a0d41de2d2d45cbb13868ba37547210", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:116", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:115"}, {"clock": "recorded", "event_id": "4ab934917d0f49a7b575f580986ac2dd", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:129", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:128"}, {"clock": "recorded", "event_id": "cfb620ea6b524c1fa279c790a00d0926", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:151", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:150"}, {"clock": "recorded", "event_id": "e38b4070116549b9b8c1ddfb23eb1c4a", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:169", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:168"}, {"clock": "recorded", "event_id": "60ce448f75a24dc3ae49b527dcf2a475", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:182", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:181"}, {"clock": "recorded", "event_id": "f307271a40ce427393d4d7eeafe543b4", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:269", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:268"}, {"clock": "recorded", "event_id": "ee640ce9e16240d58044717a81d503fe", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:286", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:285"}, {"clock": "recorded", "event_id": "1c9be704ec9c4e80a635a95fcd723028", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:295", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:294"}, {"clock": "recorded", "event_id": "9dd07903d5db4d4a851718e508776058", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:335", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:334"}, {"clock": "recorded", "event_id": "9be6980efac84ee98022dd3d03af7990", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:341", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:340"}, {"clock": "recorded", "event_id": "9f71f2437dd24474905c59745b6417e7", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:349", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:348"}, {"clock": "recorded", "event_id": "ed0fa0cb8ac34dc1843b94a479446018", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:373", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:372"}, {"clock": "recorded", "event_id": "233f86f9f34949b49e4db11110b9defa", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:375", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:374"}, {"clock": "recorded", "event_id": "1543fc72d10043b89114e679fa3bf341", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:377", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:376"}, {"clock": "recorded", "event_id": "1600ea0a09cc4f5eacba372cc0a783f1", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:393", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:392"}, {"clock": "recorded", "event_id": "637c1f9e48b849e4aa945902ec808bdc", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:396", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:395"}, {"clock": "recorded", "event_id": "99383027b44c419ea1f9776fcedb27d9", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:398", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:397"}, {"clock": "recorded", "event_id": "5c88e35bdcb5458c85f0e3b61eddf1b7", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:406", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:405"}, {"clock": "recorded", "event_id": "8b0c7ad60a2e4b9e9cab9bcaf4753104", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:414", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:413"}, {"clock": "recorded", "event_id": "fd234dbd21264660876da4b41791a55a", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:427", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:426"}, {"clock": "recorded", "event_id": "43589e5875a74fa68f826111bc14d8ec", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:433", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:432"}, {"clock": "recorded", "event_id": "4e0400e203064af6914d4c2935aa3a1f", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:600", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:599"}, {"clock": "recorded", "event_id": "384767ea5ce54e57bc77f64356967a0a", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:601", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:600"}, {"clock": "recorded", "event_id": "9ead698394e94b13a9ad712571dd8cf0", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:607", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:606"}, {"clock": "recorded", "event_id": "d61517d8d4db4241892fbe4a827f814d", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:611", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:610"}, {"clock": "recorded", "event_id": "65ef26a53f914f1497f4a47f9c97b8f0", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:613", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:612"}, {"clock": "recorded", "event_id": "f0f19863c88644c5bd143b41e6369d20", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:615", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:614"}, {"clock": "recorded", "event_id": "5516154f48c54178809412b36a4c0e41", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:617", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:616"}, {"clock": "recorded", "event_id": "27fca2db6fca4191a7e24e21644b7f0f", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:620", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:619"}, {"clock": "recorded", "event_id": "a068bcf793104a47b712dc70a6666de9", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:622", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:621"}, {"clock": "recorded", "event_id": "ee47f49adfc842ee831c26b497fea75a", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:688", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:687"}, {"clock": "recorded", "event_id": "e279c086b4ce4c489594d19c05d1f31d", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:690", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:689"}, {"clock": "recorded", "event_id": "9449a6e4b9b04ad39eebfce6206f57bb", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:691", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:690"}, {"clock": "recorded", "event_id": "8cf553633c6b494c8af2defd485d96f0", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:699", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:698"}, {"clock": "recorded", "event_id": "4c21c9e890cd43bbb4210fe1169d3323", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:720", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:719"}, {"clock": "recorded", "event_id": "cbf5b6e95288498daff897876f567621", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:725", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:724"}, {"clock": "recorded", "event_id": "c5c3b8bd46024432a2481dd21d44a854", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:728", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:727"}, {"clock": "recorded", "event_id": "a4852c9cf2ad45adb31422ab8ae88dc2", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:731", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:730"}, {"clock": "recorded", "event_id": "4a2c0e869a5143969cf7d0ecff4cc0b5", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:735", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:734"}, {"clock": "recorded", "event_id": "27f47f0baa124ba0b8dacea5fef547ba", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:739", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:738"}, {"clock": "recorded", "event_id": "783f2673447049c48aa585092ee5977a", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:740", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:739"}, {"clock": "recorded", "event_id": "ac1bfbfa9e014b2f87fc24e99a934de7", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:744", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:743"}, {"clock": "recorded", "event_id": "e6abcac907cc4cc4949017daa5e4ede7", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:755", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:754"}, {"clock": "recorded", "event_id": "031faec4c0684cd5af4bce57d9a839d1", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:764", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:763"}, {"clock": "recorded", "event_id": "de4e830325ec4ccc95519041c2636ea1", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:768", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:767"}, {"clock": "recorded", "event_id": "eb2ef01bcccd496393a949c9f6f20570", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:774", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:773"}, {"clock": "recorded", "event_id": "2508bf7ac09240babdd73646d17862da", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:781", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:780"}, {"clock": "recorded", "event_id": "fe72ccabd48b48c5989564832b9c7bec", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:783", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:782"}, {"clock": "recorded", "event_id": "31b78bea7c5f432c94aa28e468d98eef", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:791", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:790"}, {"clock": "recorded", "event_id": "1fdacb6d418d43b292396201b7a1cd1e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:803", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:802"}, {"clock": "recorded", "event_id": "7e28f02e4a464c81b037201c214e950c", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:806", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:805"}, {"clock": "recorded", "event_id": "095ea7ef90564ba4a6e6c6d25d599a13", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:807", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:806"}, {"clock": "recorded", "event_id": "b4311e16b82044348ce083f91d8a2413", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:823", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:822"}, {"clock": "recorded", "event_id": "d5f2c67e4b1d45219f88c2147f78ddb9", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:826", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:825"}, {"clock": "recorded", "event_id": "7d327889ce89436fb19e6f2817153f70", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:827", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:826"}, {"clock": "recorded", "event_id": "1df3aaa32c164de99e393439117f447f", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:838", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:837"}, {"clock": "recorded", "event_id": "ec08b507518c40a5a852be8021bedd8c", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:844", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:843"}, {"clock": "recorded", "event_id": "78f838dd59614b71bc249387b236c35f", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:846", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:845"}, {"clock": "recorded", "event_id": "8ce975b539664432a6f2c7d5b9f46a64", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:849", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:848"}, {"clock": "recorded", "event_id": "90e7d44927e143988786dc55b4ada530", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:850", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:849"}, {"clock": "recorded", "event_id": "3dd63179d9804cf2b87ebb0b99a905df", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:851", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:850"}, {"clock": "recorded", "event_id": "761fc8d3c5114e529a81aff4787d5d16", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:857", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:856"}, {"clock": "recorded", "event_id": "59d5da758ecd42f4b9d8a26c409cc552", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:858", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:857"}, {"clock": "recorded", "event_id": "dc97d40784144b489ff9bb4d55c8ff34", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:861", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:860"}, {"clock": "recorded", "event_id": "3ba185588c0c4f7e9782d1690eec14e7", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:862", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:861"}, {"clock": "recorded", "event_id": "ec7b952cb7544944b5b58639021a11c9", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:864", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:863"}, {"clock": "recorded", "event_id": "30fd93a951e047f1b243db7979908f99", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:865", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:864"}, {"clock": "recorded", "event_id": "656b0caf028145f0b78b4430a95a6d79", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:867", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:866"}, {"clock": "recorded", "event_id": "5d135bcd12e946c5b4be1ea29b13301b", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:868", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:867"}, {"clock": "recorded", "event_id": "9e76cfe7de0648d98e3f870595fdd470", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:871", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:870"}, {"clock": "recorded", "event_id": "67903b0b132f42b289253da0d17fef72", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:874", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:873"}, {"clock": "recorded", "event_id": "fcbd79350dd24be7b2b1c3200521e0f9", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:878", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:877"}, {"clock": "recorded", "event_id": "1fa5a223b59d40d6a9162b5c715e37d3", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:900", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:899"}, {"clock": "recorded", "event_id": "e5122ff6ee8544caa4ad3b06a7c1286d", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:906", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:905"}, {"clock": "recorded", "event_id": "bf5f12e5eed5486c92176c807755956a", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:954", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:953"}, {"clock": "recorded", "event_id": "367793dec9af4faf848fc7321d3ce12b", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:958", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:957"}, {"clock": "recorded", "event_id": "3625d44b681c4393b561c3b1b870b09c", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:960", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:959"}, {"clock": "recorded", "event_id": "16590d59f0d94016b2cae740ef304108", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:969", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:968"}, {"clock": "recorded", "event_id": "ccb4ef50938d4fb3a96ecd22a1ea3c3e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:970", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:969"}, {"clock": "recorded", "event_id": "f562789951f54a8eb90c4f5b87bcd38c", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:971", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:970"}, {"clock": "recorded", "event_id": "8b53e970e71a410797d11686093ad2c2", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:972", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:971"}, {"clock": "recorded", "event_id": "5325d41039cd47da9e5449a3534ed77b", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:973", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:972"}, {"clock": "recorded", "event_id": "b46d2f47bb09433fbaaaf6a645cf6eab", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:975", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:974"}, {"clock": "recorded", "event_id": "4706c2a77449476685fd65e4c6f47800", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:980", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:979"}, {"clock": "recorded", "event_id": "ca10dd8249fb4d6d9f50154d16dfc440", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:981", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:980"}, {"clock": "recorded", "event_id": "93d4f6ff1d8d4865a7c50e9d289b1bb3", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:983", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:982"}, {"clock": "recorded", "event_id": "aacc25797a61474baebfe630471b72d7", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:987", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:986"}, {"clock": "recorded", "event_id": "4dadd18cca674a73b62eb47f09831be6", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1080", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1079"}, {"clock": "recorded", "event_id": "1c093bcdca1f4776a4a89519d2ba0587", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1082", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1081"}, {"clock": "recorded", "event_id": "3fc2a2bb8f634a15885a1a9433d45192", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1093", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1092"}, {"clock": "recorded", "event_id": "cf8726aacc674ca0ad8401eb95216c4f", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1095", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1094"}, {"clock": "recorded", "event_id": "19cc2f1cf25f4fb393c963b284558ece", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1096", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1095"}, {"clock": "recorded", "event_id": "306c5282ca9e4047920d6aaf13218bdf", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1098", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1097"}, {"clock": "recorded", "event_id": "322b31636b614884ae61bc428b15e5aa", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1100", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1099"}, {"clock": "recorded", "event_id": "63ae5ff3d80b4ed09afcaf048fcae1b1", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1104", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1103"}, {"clock": "recorded", "event_id": "d22cbb256d5346b28ea460739fc3560b", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1149", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1148"}, {"clock": "recorded", "event_id": "fda1039a1e9b450aa321a35331b85063", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1156", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1155"}, {"clock": "recorded", "event_id": "bc6e6d335fd84df9857b24a967974921", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1157", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1156"}, {"clock": "recorded", "event_id": "366ba8d8b6ed43728246427e5a897b29", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1158", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1157"}, {"clock": "recorded", "event_id": "5eec9194b9bc4fb995f17a8512b63867", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1165", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1164"}, {"clock": "recorded", "event_id": "2500e5ab30a54e3d8d4d126fb8a9bf50", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1174", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1173"}, {"clock": "recorded", "event_id": "bb57436f38104780b97ac4c43b7337a4", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1179", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1178"}, {"clock": "recorded", "event_id": "24c333c1627b41cd841a958b5fa6e523", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1188", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1187"}, {"clock": "recorded", "event_id": "a33e90e30e8f4a508fa8857cd20c38c6", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1196", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1195"}, {"clock": "recorded", "event_id": "781233a1a7bc42c1a4147820a07eecc8", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1199", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1198"}, {"clock": "recorded", "event_id": "a81d8975d9c941ddb2692121a94ca2c7", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1200", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1199"}, {"clock": "recorded", "event_id": "c2f02253c0a24ef2a2683b4552040833", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1206", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1205"}, {"clock": "recorded", "event_id": "6684bc4c764a47afa5f5107d2d1b4692", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1212", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1211"}, {"clock": "recorded", "event_id": "25022c12839d4d59a471059a855ac622", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1214", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1213"}, {"clock": "recorded", "event_id": "3f596140261b4abc83b01f4a1733ed63", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1215", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1214"}, {"clock": "recorded", "event_id": "340be69088ee4fa79710bda77e56c3e4", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1220", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1219"}, {"clock": "recorded", "event_id": "a361165a33da47f2922bf0d47a772c91", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1227", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1226"}, {"clock": "recorded", "event_id": "9a4a328b525d4ddd8edc6c06594a0370", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1236", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1235"}, {"clock": "recorded", "event_id": "77b78c40865240c8ba3f97d26326aafa", "game": "cavebots", "missed": 1, "observation_id": "20261203_0617_r01_cavebots:1241", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0617_r01_cavebots:1240"}], "count": 140}`
Evidence: `episodes/20261203_0617_r01_asteroid_capitalist/trace.jsonl` event `3f1e1d1b3102473ea652b6bc41467d00` at `21.201114221999887s`.
Evidence: `episodes/20261203_0617_r01_asteroid_capitalist/trace.jsonl` event `9dea4d87b2fc489aa4d0c09f90eb3a3c` at `57.001189739996335s`.
Evidence: `episodes/20261203_0617_r01_asteroid_capitalist/trace.jsonl` event `8a15f8f5f2b345a9bfda8cb802ead1d9` at `75.84293593399343s`.
Evidence: `episodes/20261203_0617_r01_asteroid_capitalist/trace.jsonl` event `fea2677f2a2c4bc28fef58edf8b51197` at `88.84202995299711s`.
Evidence: `episodes/20261203_0617_r01_asteroid_capitalist/trace.jsonl` event `60e0405f061442e1a44656b457f4f679` at `107.4430826260068s`.
Evidence: `episodes/20261203_0617_r01_asteroid_capitalist/trace.jsonl` event `da9dc7085a4c4735aa30b38ca14ebf00` at `137.04351614401094s`.
Evidence: `episodes/20261203_0617_r01_asteroid_capitalist/trace.jsonl` event `408f8d49d872439eb97c100d1cb36624` at `177.04240424899035s`.
Evidence: `episodes/20261203_0617_r01_asteroid_capitalist/trace.jsonl` event `4b43cb9721c24a51a326cf5f1fe9436b` at `187.2471268310037s`.
Evidence: `episodes/20261203_0617_r01_asteroid_capitalist/trace.jsonl` event `1ee58a51ad31425da0e354207939b3e8` at `208.84397212899057s`.
Evidence: `episodes/20261203_0617_r01_asteroid_capitalist/trace.jsonl` event `e27896b6781e4b25be00e502d01f8a26` at `217.80071394098923s`.
Evidence: `episodes/20261203_0617_r01_cavebots/trace.jsonl` event `d40eb7d67659458fb0f3200a9d0cf2e5` at `1.4009570339985657s`.
Evidence: `episodes/20261203_0617_r01_cavebots/trace.jsonl` event `dafd98c6e5384cd0b798e438d64fd2b9` at `5.201923271000851s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 0, "parse_failures": 29}`
Evidence: `episodes/20261203_0617_r01_asteroid_capitalist/trace.jsonl` event `6fb071210e00438ba0eee0693d73f46a` at `300.5924179959984s`.
Evidence: `episodes/20261203_0617_r01_asteroid_capitalist/trace.jsonl` event `4486943f15aa446e9ecb14c0fc6e2220` at `300.59261313200113s`.
Evidence: `episodes/20261203_0617_r01_blarglike/trace.jsonl` event `30ad114b4fa94d9d9107b68542cdd055` at `300.43673659701017s`.
Evidence: `episodes/20261203_0617_r01_cavebots/trace.jsonl` event `ec76a9995b2246adad4715834f8d79e2` at `300.3146154040005s`.
Evidence: `episodes/20261203_0617_r01_cavebots/trace.jsonl` event `0d47e68c16434b418d310ae1813d021c` at `300.31466124000144s`.
Evidence: `episodes/20261203_0617_r01_cavebots/trace.jsonl` event `0df9981caa8f42a4b14e825efa42cfb9` at `300.31468491401756s`.
Evidence: `episodes/20261203_0617_r01_cavebots/trace.jsonl` event `2cd5ae13f5bd4e588cabe31e6da7c85c` at `300.3147080070048s`.
Evidence: `episodes/20261203_0617_r01_cavebots/trace.jsonl` event `1dd950ed966342f199cfdf656cdd00ec` at `300.3147555869946s`.
Evidence: `episodes/20261203_0617_r01_cavebots/trace.jsonl` event `4cecb02dd74d47328164bb68f03c3e2c` at `300.3148420090147s`.
Evidence: `episodes/20261203_0617_r01_cavebots/trace.jsonl` event `964bd957972f4aefab77d5e0f06c0d7d` at `300.31488661299227s`.
Evidence: `episodes/20261203_0617_r01_cavebots/trace.jsonl` event `e416bf1530ee4cde9a2605c9c44ebe8d` at `300.3149093950051s`.
Evidence: `episodes/20261203_0617_r01_cavebots/trace.jsonl` event `7c6bd262c9184134ae0605ec4fb13c4f` at `300.3149763410038s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 87, "requests": 120, "responses": 120, "unmatched": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 1489, "lifecycle_samples": 1489, "recovery": {"confirmed_lifecycle_dispatches": 16, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 8, "restart_attempts": 8, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 73, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 13, "restart_attempts": 13, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}}, "cavebots": {"decision_count": 1369, "lifecycle_samples": 1369, "recovery": {"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 1, "restart_attempts": 1, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 5, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 2, "restart_attempts": 1, "start_attempts": 4, "successful_transitions": 0, "transitions": 4}}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 822, "completed_without_physical_dispatch": 5, "cpu_opportunities": 1489, "cpu_suppressed_by_lifecycle": 74, "dispatched_actions": 1181, "effective_actions": 822, "physical_inputs": 2893, "selected_decisions": 1413}, "blarglike": {"completed_actions": 1501, "completed_without_physical_dispatch": 55, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 114, "dispatched_actions": 1459, "effective_actions": 1501, "physical_inputs": 2918, "selected_decisions": 1373}, "cavebots": {"completed_actions": 732, "completed_without_physical_dispatch": 1, "cpu_opportunities": 1368, "cpu_suppressed_by_lifecycle": 10, "dispatched_actions": 1109, "effective_actions": 732, "physical_inputs": 2966, "selected_decisions": 1359}, "off_line": {"completed_actions": 994, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 26, "dispatched_actions": 994, "effective_actions": 994, "physical_inputs": 3188, "selected_decisions": 1461}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5856 of 5856 eligible samples. 0 violated the rule.
Value: `{"eligible": 5856, "verified": 5856}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 138 of 138 eligible samples. 0 violated the rule.
Value: `{"eligible": 138, "verified": 138}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 54 of 54 eligible samples. 0 violated the rule.
Value: `{"eligible": 54, "verified": 54}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2346 of 2346 eligible samples. 0 violated the rule.
Value: `{"eligible": 2346, "verified": 2346}`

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
Value: `{"deadline_comparisons": 116, "games": {"asteroid_capitalist": {"count": 29, "median_s": 5.435749, "p95_s": 10.220696}, "blarglike": {"count": 29, "median_s": 5.062336, "p95_s": 9.40379}, "cavebots": {"count": 29, "median_s": 6.654856, "p95_s": 10.627948}, "off_line": {"count": 29, "median_s": 4.469422, "p95_s": 6.724422}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": [], "inspected": 5856, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.5.
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.62829999999997, "observed_s": 299.62829999999997}, "blarglike": {"fraction": 0.9955224677839353, "lifecycle_s": 299.54, "observed_s": 298.1988}, "cavebots": {"fraction": 1.0, "lifecycle_s": 298.5824, "observed_s": 298.5824}, "off_line": {"fraction": 0.9612829709557196, "lifecycle_s": 299.60459999999995, "observed_s": 288.00479999999993}}`

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.25.
Value: `{"asteroid_capitalist": {"attempts": 8, "fraction": 0.0, "lifecycle_s": 299.62829999999997, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "blarglike": {"attempts": 13, "fraction": 0.0, "lifecycle_s": 299.54, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "cavebots": {"attempts": 1, "fraction": 0.0, "lifecycle_s": 298.5824, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "off_line": {"attempts": 2, "fraction": 0.02003206893352105, "lifecycle_s": 299.60459999999995, "observed_s": 6.0017, "success_fraction": 0.0, "successful_transitions": 0}}`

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


