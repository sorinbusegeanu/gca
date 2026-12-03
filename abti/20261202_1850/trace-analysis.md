# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V8.1d", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.13057357005123377, "errors": [], "expected_aggregate": 0.13057357005123377}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.1b-control"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 50265, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 12389, "instrumentation_overhead_s": 0.36541093986306805, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 62624212, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12796, "instrumentation_overhead_s": 0.36531804509286303, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 58427505, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12606, "instrumentation_overhead_s": 0.36195538165338803, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 65723463, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12470, "instrumentation_overhead_s": 0.24223835913289804, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 49239320, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5894, "mean_s": 0.06606574024431626, "p95_s": 0.117557, "threshold_s": 0.5}`
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `144b00b190df44b9a9ef0f237f69c2ef` at `1.3026s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5894, "mean_s": 0.045293581947743466, "p95_s": 0.066853, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4776, "mean_s": 0.2043645148631313, "p95_s": 0.21677464999083895, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 102 decision boundaries were missed.
Value: `{"attribution": [{"clock": "recorded", "event_id": "7951f8579e284c12b1fc6e31f555ab0b", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1850_r01_asteroid_capitalist:104", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1850_r01_asteroid_capitalist:103"}, {"clock": "recorded", "event_id": "4a0d7f021a744ba0932013da4f619187", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1850_r01_asteroid_capitalist:126", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1850_r01_asteroid_capitalist:125"}, {"clock": "recorded", "event_id": "a2e30bf1f7ce4bd88fce55e2d19bc0da", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1850_r01_asteroid_capitalist:433", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1850_r01_asteroid_capitalist:432"}, {"clock": "recorded", "event_id": "489c1b9e0a1f450094bce85768c74ba6", "game": "cavebots", "missed": 5, "observation_id": "20261202_1850_r01_cavebots:1", "phase_overlap": {"startup_capture": 5}, "previous_observation_id": "20261202_1850_r01_cavebots:0"}, {"clock": "recorded", "event_id": "85914b3c8f5b4f9fa6b4924831f2801a", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:438", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:437"}, {"clock": "recorded", "event_id": "09035a1fd2824f1a8bd6eadee6b739a8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:440", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:439"}, {"clock": "recorded", "event_id": "f897ff635eed425ead682b11872eef43", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:441", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:440"}, {"clock": "recorded", "event_id": "73b76129fb9a4ffaa01676f4a04b0031", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:449", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:448"}, {"clock": "recorded", "event_id": "9afcbddae7a649baa151fb617f9a6892", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:454", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:453"}, {"clock": "recorded", "event_id": "a371966e1f424fb9999ca0d864c2cd65", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:457", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:456"}, {"clock": "recorded", "event_id": "3c25c97bd15d46ae9bc18d17f4201120", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:468", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:467"}, {"clock": "recorded", "event_id": "5199daf443b64cd9992ac48f25278102", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:600", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:599"}, {"clock": "recorded", "event_id": "4def1ae71704418ea018c181b7fc42a6", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:602", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:601"}, {"clock": "recorded", "event_id": "c1fbe752980343e6af226f2ad4ac5aa3", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:603", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:602"}, {"clock": "recorded", "event_id": "ca2f33a9c10e4df4ab96c333f1c8a8cc", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:608", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:607"}, {"clock": "recorded", "event_id": "064c654dc93c4dfeabb1fb6e38e4d400", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:611", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:610"}, {"clock": "recorded", "event_id": "f04a01d33a284a33af73f5eb14791756", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:649", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:648"}, {"clock": "recorded", "event_id": "cdf92132f6684b5aa7fddc78a34784a2", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:783", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:782"}, {"clock": "recorded", "event_id": "fa827a4d59e642a7a1292b92cb6103c5", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:849", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:848"}, {"clock": "recorded", "event_id": "2702e56765384c399bbf3ebbd421fb6b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:905", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:904"}, {"clock": "recorded", "event_id": "ec0a1661fc094e6595779113f1226626", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:924", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:923"}, {"clock": "recorded", "event_id": "16e19f6fb6e7454a91be7c03b6cb90e0", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:928", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:927"}, {"clock": "recorded", "event_id": "f204a6918b6e4d649bebf87ef50ddaf8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:929", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:928"}, {"clock": "recorded", "event_id": "096b05bbb7a84f22b12a09df3bc4452a", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:939", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:938"}, {"clock": "recorded", "event_id": "1a30869ecf27423a867149cc127fce51", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:944", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:943"}, {"clock": "recorded", "event_id": "3a5461b58f4b4aa896dd235e6224c3ee", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:947", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:946"}, {"clock": "recorded", "event_id": "2e0e1e3f798245c0900852c4335b1c51", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:952", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:951"}, {"clock": "recorded", "event_id": "6f5a52c1b8a047d8adaf33324ff685f6", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1035", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1034"}, {"clock": "recorded", "event_id": "dbb1455f4d274924bfa4010a18a8a024", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1036", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1035"}, {"clock": "recorded", "event_id": "e35c4384b07845e98f8a5a3736aa6f0c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1037", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1036"}, {"clock": "recorded", "event_id": "ec1a891cd52c472f88cbcc2ce336a742", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1038", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1037"}, {"clock": "recorded", "event_id": "63586fbe86844dfc926e331effa11727", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1043", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1042"}, {"clock": "recorded", "event_id": "2b5ec7e16ccf44d4980c8a938058ea5c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1044", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1043"}, {"clock": "recorded", "event_id": "2d378bd2b9274535be1922d6697125b5", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1046", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1045"}, {"clock": "recorded", "event_id": "8966eb2179f6408dba11a036a794f160", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1049", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1048"}, {"clock": "recorded", "event_id": "f857293e0c1f40a7b29a3b6f88462a4e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1050", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1049"}, {"clock": "recorded", "event_id": "c1ce20582f4048d69a31f4b44204822c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1052", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1051"}, {"clock": "recorded", "event_id": "ef5edaff704c4331a823a5b0e20e3f18", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1056", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1055"}, {"clock": "recorded", "event_id": "0df4cce0fbfe40f6bb7ddcf994f26074", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1060", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1059"}, {"clock": "recorded", "event_id": "52507a70ddd148c983d94649c4169ff4", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1061", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1060"}, {"clock": "recorded", "event_id": "073c3b93801f4101a8c19befb18c7f78", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1069", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1068"}, {"clock": "recorded", "event_id": "1e46b374619641d799362d6effbf3b98", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1073", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1072"}, {"clock": "recorded", "event_id": "7cb0724ad15243bd95b429e5ab233944", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1076", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1075"}, {"clock": "recorded", "event_id": "c464fda5f4d845e48453522a85a86bc2", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1077", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1076"}, {"clock": "recorded", "event_id": "fccfc60c5c9c449d802bacac03f59241", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1079", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1078"}, {"clock": "recorded", "event_id": "f77631e638bb41419108d785b9db4521", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1080", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1079"}, {"clock": "recorded", "event_id": "e43dbd2ef0d447718bf84733b67a89a5", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1082", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1081"}, {"clock": "recorded", "event_id": "bf873d71d2ba4b65b3774b120b23eb15", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1084", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1083"}, {"clock": "recorded", "event_id": "67df4cad773549dba4d13778b95af641", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1085", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1084"}, {"clock": "recorded", "event_id": "03f1222a976b401385b564aa5d617590", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1088", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1087"}, {"clock": "recorded", "event_id": "4d01b05724454046b08042a60e8ea885", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1095", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1094"}, {"clock": "recorded", "event_id": "2504c68dc23f436a991a3dd5be77fd71", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1096", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1095"}, {"clock": "recorded", "event_id": "2eae6805ad62422cae1122cb895c7db1", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1097", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1096"}, {"clock": "recorded", "event_id": "8ee928a7ad47432280239fd2edf7afa1", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1101", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1100"}, {"clock": "recorded", "event_id": "6be1f0004c824d89bdf963a5dbdab3fc", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1102", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1101"}, {"clock": "recorded", "event_id": "0531f4a862eb4352b00bad779218e4e1", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1103", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1102"}, {"clock": "recorded", "event_id": "273e1efc7ead40ce810b5537a32c29f2", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1104", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1103"}, {"clock": "recorded", "event_id": "a3031e9e8d7f4a6faffa476743146629", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1105", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1104"}, {"clock": "recorded", "event_id": "41dbc47618354e4e901ac64b8e54e35d", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1106", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1105"}, {"clock": "recorded", "event_id": "e90e5d8cfe2a42cea7aaaf958b0d9031", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1109", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1108"}, {"clock": "recorded", "event_id": "07ef88cc45804516b2e22a05b76b694f", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1111", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1110"}, {"clock": "recorded", "event_id": "24f49e11adc84cb28822ffc4c820f42d", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1112", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1111"}, {"clock": "recorded", "event_id": "8919162ca15544b38dc34b428329f867", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1115", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1114"}, {"clock": "recorded", "event_id": "4d9db5314e4a40b7835e536952ca5b31", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1116", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1115"}, {"clock": "recorded", "event_id": "1ac47d15f5af4648980cee3e52df32fc", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1118", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1117"}, {"clock": "recorded", "event_id": "a0d7969629e845ce8caeaf6512cb4454", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1119", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1118"}, {"clock": "recorded", "event_id": "f516486060a14239b4785533facb9cc2", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1121", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1120"}, {"clock": "recorded", "event_id": "1f97bbc73e444280a4494a5f9f1b4905", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1122", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1121"}, {"clock": "recorded", "event_id": "be50f1ff73d34eff86d3dfc201d4063c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1126", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1125"}, {"clock": "recorded", "event_id": "4870bbb2c6294a4c810dc983136ea834", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1128", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1127"}, {"clock": "recorded", "event_id": "afc00ee3b76844079f67225929aaa6fe", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1129", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1128"}, {"clock": "recorded", "event_id": "4f8ef595f7714fb4840ee63d3b88e5e9", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1137", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1136"}, {"clock": "recorded", "event_id": "86c3d83411a149209f82a8509d5a7282", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1139", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1138"}, {"clock": "recorded", "event_id": "14cad0753adb4a3cb55e72135cc6ee4c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1141", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1140"}, {"clock": "recorded", "event_id": "9afe53393a0c40958d6662b8db2e3884", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1142", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1141"}, {"clock": "recorded", "event_id": "378300d7d34b4a6b903e3616cba92912", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1144", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1143"}, {"clock": "recorded", "event_id": "51e65a27bc8242ad98b1efc060cd273e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1148", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1147"}, {"clock": "recorded", "event_id": "347f0fa2cf4444c5947039017b3dad76", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1149", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1148"}, {"clock": "recorded", "event_id": "6a72ead463e1428e8ad24ee876dcd237", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1154", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1153"}, {"clock": "recorded", "event_id": "59c5c609d3d94b83890202cb4808e9a7", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1162", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1161"}, {"clock": "recorded", "event_id": "4fba697aae414df9add4efe0875b5779", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1183", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1182"}, {"clock": "recorded", "event_id": "c9e642d380b348a4b57766beff723de0", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1185", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1184"}, {"clock": "recorded", "event_id": "a262deb4aa7d481c8ed717dcb2e12bf0", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1198", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1197"}, {"clock": "recorded", "event_id": "5d5490a5f4d6488bb62b873e073b6016", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1237", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1236"}, {"clock": "recorded", "event_id": "4b0c2231380b433fab4a85639e747af8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1243", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1242"}, {"clock": "recorded", "event_id": "e6c5002e0b674823bb226823a827a1a8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1244", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1243"}, {"clock": "recorded", "event_id": "2350b3bd59944270856b956c08354f64", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1245", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1244"}, {"clock": "recorded", "event_id": "6a4a47f356984c5b9a24569817307448", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1246", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1245"}, {"clock": "recorded", "event_id": "dd1dc23f15464ff1bfa1fc207f2fbe98", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1248", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1247"}, {"clock": "recorded", "event_id": "d86dfc1c285e41c89e91997a8b0e31ce", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1251", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1250"}, {"clock": "recorded", "event_id": "851357bf79694bea970d21ba3b47bca5", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1252", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1251"}, {"clock": "recorded", "event_id": "0897fb712a4d4cb6a2d80d7ba93ecbcd", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1265", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1264"}, {"clock": "recorded", "event_id": "f312276573524a75a301d46576de2e2b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1278", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1277"}, {"clock": "recorded", "event_id": "c2b5231902b841878e384682f2cbd304", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1281", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1280"}, {"clock": "recorded", "event_id": "2bc93729c4714b0f9bed2088370c214f", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1303", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1302"}, {"clock": "recorded", "event_id": "38be019bddd64b42afb25e153eff6303", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1317", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1316"}, {"clock": "recorded", "event_id": "6335620f11f64222b1f4ae5d6e8f9796", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1329", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1328"}, {"clock": "recorded", "event_id": "9a1e3f947a1f49139cd2b40a1092df86", "game": "cavebots", "missed": 1, "observation_id": "20261202_1850_r01_cavebots:1353", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1850_r01_cavebots:1352"}], "count": 102}`
Evidence: `episodes/20261202_1850_r01_asteroid_capitalist/trace.jsonl` event `7951f8579e284c12b1fc6e31f555ab0b` at `21.217635802997393s`.
Evidence: `episodes/20261202_1850_r01_asteroid_capitalist/trace.jsonl` event `4a0d7f021a744ba0932013da4f619187` at `25.80060700199101s`.
Evidence: `episodes/20261202_1850_r01_asteroid_capitalist/trace.jsonl` event `a2e30bf1f7ce4bd88fce55e2d19bc0da` at `87.40068899298785s`.
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `489c1b9e0a1f450094bce85768c74ba6` at `1.400323608002509s`.
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `85914b3c8f5b4f9fa6b4924831f2801a` at `89.00117579699145s`.
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `09035a1fd2824f1a8bd6eadee6b739a8` at `89.61661533098959s`.
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `f897ff635eed425ead682b11872eef43` at `90.00051596699632s`.
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `73b76129fb9a4ffaa01676f4a04b0031` at `91.80090500599181s`.
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `9afcbddae7a649baa151fb617f9a6892` at `93.00059684799635s`.
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `a371966e1f424fb9999ca0d864c2cd65` at `93.80245774399373s`.
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `3c25c97bd15d46ae9bc18d17f4201120` at `96.20632267199107s`.
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `5199daf443b64cd9992ac48f25278102` at `122.80476618399553s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 0, "parse_failures": 5}`
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `996340ea423c4a07a8a0df6666d10a5b` at `300.3108846979885s`.
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `0903965e4dde409f82d07e70b257e61a` at `300.3109415049985s`.
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `8e254c79b0884c4097734ccca126d4c2` at `300.3109621529875s`.
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `665dc0e20a104adf8361fad936630e74` at `300.3109818399971s`.
Evidence: `episodes/20261202_1850_r01_cavebots/trace.jsonl` event `c4c85b24e00f4156bb47cf962380434f` at `300.3111330949905s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 112, "requests": 121, "responses": 121, "unmatched": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 1496, "lifecycle_samples": 1496, "recovery": {"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 107, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 16, "restart_attempts": 16, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}}, "cavebots": {"decision_count": 1400, "lifecycle_samples": 1400, "recovery": {"confirmed_lifecycle_dispatches": 7, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 6, "restart_attempts": 6, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 18, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 11, "restart_attempts": 10, "start_attempts": 4, "successful_transitions": 0, "transitions": 4}}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 970, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1496, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1216, "effective_actions": 970, "physical_inputs": 2951, "selected_decisions": 1496}, "blarglike": {"completed_actions": 1504, "completed_without_physical_dispatch": 89, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 164, "dispatched_actions": 1432, "effective_actions": 1504, "physical_inputs": 2864, "selected_decisions": 1324}, "cavebots": {"completed_actions": 631, "completed_without_physical_dispatch": 2, "cpu_opportunities": 1399, "cpu_suppressed_by_lifecycle": 33, "dispatched_actions": 1269, "effective_actions": 631, "physical_inputs": 3483, "selected_decisions": 1367}, "off_line": {"completed_actions": 970, "completed_without_physical_dispatch": 15, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 77, "dispatched_actions": 955, "effective_actions": 970, "physical_inputs": 3076, "selected_decisions": 1407}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5894 of 5894 eligible samples. 0 violated the rule.
Value: `{"eligible": 5894, "verified": 5894}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 174 of 174 eligible samples. 0 violated the rule.
Value: `{"eligible": 174, "verified": 174}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 63 of 63 eligible samples. 0 violated the rule.
Value: `{"eligible": 63, "verified": 63}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2442 of 2442 eligible samples. 0 violated the rule.
Value: `{"eligible": 2442, "verified": 2442}`

### F9-04 — Rejection penalty attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 49}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 117, "games": {"asteroid_capitalist": {"count": 29, "median_s": 8.070717, "p95_s": 10.786691}, "blarglike": {"count": 29, "median_s": 6.47969, "p95_s": 11.099174}, "cavebots": {"count": 29, "median_s": 5.771776, "p95_s": 10.516439}, "off_line": {"count": 30, "median_s": 4.958209999999999, "p95_s": 8.99696}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": [], "inspected": 5894, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.5.
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6083, "observed_s": 299.6083}, "blarglike": {"fraction": 0.9954009397745769, "lifecycle_s": 299.56120000000004, "observed_s": 298.18350000000004}, "cavebots": {"fraction": 1.0, "lifecycle_s": 298.61039999999997, "observed_s": 298.61039999999997}, "off_line": {"fraction": 0.9773586253420106, "lifecycle_s": 299.5887, "observed_s": 292.8056}}`

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.25.
Value: `{"asteroid_capitalist": {"attempts": 0, "fraction": 0.0, "lifecycle_s": 299.6083, "observed_s": 0, "successful_transitions": 0}, "blarglike": {"attempts": 16, "fraction": 0.0, "lifecycle_s": 299.56120000000004, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "cavebots": {"attempts": 6, "fraction": 0.0, "lifecycle_s": 298.61039999999997, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "off_line": {"attempts": 11, "fraction": 0.0019473364649601245, "lifecycle_s": 299.5887, "observed_s": 0.5833999999999993, "success_fraction": 0.0, "successful_transitions": 0}}`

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


