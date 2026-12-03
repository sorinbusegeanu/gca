# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.1", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: FAIL
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Score normalization or aggregate does not match official calculation.
Value: `{"aggregate": 0.088297, "errors": [{"aggregate": 0.088297, "expected_aggregate": 0.08829739140893073, "issue": "benchmark aggregate mismatch"}], "expected_aggregate": 0.08829739140893073, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.8"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 56569, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 24562324, "dropped": 0, "dropped_essential": 0, "events": 13430, "flush_complete": true, "flush_duration_s": 9.202302317135036e-05, "instrumentation_overhead_s": 0.5887954989739228, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 160, "saturation": 0, "serialization_s": 0.35200363889453, "trace_bytes": 24562324, "write_errors": 0, "writer_busy_s": 0.920637584029464, "writer_terminated": true, "written": 13430}, {"bytes_written": 21608177, "dropped": 0, "dropped_essential": 0, "events": 14001, "flush_complete": true, "flush_duration_s": 7.227598689496517e-05, "instrumentation_overhead_s": 0.5201902014960069, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 191, "saturation": 0, "serialization_s": 0.3164107227057684, "trace_bytes": 21608177, "write_errors": 0, "writer_busy_s": 0.788495181419421, "writer_terminated": true, "written": 14001}, {"bytes_written": 24841045, "dropped": 0, "dropped_essential": 0, "events": 14187, "flush_complete": true, "flush_duration_s": 9.004899766296148e-05, "instrumentation_overhead_s": 0.6090288566192612, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 109, "saturation": 0, "serialization_s": 0.3585243342386093, "trace_bytes": 24841045, "write_errors": 0, "writer_busy_s": 1.2472592771518975, "writer_terminated": true, "written": 14187}, {"bytes_written": 23649445, "dropped": 0, "dropped_essential": 0, "events": 14947, "flush_complete": true, "flush_duration_s": 8.063198765739799e-05, "instrumentation_overhead_s": 0.5141036172572058, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 128, "saturation": 0, "serialization_s": 0.27846095376298763, "trace_bytes": 23649445, "write_errors": 0, "writer_busy_s": 0.7015576096018776, "writer_terminated": true, "written": 14947}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5923, "mean_s": 0.049880013844335644, "p95_s": 0.097709, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5923, "mean_s": 0.012650461590410266, "p95_s": 0.014188, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5486, "mean_s": 0.2532899984820823, "p95_s": 0.30005450153839774, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 73 decision boundaries were missed.
Value: `{"attribution": [{"clock": "recorded", "event_id": "4e9802344ec140faa352e1e9e43778ba", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1242", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1241"}, {"clock": "recorded", "event_id": "4fa458570d1f41b49b499ed4bbeede86", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1243", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1242"}, {"clock": "recorded", "event_id": "643b5338da784e55b4bd5feb0071514a", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1245", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1244"}, {"clock": "recorded", "event_id": "e73aa5f0d287420fab5804cfaa913bb1", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1246", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1245"}, {"clock": "recorded", "event_id": "59f3198f2d1e43c4a3d7b01b93e2052e", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1247", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1246"}, {"clock": "recorded", "event_id": "99b2312790ca455bacea9b722989d9fb", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1249", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1248"}, {"clock": "recorded", "event_id": "d6053a366db84cbf8751c7cab07b23e4", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1250", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1249"}, {"clock": "recorded", "event_id": "651e83ce61284d338d34019eb999b26a", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1251", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1250"}, {"clock": "recorded", "event_id": "1bbf4b33a9bd47709453740e4d174b30", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1252", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1251"}, {"clock": "recorded", "event_id": "64b2827c86ea44b4bbc26a62fc6eae86", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1253", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1252"}, {"clock": "recorded", "event_id": "1b4b67c3544f450a9c6b46ecd5940f74", "game": "cavebots", "missed": 2, "observation_id": "20261203_1738_r01_cavebots:1254", "phase_overlap": {"decision": 2}, "previous_observation_id": "20261203_1738_r01_cavebots:1253"}, {"clock": "recorded", "event_id": "1188df75b0fc4bd5a40a211b830b707e", "game": "cavebots", "missed": 2, "observation_id": "20261203_1738_r01_cavebots:1255", "phase_overlap": {"decision": 2}, "previous_observation_id": "20261203_1738_r01_cavebots:1254"}, {"clock": "recorded", "event_id": "647fb39a7bc9432f9dcfc12db1534a23", "game": "cavebots", "missed": 2, "observation_id": "20261203_1738_r01_cavebots:1256", "phase_overlap": {"decision": 2}, "previous_observation_id": "20261203_1738_r01_cavebots:1255"}, {"clock": "recorded", "event_id": "6bc09058da474e2ba45c81d534658311", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1257", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1256"}, {"clock": "recorded", "event_id": "8982b2ec783e472cb68247f3a86fc85d", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1258", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1257"}, {"clock": "recorded", "event_id": "ecd08e02ec1d496f8707dac68f9d4ee1", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1278", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1277"}, {"clock": "recorded", "event_id": "b78c0420df8e41dbbba54b239d1986c9", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1283", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1282"}, {"clock": "recorded", "event_id": "57c5ad61646d4fdba08d35ec1a887964", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1284", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1283"}, {"clock": "recorded", "event_id": "47d0dd247890455a92d86a8938a43ebf", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1285", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1284"}, {"clock": "recorded", "event_id": "56317827f5104841acd94f34d1f498fd", "game": "cavebots", "missed": 2, "observation_id": "20261203_1738_r01_cavebots:1297", "phase_overlap": {"decision": 2}, "previous_observation_id": "20261203_1738_r01_cavebots:1296"}, {"clock": "recorded", "event_id": "133bfdd2c66048679433bcb89c9f8e42", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1298", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1297"}, {"clock": "recorded", "event_id": "f23c35ba7ae94455a3775150b364d8f3", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1299", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1298"}, {"clock": "recorded", "event_id": "d37ebc9e99f4424590542cbc4041e86d", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1300", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1299"}, {"clock": "recorded", "event_id": "d83101e686ca406facf141527ffa155c", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1318", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1317"}, {"clock": "recorded", "event_id": "920673570e194467a49ac266354a8426", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1319", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1318"}, {"clock": "recorded", "event_id": "70c8ab23f495483d92dc40be429f37b1", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1320", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1319"}, {"clock": "recorded", "event_id": "a471e6cd614d49be8c5d4765571dff03", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1321", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1320"}, {"clock": "recorded", "event_id": "1c736d8755d14cfe9829e87556cb2b12", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1322", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1321"}, {"clock": "recorded", "event_id": "c0dfd050804d42c8aa062fbab54d85bc", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1323", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1322"}, {"clock": "recorded", "event_id": "52c11ccb96914b4aa97ae12c26317ab0", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1326", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1325"}, {"clock": "recorded", "event_id": "e9937af19bee48fea7413a0ee30d6dff", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1332", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1331"}, {"clock": "recorded", "event_id": "b426d9135c5e44188218d8e9903fbf25", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1333", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1332"}, {"clock": "recorded", "event_id": "d0f73047b464494ea7944b2bfac647a5", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1334", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1333"}, {"clock": "recorded", "event_id": "bd57b2f94c144ae2ba6f801afa62c4ba", "game": "cavebots", "missed": 2, "observation_id": "20261203_1738_r01_cavebots:1335", "phase_overlap": {"decision": 2}, "previous_observation_id": "20261203_1738_r01_cavebots:1334"}, {"clock": "recorded", "event_id": "717b9c1a92dc40f4be981a01c6e6fed5", "game": "cavebots", "missed": 2, "observation_id": "20261203_1738_r01_cavebots:1336", "phase_overlap": {"decision": 2}, "previous_observation_id": "20261203_1738_r01_cavebots:1335"}, {"clock": "recorded", "event_id": "41263f370dd54443b52588845eaf3bea", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1337", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1336"}, {"clock": "recorded", "event_id": "c7638d7769c545758301003b54cbd1f3", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1338", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1337"}, {"clock": "recorded", "event_id": "198d17c0168a42a8964aad82fbc09068", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1344", "phase_overlap": {"decision + steady_capture": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1343"}, {"clock": "recorded", "event_id": "e473fca6bf4e4035aed64a412caf5d62", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1345", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1344"}, {"clock": "recorded", "event_id": "ef8f2d9fdf5944bcb2061cd0df9b3008", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1346", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1345"}, {"clock": "recorded", "event_id": "74bb1b48194f4d03a654574f6c27dc37", "game": "cavebots", "missed": 2, "observation_id": "20261203_1738_r01_cavebots:1347", "phase_overlap": {"decision": 2}, "previous_observation_id": "20261203_1738_r01_cavebots:1346"}, {"clock": "recorded", "event_id": "3ab61f77498e45bbb498deddc925b63b", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1348", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1347"}, {"clock": "recorded", "event_id": "b4e8d0aa58dd4aedaaff366058ee1535", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1349", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1348"}, {"clock": "recorded", "event_id": "a52921e131c344ebb80d02fc72207536", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1350", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1349"}, {"clock": "recorded", "event_id": "d04315cd56dc4d6eb21994638050e063", "game": "cavebots", "missed": 2, "observation_id": "20261203_1738_r01_cavebots:1351", "phase_overlap": {"decision": 2}, "previous_observation_id": "20261203_1738_r01_cavebots:1350"}, {"clock": "recorded", "event_id": "5d31a80de2ae4826994db5056bf95148", "game": "cavebots", "missed": 2, "observation_id": "20261203_1738_r01_cavebots:1352", "phase_overlap": {"decision": 2}, "previous_observation_id": "20261203_1738_r01_cavebots:1351"}, {"clock": "recorded", "event_id": "2a100e23c613449b9765e7ee94897305", "game": "cavebots", "missed": 2, "observation_id": "20261203_1738_r01_cavebots:1353", "phase_overlap": {"decision": 2}, "previous_observation_id": "20261203_1738_r01_cavebots:1352"}, {"clock": "recorded", "event_id": "ef536322e28146ba8b254a21ebeedc9e", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1354", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1353"}, {"clock": "recorded", "event_id": "c489be2c8ce3407994e5ad5661b37032", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1355", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1354"}, {"clock": "recorded", "event_id": "72b631770e254cd8ae8fd7ee103e11e4", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1356", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1355"}, {"clock": "recorded", "event_id": "5e58c6a641c44a57a237112c7c603a6b", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1358", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1357"}, {"clock": "recorded", "event_id": "208de2caf5974befadf87c42dbb6004b", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1359", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1358"}, {"clock": "recorded", "event_id": "fa8e7dd4f0b7424584e3cf5bd70c4d35", "game": "cavebots", "missed": 2, "observation_id": "20261203_1738_r01_cavebots:1360", "phase_overlap": {"decision": 2}, "previous_observation_id": "20261203_1738_r01_cavebots:1359"}, {"clock": "recorded", "event_id": "561e97fc99dc4557a59824dd589c25db", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1363", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1362"}, {"clock": "recorded", "event_id": "6f370a00991c4cd9956e3492a63db2c0", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1365", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1364"}, {"clock": "recorded", "event_id": "089df6844d2940a299c086061fdf512d", "game": "cavebots", "missed": 1, "observation_id": "20261203_1738_r01_cavebots:1366", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1738_r01_cavebots:1365"}, {"clock": "recorded", "event_id": "9e189514424d4a6ebeb12796a4d23eb0", "game": "cavebots", "missed": 2, "observation_id": "20261203_1738_r01_cavebots:1367", "phase_overlap": {"decision": 2}, "previous_observation_id": "20261203_1738_r01_cavebots:1366"}, {"clock": "recorded", "event_id": "64615a04a4214e89be5ff2e045e68c7b", "game": "cavebots", "missed": 2, "observation_id": "20261203_1738_r01_cavebots:1368", "phase_overlap": {"decision": 2}, "previous_observation_id": "20261203_1738_r01_cavebots:1367"}, {"clock": "recorded", "event_id": "436db96ebe134e1997a6bbff75e7e0e5", "game": "cavebots", "missed": 2, "observation_id": "20261203_1738_r01_cavebots:1369", "phase_overlap": {"decision": 2}, "previous_observation_id": "20261203_1738_r01_cavebots:1368"}], "count": 73}`
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `4e9802344ec140faa352e1e9e43778ba` at `248.80204650000087s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `4fa458570d1f41b49b499ed4bbeede86` at `249.21214232299826s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `643b5338da784e55b4bd5feb0071514a` at `249.80234251799993s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `e73aa5f0d287420fab5804cfaa913bb1` at `250.20062966199475s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `59f3198f2d1e43c4a3d7b01b93e2052e` at `250.6015056599863s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `99b2312790ca455bacea9b722989d9fb` at `251.2126558010059s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `d6053a366db84cbf8751c7cab07b23e4` at `251.6019859329972s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `651e83ce61284d338d34019eb999b26a` at `252.00217159398017s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `1bbf4b33a9bd47709453740e4d174b30` at `252.40110979098245s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `64b2827c86ea44b4bbc26a62fc6eae86` at `252.80086330900667s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `1b4b67c3544f450a9c6b46ecd5940f74` at `253.41155894400435s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `1188df75b0fc4bd5a40a211b830b707e` at `254.00060405599652s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 1, "parse_failures": 14}`
Evidence: `episodes/20261203_1738_r01_off_line/trace.jsonl` event `6a2c413e931d47b3ba5b3c01aa294bf9` at `300.36468578100903s`.
Evidence: `episodes/20261203_1738_r01_blarglike/trace.jsonl` event `a17efdf681c8414cacd64e038cdf6191` at `300.49770417800755s`.
Evidence: `episodes/20261203_1738_r01_blarglike/trace.jsonl` event `563d7095ab3649a88a428595d4fa3611` at `300.49887044000207s`.
Evidence: `episodes/20261203_1738_r01_blarglike/trace.jsonl` event `7a417b33171446c08d13b47636399e22` at `300.4990131680097s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `6d9279fec1344c41bf69a084597ad4df` at `301.6705787469982s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `3e99772c5c944e06bd869952f0e22cd2` at `301.67062708799494s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `eb5b54c741bd4d16a56170ed19d7a9c5` at `301.670723238989s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `9a4a6149dd5f475b94015c3bc692082c` at `301.67081728499033s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `7a1e58612cec4b4aa9fb4d7d3ec9f0e8` at `301.67116048999014s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `7d1e1e04d26149c5bcfc2124a1d5f64b` at `301.6712608789967s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `246c573a99c74787b2f2232e27447b09` at `301.67135336299543s`.
Evidence: `episodes/20261203_1738_r01_cavebots/trace.jsonl` event `f51477dacf474b098d1a8e8ae87faca5` at `301.67144499497954s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 87, "requests": 106, "responses": 106, "unmatched": 0}`

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "owner_conflicts": 0}`

### R-09 — Action starvation: INSUFFICIENT_EVIDENCE
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-10 — Lifecycle ownership: INSUFFICIENT_EVIDENCE
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "cavebots": {"decision_count": 1426, "lifecycle_samples": 1426, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 1271, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1471, "effective_actions": 1271, "physical_inputs": 3731, "selected_decisions": 1498}, "blarglike": {"completed_actions": 1492, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1492, "effective_actions": 1492, "physical_inputs": 2984, "selected_decisions": 1493}, "cavebots": {"completed_actions": 864, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1380, "effective_actions": 864, "physical_inputs": 4338, "selected_decisions": 1426}, "off_line": {"completed_actions": 1140, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1140, "effective_actions": 1140, "physical_inputs": 5484, "selected_decisions": 1481}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5923 of 5923 eligible samples. 0 violated the rule.
Value: `{"eligible": 5923, "verified": 5923}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 87 of 87 eligible samples. 0 violated the rule.
Value: `{"eligible": 87, "verified": 87}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 1 of 1 eligible samples. 0 violated the rule.
Value: `{"eligible": 1, "verified": 1}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2707 of 2707 eligible samples. 0 violated the rule.
Value: `{"eligible": 2707, "verified": 2707}`

### F9-04 — Rejection penalty attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 22}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 101, "games": {"asteroid_capitalist": {"count": 24, "median_s": 3.9984025, "p95_s": 22.491388}, "blarglike": {"count": 28, "median_s": 6.1047934999999995, "p95_s": 10.651386}, "cavebots": {"count": 27, "median_s": 5.226378, "p95_s": 11.069029}, "off_line": {"count": 23, "median_s": 2.924409, "p95_s": 25.38709}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": [], "inspected": 400, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.500; success >= 0.200 after 3 attempts).
Value: `{"asteroid_capitalist": {"fraction": 0.3431276735504751, "lifecycle_s": 299.60159999999996, "observed_s": 102.80160000000001}, "blarglike": {"fraction": 0.9953321125953855, "lifecycle_s": 299.60020000000003, "observed_s": 298.2017}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.60139999999996, "observed_s": 299.60139999999996}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.6021999999999, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.402/299.602s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60159999999996, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60020000000003, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60139999999996, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859820789032925, "lifecycle_s": 299.6021999999999, "observed_s": 295.40239999999994, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 18, "cues": 22, "unattributed": 18, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: INSUFFICIENT_EVIDENCE
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{}`

### V82-01 — Indicator discovery and objective association: WARNING
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 0/0.
Value: `{"discovery_events": 0, "invalid": 0}`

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

### V82-08 — Evaluator isolation: INSUFFICIENT_EVIDENCE
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 0}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 1190}`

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
| F7-03 | Screenshot capture latency | Covered | R-01 | PASS |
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
| B-04 | Score validity and normalization | Covered | B-03 | FAIL |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | FAIL |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


