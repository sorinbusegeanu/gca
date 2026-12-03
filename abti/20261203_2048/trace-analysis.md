# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.5", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "20261203_2048_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.06382275952672842, "errors": [], "expected_aggregate": 0.06382275952672842, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.8.4"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 74467, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 35792589, "dropped": 0, "dropped_essential": 0, "events": 19470, "flush_complete": true, "flush_duration_s": 0.0001043759984895587, "instrumentation_overhead_s": 1.0809455946728121, "producer_overhead_s": 0.04542383286752738, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 128, "saturation": 0, "serialization_s": 0.6074175565154292, "total_instrumentation_overhead_s": 1.1263694275403395, "trace_bytes": 35792589, "write_errors": 0, "writer_busy_s": 1.8438239596725907, "writer_terminated": true, "written": 19470}, {"bytes_written": 29356849, "dropped": 0, "dropped_essential": 0, "events": 17625, "flush_complete": true, "flush_duration_s": 6.836900138296187e-05, "instrumentation_overhead_s": 0.8553181658789981, "producer_overhead_s": 0.04149952018633485, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 106, "saturation": 0, "serialization_s": 0.5141668130236212, "total_instrumentation_overhead_s": 0.896817686065333, "trace_bytes": 29356849, "write_errors": 0, "writer_busy_s": 1.436280427413294, "writer_terminated": true, "written": 17625}, {"bytes_written": 34356362, "dropped": 0, "dropped_essential": 0, "events": 18327, "flush_complete": true, "flush_duration_s": 7.117399945855141e-05, "instrumentation_overhead_s": 1.0189132447412703, "producer_overhead_s": 0.048331464844523, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 116, "saturation": 0, "serialization_s": 0.5761741802562028, "total_instrumentation_overhead_s": 1.0672447095857933, "trace_bytes": 34356362, "write_errors": 0, "writer_busy_s": 1.7473416754801292, "writer_terminated": true, "written": 18327}, {"bytes_written": 32857213, "dropped": 0, "dropped_essential": 0, "events": 19041, "flush_complete": true, "flush_duration_s": 5.784898530691862e-05, "instrumentation_overhead_s": 0.8226849123311695, "producer_overhead_s": 0.03578648797702044, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 185, "saturation": 0, "serialization_s": 0.4171496967028361, "total_instrumentation_overhead_s": 0.8584714003081899, "trace_bytes": 32857213, "write_errors": 0, "writer_busy_s": 1.3155641906196252, "writer_terminated": true, "written": 19041}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5917, "mean_s": 0.05384985499408484, "p95_s": 0.10141, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5917, "mean_s": 0.01154329812404935, "p95_s": 0.013914, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5345, "mean_s": 0.2688543819027556, "p95_s": 0.3181790097733028, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 79 decision boundaries were missed.
Value: `{"attribution": [{"clock": "recorded", "event_id": "cb9238459f834d96990cf512aea7d053", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1340", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1339"}, {"clock": "recorded", "event_id": "d0905c69f9a64a87b6fa5eb92b189e6a", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1341", "phase_overlap": {"cpu + steady_capture": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1340"}, {"clock": "recorded", "event_id": "6039b67f492f4439a33d7cbc118436c2", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1342", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1341"}, {"clock": "recorded", "event_id": "a592a96b9db04b019d5f21cb8c12bba9", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1343", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1342"}, {"clock": "recorded", "event_id": "d9e991ad7e094f0680d06336d54876fe", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1344", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1343"}, {"clock": "recorded", "event_id": "5893cc4936f748e69f7e644d27d03ecb", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1345", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1344"}, {"clock": "recorded", "event_id": "b9ad10a233d94cdeb94859b4d881634b", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1346", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1345"}, {"clock": "recorded", "event_id": "819888c7eb29437bbf77eef01e8c071c", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1347", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1346"}, {"clock": "recorded", "event_id": "e4e15e3265144df8a547eacef0bcf7ac", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1348", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1347"}, {"clock": "recorded", "event_id": "aa901d20fc504eb49f81e26ea7a3d163", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1349", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1348"}, {"clock": "recorded", "event_id": "faa307a9af214132adc85300c0b12357", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1350", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1349"}, {"clock": "recorded", "event_id": "ffcd4094c283429da8aaab8b666c6574", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1351", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1350"}, {"clock": "recorded", "event_id": "df783c499c3e4399b6386afb67391369", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1352", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1351"}, {"clock": "recorded", "event_id": "5e838b505c2d4434ac911f1b402a3794", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1353", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1352"}, {"clock": "recorded", "event_id": "de7e5d4c243740758447cbac4079162e", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1354", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1353"}, {"clock": "recorded", "event_id": "caed8b7239a84ddcb03245a0d6a1ed41", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1355", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1354"}, {"clock": "recorded", "event_id": "cabf5df734ab46bbbca74e7072ae1eb8", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1356", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1355"}, {"clock": "recorded", "event_id": "68d5e13d5ec6460c8243d838c79efeb6", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1357", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1356"}, {"clock": "recorded", "event_id": "1fca1666129047a9a6e03c5d300fa3ff", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1358", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1357"}, {"clock": "recorded", "event_id": "b870321707ed447dba55d14890f6c352", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1359", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1358"}, {"clock": "recorded", "event_id": "e4991f80d7de477f863791f7a7f0b922", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1360", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1359"}, {"clock": "recorded", "event_id": "fa5d004fa99b413ab8eccd7513cd55d0", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1361", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1360"}, {"clock": "recorded", "event_id": "05766095814a4f5b89a1b629d5916809", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1362", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1361"}, {"clock": "recorded", "event_id": "f5cf2ea0c98f4885a0a74c0aefc0d210", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1363", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1362"}, {"clock": "recorded", "event_id": "74fafb4f9e094b7d8ce5f7b9840cbacf", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1364", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1363"}, {"clock": "recorded", "event_id": "0bbfea68dcc74f2bbf2ff797fa809627", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1365", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1364"}, {"clock": "recorded", "event_id": "b7369b186537460eb1235e663c2649d3", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1366", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1365"}, {"clock": "recorded", "event_id": "10d1ef9bf66c453db2e511cac741662b", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1367", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1366"}, {"clock": "recorded", "event_id": "f771073dfe25458a9e9357656ec9e492", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1368", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1367"}, {"clock": "recorded", "event_id": "f0ffd978ed7e4086a4dc3a863c40c890", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1369", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1368"}, {"clock": "recorded", "event_id": "974df8d0cd9848c3adae90b273ead50e", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1370", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1369"}, {"clock": "recorded", "event_id": "a60f653f2c314cb18340ed1a056cedea", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1371", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1370"}, {"clock": "recorded", "event_id": "c1b5626c54e649a0bc998678254a638e", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1372", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1371"}, {"clock": "recorded", "event_id": "bfe24b37e9da4fb2ac57d55a8873458a", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1373", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1372"}, {"clock": "recorded", "event_id": "d01e1a372c0b46f289d391716b6ec8f1", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1374", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1373"}, {"clock": "recorded", "event_id": "e59365ff9079472e8e58695b4743ce01", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1375", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1374"}, {"clock": "recorded", "event_id": "fd6cf297f4bc4e08b86160ec29824b17", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1376", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1375"}, {"clock": "recorded", "event_id": "a98346ba7f964c54af8f2ad1841f8b73", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1377", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1376"}, {"clock": "recorded", "event_id": "fcdcf7a1e38f4f1f9cd5f3bbc38dc455", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1378", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1377"}, {"clock": "recorded", "event_id": "6a697322b02a4b47801c3f5054ef5034", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1379", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1378"}, {"clock": "recorded", "event_id": "67c3ba5d553744f6be4805c1656846dd", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1380", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1379"}, {"clock": "recorded", "event_id": "485df4bbe4c045cb9447c86e80abdcdb", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1381", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1380"}, {"clock": "recorded", "event_id": "058c843a590a4e508a08089909f2904d", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1382", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1381"}, {"clock": "recorded", "event_id": "e3fb129641c94dc690d143e0b240a967", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1383", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1382"}, {"clock": "recorded", "event_id": "b6150e5d65a843a8868bc119865cf0bf", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1384", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1383"}, {"clock": "recorded", "event_id": "74eb4f5d940146e6823d2cb9f500152e", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1385", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1384"}, {"clock": "recorded", "event_id": "880f431b650a4fd985e3de00b47c4956", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1386", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1385"}, {"clock": "recorded", "event_id": "6c68344238a6459bb6b510be25a98f60", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1387", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1386"}, {"clock": "recorded", "event_id": "6509b7f71b2946bfad0f46a80f083a79", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1388", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1387"}, {"clock": "recorded", "event_id": "e435012d120c4290a06cae5241bf7992", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1389", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1388"}, {"clock": "recorded", "event_id": "e60d862240084294a51419a6e159a8e6", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1390", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1389"}, {"clock": "recorded", "event_id": "b8cc51df2d0f4c5882e579f83d0e1529", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1391", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1390"}, {"clock": "recorded", "event_id": "cfaa7c733fdc4bf4930f7bef7863629f", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1392", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1391"}, {"clock": "recorded", "event_id": "aeeca6d5d741446ca2186c98f9312839", "game": "cavebots", "missed": 2, "observation_id": "20261203_2048_r01_cavebots:1393", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1392"}, {"clock": "recorded", "event_id": "6706cf61607e484e8a3fd36d93835c8b", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1394", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1393"}, {"clock": "recorded", "event_id": "b50b3a56e05f435bbd7b0e24cb7e3b19", "game": "cavebots", "missed": 1, "observation_id": "20261203_2048_r01_cavebots:1395", "phase_overlap": {"cpu + steady_capture": 1}, "previous_observation_id": "20261203_2048_r01_cavebots:1394"}], "count": 79}`
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `cb9238459f834d96990cf512aea7d053` at `268.40156831999775s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `d0905c69f9a64a87b6fa5eb92b189e6a` at `268.8019645769964s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `6039b67f492f4439a33d7cbc118436c2` at `269.22038305702154s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `a592a96b9db04b019d5f21cb8c12bba9` at `269.6009863250074s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `d9e991ad7e094f0680d06336d54876fe` at `270.00300549701205s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `5893cc4936f748e69f7e644d27d03ecb` at `270.40127449299325s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `b9ad10a233d94cdeb94859b4d881634b` at `270.8031740770093s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `819888c7eb29437bbf77eef01e8c071c` at `271.40086199800135s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `e4e15e3265144df8a547eacef0bcf7ac` at `271.82012765301624s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `aa901d20fc504eb49f81e26ea7a3d163` at `272.2014193010109s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `faa307a9af214132adc85300c0b12357` at `272.8019097649958s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `ffcd4094c283429da8aaab8b666c6574` at `273.400298026012s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 0, "parse_failures": 10}`
Evidence: `episodes/20261203_2048_r01_asteroid_capitalist/trace.jsonl` event `c930c9e21e6a4670b6746d08a8c74328` at `300.72063486801926s`.
Evidence: `episodes/20261203_2048_r01_blarglike/trace.jsonl` event `53edac3ad09044448a7892a20a08aab5` at `300.60554410298937s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `26ec3e236adb4cb9bdb797a7bab4d10a` at `301.6109577289899s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `28638c0f91db4f25afcd981bcc41c315` at `301.61100054899s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `06ae8f4f19264864a8bc8eb7ccb66374` at `301.61136136899586s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `ee6beed172204eafbcbb406aee2f3f8d` at `301.611478109s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `713c66635f834a27b8eaeae8b7637e3b` at `301.611555053998s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `6a0f0f794dc141f390d9621e650b9f60` at `301.6115947989747s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `3e722d68fcb642898e851d4a7782def6` at `301.61167173300055s`.
Evidence: `episodes/20261203_2048_r01_cavebots/trace.jsonl` event `550d6914984b4b1593f08b88e5085589` at `301.6118227279803s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 82, "requests": 93, "responses": 93, "unmatched": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "cavebots": {"decision_count": 1420, "lifecycle_samples": 1420, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 1397, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1487, "effective_actions": 1397, "physical_inputs": 3749, "selected_decisions": 1499}, "blarglike": {"completed_actions": 1492, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1493, "effective_actions": 1492, "physical_inputs": 2987, "selected_decisions": 1493}, "cavebots": {"completed_actions": 987, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1395, "effective_actions": 987, "physical_inputs": 5228, "selected_decisions": 1420}, "off_line": {"completed_actions": 964, "completed_without_physical_dispatch": 1, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 963, "effective_actions": 964, "physical_inputs": 4901, "selected_decisions": 1476}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5917 of 5917 eligible samples. 0 violated the rule.
Value: `{"eligible": 5917, "verified": 5917}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 81 of 81 eligible samples. 0 violated the rule.
Value: `{"eligible": 81, "verified": 81}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 5 of 5 eligible samples. 0 violated the rule.
Value: `{"eligible": 5, "verified": 5}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2675 of 2675 eligible samples. 0 violated the rule.
Value: `{"eligible": 2675, "verified": 2675}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 11}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 92, "games": {"asteroid_capitalist": {"count": 24, "median_s": 5.9584165, "p95_s": 18.573558}, "blarglike": {"count": 17, "median_s": 5.982879, "p95_s": 38.49382}, "cavebots": {"count": 23, "median_s": 6.48983, "p95_s": 26.935246}, "off_line": {"count": 28, "median_s": 5.413212, "p95_s": 18.755531}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: FAIL
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": ["evidence/frame_00000005.jpg", "evidence/frame_00000007.jpg", "evidence/frame_00000009.jpg", "evidence/frame_00000011.jpg", "evidence/frame_00000013.jpg", "evidence/frame_00000015.jpg", "evidence/frame_00000017.jpg", "evidence/frame_00000018.jpg", "evidence/frame_00000020.jpg", "evidence/frame_00000022.jpg", "evidence/frame_00000025.jpg", "evidence/frame_00000026.jpg"], "inspected": 5916, "missing_or_invalid": 5516}`
Evidence: `episodes/20261203_2048_r01_asteroid_capitalist/trace.jsonl` event `616ac17c68374fd689b0eb8dc3c3b907` at `1.1309481619973667s`.
Evidence: `episodes/20261203_2048_r01_asteroid_capitalist/trace.jsonl` event `773aea15cb1540db864a57d1a2dc0667` at `1.3264822050114162s`.
Evidence: `episodes/20261203_2048_r01_asteroid_capitalist/trace.jsonl` event `d37591fc4feb451fb94878b3c692a784` at `1.5258750389912166s`.
Evidence: `episodes/20261203_2048_r01_asteroid_capitalist/trace.jsonl` event `d8becafafed843b58e0f28141c28b91b` at `1.7309141030127648s`.
Evidence: `episodes/20261203_2048_r01_asteroid_capitalist/trace.jsonl` event `de5e9878ee9d4b3482fa04d0cafa6f34` at `1.9271651930175722s`.
Evidence: `episodes/20261203_2048_r01_asteroid_capitalist/trace.jsonl` event `e7e3fb6df89a49c385e3d195235b3eea` at `2.127566873008618s`.
Evidence: `episodes/20261203_2048_r01_asteroid_capitalist/trace.jsonl` event `1f2d81258106409d83ac40c4f1d04b12` at `2.330299282009946s`.
Evidence: `episodes/20261203_2048_r01_asteroid_capitalist/trace.jsonl` event `07ee005c03dd4118b0b17974a13c5e2e` at `2.530884847015841s`.
Evidence: `episodes/20261203_2048_r01_asteroid_capitalist/trace.jsonl` event `a0f372e07fca4991b9e5c27ad9c0aaf3` at `2.7415446810191497s`.
Evidence: `episodes/20261203_2048_r01_asteroid_capitalist/trace.jsonl` event `d886a86d2dcb41d29f53660386bd4484` at `2.9291310720145702s`.
Evidence: `episodes/20261203_2048_r01_asteroid_capitalist/trace.jsonl` event `487997c8b86646ce9bf46706bddc0a70` at `3.1512998109974433s`.
Evidence: `episodes/20261203_2048_r01_asteroid_capitalist/trace.jsonl` event `79d5b380513d4414a27ee46807da43ef` at `3.32800877300906s`.

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"20261203_2048_r01_asteroid_capitalist": 21.742055614013225, "20261203_2048_r01_blarglike": 32.99658472498413, "20261203_2048_r01_cavebots": 57.18086629299796, "20261203_2048_r01_off_line": 29.16973254500772}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.500; success >= 0.200 after 3 attempts).
Value: `{"asteroid_capitalist": {"fraction": 0.33115976930581803, "lifecycle_s": 299.6001, "observed_s": 99.2155}, "blarglike": {"fraction": 0.9953287732547487, "lifecycle_s": 299.6001, "observed_s": 298.2006}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.61510000000004, "observed_s": 299.61510000000004}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.6023, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.402/299.602s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6001, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6001, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.61510000000004, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859807484789002, "lifecycle_s": 299.6023, "observed_s": 295.4021, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 3, "cues": 3, "unattributed": 3, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"20261203_2048_r01_asteroid_capitalist": 21.742055614013225, "20261203_2048_r01_blarglike": 32.99658472498413, "20261203_2048_r01_cavebots": 57.18086629299796, "20261203_2048_r01_off_line": 29.16973254500772}`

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
| F1-01 | Primary objective initialized | Covered | F1-01 | PASS |
| F1-02 | Objective updates preserve provenance | Unimplemented | — | — |
| F1-03 | Objective consistency across strategy updates | Unimplemented | — | — |
| F1-04 | Intermediate objectives have observable completion criteria | Unimplemented | — | — |
| F1-05 | Objective changes have supporting evidence | Unimplemented | — | — |
| F1-06 | Completed or obsolete objectives are retired appropriately | Unimplemented | — | — |
| F2-01 | Screenshot availability and integrity | Covered | F2-01 | FAIL |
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
| F9-04 | Penalty applicability and contextual consistency | Not applicable | F9-04 | NOT_APPLICABLE |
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


