# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V8.1b-control-run2", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.14399152755395478, "errors": [], "expected_aggregate": 0.14399152755395478}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.1f"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 51040, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 12228, "instrumentation_overhead_s": 0.36070013634162024, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 62578988, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12821, "instrumentation_overhead_s": 0.3601450693386141, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 58749481, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12847, "instrumentation_overhead_s": 0.36572919206810184, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 69199115, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 13140, "instrumentation_overhead_s": 0.2496000459359493, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 51850707, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5898, "mean_s": 0.06770227534757545, "p95_s": 0.11537, "threshold_s": 0.5}`
Evidence: `episodes/20261203_0540_r01_cavebots/trace.jsonl` event `8908d07757a245bd8635c540fc546c5c` at `1.3064s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5898, "mean_s": 0.04598481637843337, "p95_s": 0.06698, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4953, "mean_s": 0.20396115519654148, "p95_s": 0.21626236400334165, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 98 decision boundaries were missed.
Value: `{"attribution": [{"clock": "recorded", "event_id": "f6fded65655d4eec837e9e682f5ad52b", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0540_r01_asteroid_capitalist:231", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_asteroid_capitalist:230"}, {"clock": "recorded", "event_id": "f271c3a5cde04e6a81c7531c3bf38ed6", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0540_r01_asteroid_capitalist:233", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0540_r01_asteroid_capitalist:232"}, {"clock": "recorded", "event_id": "6773ddd10ebc4b009ddb4c7ede822b09", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0540_r01_asteroid_capitalist:453", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0540_r01_asteroid_capitalist:452"}, {"clock": "recorded", "event_id": "dc49b38974594b3d9b8ea6b1e77f12f7", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0540_r01_asteroid_capitalist:476", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_asteroid_capitalist:475"}, {"clock": "recorded", "event_id": "34a32710fab647feba72058aa6db893c", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0540_r01_asteroid_capitalist:678", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_asteroid_capitalist:677"}, {"clock": "recorded", "event_id": "ab47748e7cc14f64af6d2abb98699460", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0540_r01_asteroid_capitalist:807", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_asteroid_capitalist:806"}, {"clock": "recorded", "event_id": "5a9991fab5084da79b14d4105915583f", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0540_r01_asteroid_capitalist:894", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_asteroid_capitalist:893"}, {"clock": "recorded", "event_id": "db82e68bf7464ecfbc321da87aa7f947", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0540_r01_asteroid_capitalist:1181", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_asteroid_capitalist:1180"}, {"clock": "recorded", "event_id": "6d992d0d549f47da80e113ba23b12f35", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0540_r01_asteroid_capitalist:1248", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_asteroid_capitalist:1247"}, {"clock": "recorded", "event_id": "56246852b11e44b2baf6fd1d6d2e684e", "game": "cavebots", "missed": 5, "observation_id": "20261203_0540_r01_cavebots:1", "phase_overlap": {"startup_capture": 5}, "previous_observation_id": "20261203_0540_r01_cavebots:0"}, {"clock": "recorded", "event_id": "dafe024849ab4dabaa3e7fb330626fb2", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:125", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:124"}, {"clock": "recorded", "event_id": "ce9d5dd409584dc38885bce23fdb5389", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:126", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:125"}, {"clock": "recorded", "event_id": "a9a7927a25804257a453c3224020586b", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:129", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:128"}, {"clock": "recorded", "event_id": "1613c0aa6b4449be881c50cbfb212551", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:130", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:129"}, {"clock": "recorded", "event_id": "4198242a83774a1f8a15c9d3b90e5866", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:131", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:130"}, {"clock": "recorded", "event_id": "154e73a778d145e3a63e098855f548e2", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:133", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:132"}, {"clock": "recorded", "event_id": "b84929492a9c478587abdbd809213158", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:134", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:133"}, {"clock": "recorded", "event_id": "80b7f4b68b334558a7e42085b724b374", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:136", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:135"}, {"clock": "recorded", "event_id": "1aa21cf087dc44abb1a0a505390d2215", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:137", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:136"}, {"clock": "recorded", "event_id": "d8a7b1da499b46cdae0970e823c1a8c8", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:138", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:137"}, {"clock": "recorded", "event_id": "89cf850a3e564e168c25479dd5ae4319", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:144", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:143"}, {"clock": "recorded", "event_id": "362bc2693dd347e680a0721712733239", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:145", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:144"}, {"clock": "recorded", "event_id": "b697e83cfee7419489fb26bc4918a449", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:153", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:152"}, {"clock": "recorded", "event_id": "537df6cb07e24b8b94e1a957a9f1f86c", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:156", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:155"}, {"clock": "recorded", "event_id": "40042e947c504093ba26a7e80dd0ca8d", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:161", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:160"}, {"clock": "recorded", "event_id": "571f460a91e94c22a20213076f9eebbe", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:162", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:161"}, {"clock": "recorded", "event_id": "b5b8697a2ba14796bc6b01c7e195472d", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:163", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:162"}, {"clock": "recorded", "event_id": "f887580676b74e398023cd7c77179e4a", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:164", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:163"}, {"clock": "recorded", "event_id": "7ea0c6ee838542b38f58c4c9bd774e3b", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:165", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:164"}, {"clock": "recorded", "event_id": "c44aba2c30ee4f329ca6e45784ae78dd", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:166", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:165"}, {"clock": "recorded", "event_id": "97d9c5f398d54688986a00bf230dc7ec", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:169", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:168"}, {"clock": "recorded", "event_id": "b7773d2aca9246a2993c1ab5f47107e1", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:170", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:169"}, {"clock": "recorded", "event_id": "776e2939ec9540f3a235e6b402fbc58b", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:174", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:173"}, {"clock": "recorded", "event_id": "81345c734b834487bf5e42750c09026e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:176", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:175"}, {"clock": "recorded", "event_id": "2d7a9830c6de4e6ebbab62fca493b3b3", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:178", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:177"}, {"clock": "recorded", "event_id": "9dd44912644a48ab8011f88ee581c853", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:179", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:178"}, {"clock": "recorded", "event_id": "be3c061612d447a0918e3071e1057a35", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:180", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:179"}, {"clock": "recorded", "event_id": "22faf0d810fd4f0f9a0c1d4dbe6305cf", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:181", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:180"}, {"clock": "recorded", "event_id": "c75af26a72fe416483eab576e87be9a6", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:183", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:182"}, {"clock": "recorded", "event_id": "e8c4beb4b43644fd85321675990d1dea", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:187", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:186"}, {"clock": "recorded", "event_id": "ab59c123a34f4ed4aee27f34e79f18f4", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:188", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:187"}, {"clock": "recorded", "event_id": "5695e0c65b7a47aaa8576cec0369dec9", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:189", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:188"}, {"clock": "recorded", "event_id": "45ac3da02ecd4676b955dea840a34e5a", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:190", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:189"}, {"clock": "recorded", "event_id": "9c78c61829224aa5a61bc2cae9c85624", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:194", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:193"}, {"clock": "recorded", "event_id": "a7f3e65b05b04cb0b4ba0d34b8e23c8f", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:246", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:245"}, {"clock": "recorded", "event_id": "caadb57cc801420190be45ed35b6b5dd", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:248", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:247"}, {"clock": "recorded", "event_id": "5322751d2d754f6e908897830a55ba77", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:249", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:248"}, {"clock": "recorded", "event_id": "c206138e422a46999605017020c343ca", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:269", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:268"}, {"clock": "recorded", "event_id": "da8bd5507963454d9cc4319177bed9a2", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:274", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:273"}, {"clock": "recorded", "event_id": "02933a6829414495b8b71cad5b83b2c7", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:276", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:275"}, {"clock": "recorded", "event_id": "dcf80f73594d40b089539bcd84322de5", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:279", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:278"}, {"clock": "recorded", "event_id": "6196df62383d49fb887e96f311d334be", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:284", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:283"}, {"clock": "recorded", "event_id": "f030bcba6de54f7d8c83b3d2e1e27304", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:301", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:300"}, {"clock": "recorded", "event_id": "a038c62cdb0f46e9b007d4af709c3cc8", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:307", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:306"}, {"clock": "recorded", "event_id": "87a083593ff24f5d927d4792bf73cb69", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:336", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:335"}, {"clock": "recorded", "event_id": "72d7f5d08b8f41c19726ccfc2a56b2b3", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:337", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:336"}, {"clock": "recorded", "event_id": "a1c79d846b474ca48bc51461ab0a60d9", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:347", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:346"}, {"clock": "recorded", "event_id": "ff66c842160440b5a473cf73b5d9562b", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:352", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:351"}, {"clock": "recorded", "event_id": "e08da9b9083d42178710773eae6deafb", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:358", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:357"}, {"clock": "recorded", "event_id": "9990af345992486c8c34f42b3cac4e3f", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:360", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:359"}, {"clock": "recorded", "event_id": "518d45d1456646b6b89ab7ff5e92c3bc", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:372", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:371"}, {"clock": "recorded", "event_id": "a569795b4e4643faa5f259f4916866d8", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:432", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:431"}, {"clock": "recorded", "event_id": "2911e32a71694982a2b7eb4d662a15b4", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:433", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:432"}, {"clock": "recorded", "event_id": "a0bd015dbb2149f48b4f8909085e4814", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:477", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:476"}, {"clock": "recorded", "event_id": "873fa737ecfc44baaeabd4fe088c7994", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:528", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:527"}, {"clock": "recorded", "event_id": "b62863d5abb84083ae1b57f32421797d", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:581", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:580"}, {"clock": "recorded", "event_id": "634e48b610a341b680b31046f119def2", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:583", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:582"}, {"clock": "recorded", "event_id": "84d1e30c23ed49a89737f01119754aab", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:631", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:630"}, {"clock": "recorded", "event_id": "e06f7889249b4eeabf8cb6262c10d88f", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:663", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:662"}, {"clock": "recorded", "event_id": "c361e1affaf546f4974a06dd036a474e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:679", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:678"}, {"clock": "recorded", "event_id": "d1f89f95cc4b41a8a1680c86cea38bed", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:680", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:679"}, {"clock": "recorded", "event_id": "6096aaa30abd45a9b84c5011768acfef", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:682", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:681"}, {"clock": "recorded", "event_id": "24272bef31a0445e90f2870f95a03cb2", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:741", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:740"}, {"clock": "recorded", "event_id": "71a0dbae2ac34b799c3d144aecebe194", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1127", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1126"}, {"clock": "recorded", "event_id": "9b892eb34ac340979508e544a306b816", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1137", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1136"}, {"clock": "recorded", "event_id": "47fcd941c3694be8a0631ee69d1511f4", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1145", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1144"}, {"clock": "recorded", "event_id": "e488a6c5a44c4154bce2b294ef8c8cbf", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1150", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1149"}, {"clock": "recorded", "event_id": "68254267469740ab99f79c6ddb2bf113", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1160", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1159"}, {"clock": "recorded", "event_id": "01704816fcb44ab1b38ebd54cbc9d5b6", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1174", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1173"}, {"clock": "recorded", "event_id": "3879cf5564aa4968ac3234b625dd0907", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1175", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1174"}, {"clock": "recorded", "event_id": "94da7319c46c4ddebf718d27c4ef4ae8", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1198", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1197"}, {"clock": "recorded", "event_id": "9fc0cbe1c56146c8b4575f5edf68959b", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1239", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1238"}, {"clock": "recorded", "event_id": "641095e9cfb24f6cb30ae6407fccda27", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1253", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1252"}, {"clock": "recorded", "event_id": "669b9c5efeec43ba8bfcfb3f7621d4a8", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1254", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1253"}, {"clock": "recorded", "event_id": "dd4e7c099307433896a4e859909e3d0b", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1258", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1257"}, {"clock": "recorded", "event_id": "4d6ca5c0ed194c58b267f2a80b0ee5eb", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1301", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1300"}, {"clock": "recorded", "event_id": "9ff4f6483a0249278b0d60ee0d3b524e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1303", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1302"}, {"clock": "recorded", "event_id": "f036e22887964ea4af6d1a34352d0e3f", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1311", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1310"}, {"clock": "recorded", "event_id": "eb8a968203f14daa92ae217a70d74b84", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1320", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1319"}, {"clock": "recorded", "event_id": "8dc217d0e6304554891c92b64dd6d6e4", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1328", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1327"}, {"clock": "recorded", "event_id": "c05aeff99a6e4704b344fe3272459aaa", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1345", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1344"}, {"clock": "recorded", "event_id": "7fb4ca5f1cf14cfc9f12820a3757060e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1346", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1345"}, {"clock": "recorded", "event_id": "7f9af3742aca4c689362c0f989da04fe", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1370", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1369"}, {"clock": "recorded", "event_id": "055978177fe146a281fa559984949d10", "game": "cavebots", "missed": 1, "observation_id": "20261203_0540_r01_cavebots:1371", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0540_r01_cavebots:1370"}], "count": 98}`
Evidence: `episodes/20261203_0540_r01_asteroid_capitalist/trace.jsonl` event `f6fded65655d4eec837e9e682f5ad52b` at `46.6009553129843s`.
Evidence: `episodes/20261203_0540_r01_asteroid_capitalist/trace.jsonl` event `f271c3a5cde04e6a81c7531c3bf38ed6` at `47.20040801199502s`.
Evidence: `episodes/20261203_0540_r01_asteroid_capitalist/trace.jsonl` event `6773ddd10ebc4b009ddb4c7ede822b09` at `91.40093090498704s`.
Evidence: `episodes/20261203_0540_r01_asteroid_capitalist/trace.jsonl` event `dc49b38974594b3d9b8ea6b1e77f12f7` at `96.20059249299811s`.
Evidence: `episodes/20261203_0540_r01_asteroid_capitalist/trace.jsonl` event `34a32710fab647feba72058aa6db893c` at `136.80117815799895s`.
Evidence: `episodes/20261203_0540_r01_asteroid_capitalist/trace.jsonl` event `ab47748e7cc14f64af6d2abb98699460` at `162.8008749949804s`.
Evidence: `episodes/20261203_0540_r01_asteroid_capitalist/trace.jsonl` event `5a9991fab5084da79b14d4105915583f` at `180.40125495899701s`.
Evidence: `episodes/20261203_0540_r01_asteroid_capitalist/trace.jsonl` event `db82e68bf7464ecfbc321da87aa7f947` at `238.0422831600008s`.
Evidence: `episodes/20261203_0540_r01_asteroid_capitalist/trace.jsonl` event `6d992d0d549f47da80e113ba23b12f35` at `251.60084600298433s`.
Evidence: `episodes/20261203_0540_r01_cavebots/trace.jsonl` event `56246852b11e44b2baf6fd1d6d2e684e` at `1.4007858829863835s`.
Evidence: `episodes/20261203_0540_r01_cavebots/trace.jsonl` event `dafe024849ab4dabaa3e7fb330626fb2` at `26.400329573982162s`.
Evidence: `episodes/20261203_0540_r01_cavebots/trace.jsonl` event `ce9d5dd409584dc38885bce23fdb5389` at `26.80476728998474s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 0, "parse_failures": 1}`
Evidence: `episodes/20261203_0540_r01_asteroid_capitalist/trace.jsonl` event `c4ed86b841f54fe2bd0a6e11779c19ab` at `300.58084224400227s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "20261203_0540_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "630b570ec0c5482b83905a4b5f758ebc"}], "proposals": 117, "requests": 121, "responses": 121, "unmatched": 1}`
Evidence: `episodes/20261203_0540_r01_asteroid_capitalist/trace.jsonl` event `70d77d55409e47488ecb1e8e6d10da1c` at `300.5816739459988s`.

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
Value: `{"asteroid_capitalist": {"decision_count": 1490, "lifecycle_samples": 1490, "recovery": {"confirmed_lifecycle_dispatches": 13, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 7, "restart_attempts": 7, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 52, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 13, "restart_attempts": 13, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}}, "cavebots": {"decision_count": 1410, "lifecycle_samples": 1410, "recovery": {"confirmed_lifecycle_dispatches": 13, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 12, "restart_attempts": 12, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 5, "failed_lifecycle_dispatches": 2, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 2, "restart_attempts": 2, "start_attempts": 3, "successful_transitions": 0, "transitions": 4}}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 731, "completed_without_physical_dispatch": 2, "cpu_opportunities": 1490, "cpu_suppressed_by_lifecycle": 94, "dispatched_actions": 1129, "effective_actions": 731, "physical_inputs": 2865, "selected_decisions": 1395}, "blarglike": {"completed_actions": 1493, "completed_without_physical_dispatch": 53, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 91, "dispatched_actions": 1452, "effective_actions": 1493, "physical_inputs": 2904, "selected_decisions": 1394}, "cavebots": {"completed_actions": 476, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1409, "cpu_suppressed_by_lifecycle": 46, "dispatched_actions": 1291, "effective_actions": 476, "physical_inputs": 3596, "selected_decisions": 1364}, "off_line": {"completed_actions": 1137, "completed_without_physical_dispatch": 2, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 36, "dispatched_actions": 1135, "effective_actions": 1137, "physical_inputs": 3588, "selected_decisions": 1442}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5898 of 5898 eligible samples. 0 violated the rule.
Value: `{"eligible": 5898, "verified": 5898}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 191 of 191 eligible samples. 0 violated the rule.
Value: `{"eligible": 191, "verified": 191}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 76 of 76 eligible samples. 0 violated the rule.
Value: `{"eligible": 76, "verified": 76}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2217 of 2217 eligible samples. 0 violated the rule.
Value: `{"eligible": 2217, "verified": 2217}`

### F9-04 — Rejection penalty attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 31}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 118, "games": {"asteroid_capitalist": {"count": 30, "median_s": 5.3244615, "p95_s": 10.437338}, "blarglike": {"count": 29, "median_s": 5.082233, "p95_s": 8.209911}, "cavebots": {"count": 29, "median_s": 5.241592, "p95_s": 9.854356}, "off_line": {"count": 30, "median_s": 4.48876, "p95_s": 7.277237}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": [], "inspected": 5898, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.5.
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.58889999999997, "observed_s": 299.58889999999997}, "blarglike": {"fraction": 0.9954281166818328, "lifecycle_s": 299.5702, "observed_s": 298.2006}, "cavebots": {"fraction": 1.0, "lifecycle_s": 298.5947, "observed_s": 298.5947}, "off_line": {"fraction": 0.9505991726640678, "lifecycle_s": 299.5881, "observed_s": 284.7882}}`

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.25.
Value: `{"asteroid_capitalist": {"attempts": 7, "fraction": 0.0, "lifecycle_s": 299.58889999999997, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "blarglike": {"attempts": 13, "fraction": 0.0, "lifecycle_s": 299.5702, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "cavebots": {"attempts": 12, "fraction": 0.0, "lifecycle_s": 298.5947, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "off_line": {"attempts": 2, "fraction": 0.027378257013546264, "lifecycle_s": 299.5881, "observed_s": 8.2022, "success_fraction": 0.0, "successful_transitions": 0}}`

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
| F6-05 | Macro completion and interruption consistency | Partial | R-07 | WARNING |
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
| F9-04 | Penalty applicability and contextual consistency | Missing evidence | F9-04 | INSUFFICIENT_EVIDENCE |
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


