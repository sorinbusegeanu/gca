# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V8.1c", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.09998953871676228, "errors": [], "expected_aggregate": 0.09998953871676228}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 50360, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 12236, "instrumentation_overhead_s": 0.3482743094646139, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 60918648, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12779, "instrumentation_overhead_s": 0.36278180063527543, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 59211128, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12690, "instrumentation_overhead_s": 0.360776685673045, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 65397849, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12651, "instrumentation_overhead_s": 0.2415077413461404, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 50180835, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5938, "mean_s": 0.06750443987874705, "p95_s": 0.113437, "threshold_s": 0.5}`
Evidence: `episodes/20261202_1248_r01_cavebots/trace.jsonl` event `f20b6e0ad7ff405aaa55df0764bd8c40` at `1.3074s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5938, "mean_s": 0.045794663186258, "p95_s": 0.066889, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5053, "mean_s": 0.20259957812475513, "p95_s": 0.21223741199355572, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 58 decision boundaries were missed.
Value: `{"attribution": [{"clock": "recorded", "event_id": "579544fd7e594986b0399a861a66b31c", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1248_r01_asteroid_capitalist:112", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1248_r01_asteroid_capitalist:111"}, {"clock": "recorded", "event_id": "e851487059f7482bb048f4f10bac9972", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1248_r01_asteroid_capitalist:114", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1248_r01_asteroid_capitalist:113"}, {"clock": "recorded", "event_id": "2e499689af0044358f259b30c71f4917", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1248_r01_asteroid_capitalist:659", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1248_r01_asteroid_capitalist:658"}, {"clock": "recorded", "event_id": "0ada5722f92b4ae7b57ab7197258a9c8", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1248_r01_asteroid_capitalist:755", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1248_r01_asteroid_capitalist:754"}, {"clock": "recorded", "event_id": "b53c3d5235704045a37b6ca7688a30e0", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1248_r01_asteroid_capitalist:862", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1248_r01_asteroid_capitalist:861"}, {"clock": "recorded", "event_id": "c8e6eca627f54ed882d503ffa2eff5cf", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1248_r01_asteroid_capitalist:903", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1248_r01_asteroid_capitalist:902"}, {"clock": "recorded", "event_id": "f863ad73f2be4c818a21f922368da3b5", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1248_r01_asteroid_capitalist:1006", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1248_r01_asteroid_capitalist:1005"}, {"clock": "recorded", "event_id": "548858aed09548b49f5fd28bcb34e481", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1248_r01_asteroid_capitalist:1104", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1248_r01_asteroid_capitalist:1103"}, {"clock": "recorded", "event_id": "81348f3120ea4a08892c613ce0c9a08a", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1248_r01_asteroid_capitalist:1410", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1248_r01_asteroid_capitalist:1409"}, {"clock": "recorded", "event_id": "97bed29dd7ae4fdaade09f9db0ef6955", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261202_1248_r01_asteroid_capitalist:1477", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1248_r01_asteroid_capitalist:1476"}, {"clock": "recorded", "event_id": "4a8c1973bbc740fa9ab2832bef3abc92", "game": "blarglike", "missed": 1, "observation_id": "20261202_1248_r01_blarglike:820", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_blarglike:819"}, {"clock": "recorded", "event_id": "57999947874c4127adb0c7268eef4ba3", "game": "cavebots", "missed": 5, "observation_id": "20261202_1248_r01_cavebots:1", "phase_overlap": {"startup_capture": 5}, "previous_observation_id": "20261202_1248_r01_cavebots:0"}, {"clock": "recorded", "event_id": "02abe7dd427e4358a4426f44f2385c01", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:12", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:11"}, {"clock": "recorded", "event_id": "7c0162186afb4dc28f36f3e6ae0cb128", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:14", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:13"}, {"clock": "recorded", "event_id": "d208d9f1c4484e7eb032e18b55f756d8", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:18", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:17"}, {"clock": "recorded", "event_id": "a93f80d5ee584803ae60dfbdf9025711", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:19", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:18"}, {"clock": "recorded", "event_id": "382bdeb402eb4bd8b2d54fb1ab56262a", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:20", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:19"}, {"clock": "recorded", "event_id": "123bb6b248c747fab16a1505c1b16b0f", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:22", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:21"}, {"clock": "recorded", "event_id": "8f207ebce32441c4a9401b79dd4e95cc", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:25", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:24"}, {"clock": "recorded", "event_id": "26597aea08a84ad288b99cdb7f26aee4", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:32", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:31"}, {"clock": "recorded", "event_id": "91b3edd3865f4b9498094c4c74a5a37c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:44", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:43"}, {"clock": "recorded", "event_id": "e23c891b44b04bac93fa39f4ca5369cc", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:55", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:54"}, {"clock": "recorded", "event_id": "2af0d4d4f46a4da8b0f4ba83ba0ab75c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:56", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:55"}, {"clock": "recorded", "event_id": "4c76fe9ee59d4b1ba9d6dece17b81e88", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:57", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:56"}, {"clock": "recorded", "event_id": "af25ff86d6fe4937b4109373d4293fcd", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:102", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:101"}, {"clock": "recorded", "event_id": "65eafd9c5d444180983d5f7e9962d71b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:143", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:142"}, {"clock": "recorded", "event_id": "aabfa5d88c374953b43f80853c87ca1a", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:159", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:158"}, {"clock": "recorded", "event_id": "3ee7dcfa44274bc9a956c57a7fa35f12", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:167", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:166"}, {"clock": "recorded", "event_id": "cf90d355a44248ce98793ba63ffd3633", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:176", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:175"}, {"clock": "recorded", "event_id": "6e3be719d3d345438154c18c13ed8bdd", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:178", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:177"}, {"clock": "recorded", "event_id": "487ff5ea960c4130a02719875f521b56", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:180", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:179"}, {"clock": "recorded", "event_id": "a3783b24c2a54447a1ac939c417b88a5", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:181", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:180"}, {"clock": "recorded", "event_id": "57b82ddc10474eb2a20e585cd19a452b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:182", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:181"}, {"clock": "recorded", "event_id": "ac6d2527046f4b0ea07b751717bd6698", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:199", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:198"}, {"clock": "recorded", "event_id": "1ea8974843794fecbd23adc83f5e62b7", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:200", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:199"}, {"clock": "recorded", "event_id": "92f3c491ebbc4bfa9b4485eedc51d03b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:208", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:207"}, {"clock": "recorded", "event_id": "49a247a5401b48a7a47f12217978a70b", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:213", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:212"}, {"clock": "recorded", "event_id": "465d9aeb98f346a2bfba5a29305e33fb", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:220", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:219"}, {"clock": "recorded", "event_id": "c9cc0efdc2cb47bfae810c91470fea1e", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:226", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:225"}, {"clock": "recorded", "event_id": "e48a6b8f84b14ae9b2d48b72175e6cdc", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:258", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:257"}, {"clock": "recorded", "event_id": "954bbb446c574ed38cf75fba256967a2", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:316", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:315"}, {"clock": "recorded", "event_id": "e004cb40188246ef9fa0bc10d326bbda", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:382", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:381"}, {"clock": "recorded", "event_id": "1da29d34016a453da67151f8d877d631", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:413", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:412"}, {"clock": "recorded", "event_id": "ea3002df024c41b58224fb0853239463", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:422", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:421"}, {"clock": "recorded", "event_id": "015182643d91400cade4e6e93d92c4b6", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:427", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:426"}, {"clock": "recorded", "event_id": "105c1e58e62c4b93a639d5159031186a", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:623", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:622"}, {"clock": "recorded", "event_id": "79340ee8e011470e881102062fb9bfee", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:624", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:623"}, {"clock": "recorded", "event_id": "4166659141ef4250a0f44adf95600918", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:749", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:748"}, {"clock": "recorded", "event_id": "de5a9ec4a3ec4fca9adaf29066349d9a", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:753", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:752"}, {"clock": "recorded", "event_id": "1849ad1acd314be4a854499fdb08c838", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:762", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:761"}, {"clock": "recorded", "event_id": "f04700e4b59f4a4f8d0b9c3c4f0f6d17", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:765", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:764"}, {"clock": "recorded", "event_id": "9bb789e66b7b4e859cf6f4e0b1988bab", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:791", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:790"}, {"clock": "recorded", "event_id": "85d9891dfbe747a085ac3e5c7553980c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:802", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:801"}, {"clock": "recorded", "event_id": "07784f4e0ec14825a4fc60c194a5014c", "game": "cavebots", "missed": 1, "observation_id": "20261202_1248_r01_cavebots:938", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261202_1248_r01_cavebots:937"}], "count": 58}`
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `579544fd7e594986b0399a861a66b31c` at `22.845494269000483s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `e851487059f7482bb048f4f10bac9972` at `23.401383488991996s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `2e499689af0044358f259b30c71f4917` at `132.64521528799378s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `0ada5722f92b4ae7b57ab7197258a9c8` at `152.04321325899218s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `b53c3d5235704045a37b6ca7688a30e0` at `173.6013421719981s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `c8e6eca627f54ed882d503ffa2eff5cf` at `182.0009482500027s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `f863ad73f2be4c818a21f922368da3b5` at `202.841816464992s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `548858aed09548b49f5fd28bcb34e481` at `222.64275182099664s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `81348f3120ea4a08892c613ce0c9a08a` at `284.00128674699226s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `97bed29dd7ae4fdaade09f9db0ef6955` at `297.60103069899196s`.
Evidence: `episodes/20261202_1248_r01_blarglike/trace.jsonl` event `4a8c1973bbc740fa9ab2832bef3abc92` at `164.4012775829906s`.
Evidence: `episodes/20261202_1248_r01_cavebots/trace.jsonl` event `57999947874c4127adb0c7268eef4ba3` at `1.4005310899956385s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 0, "parse_failures": 35}`
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `27627d97f77b4fd5ace6b42f2f243dd1` at `300.5829036380019s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `45f23af05bb44d1693101c3d630dda0a` at `300.5829229140072s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `330542c3becd4f218d6cdf0de94eb673` at `300.5829435229971s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `585ed0149c3e4a6ba898480fddf1a63e` at `300.58312202799425s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `1afc27ddeeca4fadadcc276f75da9523` at `300.5833354790084s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `e367ab6d494a4e79a9b39de00864971f` at `300.58337229900644s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `cfe7c1bb7ef246768080bf4b3c3dfa04` at `300.58339234600135s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `f3f04dbb06684402be8db12451bb7728` at `300.58341284500784s`.
Evidence: `episodes/20261202_1248_r01_asteroid_capitalist/trace.jsonl` event `e4b0e4d49f624cefb6fa707f6e0ec6c1` at `300.5834514169983s`.
Evidence: `episodes/20261202_1248_r01_blarglike/trace.jsonl` event `558e483f1ee84cba83a9375ae618ffd9` at `300.4442440940038s`.
Evidence: `episodes/20261202_1248_r01_blarglike/trace.jsonl` event `dc93f7c6d889487f9f5a53dc5fc7e994` at `300.4443658119999s`.
Evidence: `episodes/20261202_1248_r01_blarglike/trace.jsonl` event `332b62a5542f4b4aad63144775a4b382` at `300.44462018000195s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 79, "requests": 117, "responses": 117, "unmatched": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 1489, "lifecycle_samples": 1489, "recovery": {"confirmed_lifecycle_dispatches": 12, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 7, "restart_attempts": 7, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "blarglike": {"decision_count": 1498, "lifecycle_samples": 1498, "recovery": {"confirmed_lifecycle_dispatches": 5, "failed_lifecycle_dispatches": 1, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 4, "restart_attempts": 4, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}}, "cavebots": {"decision_count": 1452, "lifecycle_samples": 1452, "recovery": {"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 1, "restart_attempts": 1, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 7, "failed_lifecycle_dispatches": 1, "ownership_timeouts": 1, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 4, "restart_attempts": 3, "start_attempts": 4, "successful_transitions": 0, "transitions": 4}}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 1010, "completed_without_physical_dispatch": 3, "cpu_opportunities": 1489, "cpu_suppressed_by_lifecycle": 42, "dispatched_actions": 1255, "effective_actions": 1010, "physical_inputs": 2824, "selected_decisions": 1447}, "blarglike": {"completed_actions": 1480, "completed_without_physical_dispatch": 1, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": 18, "dispatched_actions": 1484, "effective_actions": 1480, "physical_inputs": 2968, "selected_decisions": 1465}, "cavebots": {"completed_actions": 734, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1451, "cpu_suppressed_by_lifecycle": 8, "dispatched_actions": 1284, "effective_actions": 734, "physical_inputs": 3463, "selected_decisions": 1444}, "off_line": {"completed_actions": 1033, "completed_without_physical_dispatch": 5, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 36, "dispatched_actions": 1028, "effective_actions": 1033, "physical_inputs": 3300, "selected_decisions": 1450}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5938 of 5938 eligible samples. 0 violated the rule.
Value: `{"eligible": 5938, "verified": 5938}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 126 of 126 eligible samples. 0 violated the rule.
Value: `{"eligible": 126, "verified": 126}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 50 of 50 eligible samples. 0 violated the rule.
Value: `{"eligible": 50, "verified": 50}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2492 of 2492 eligible samples. 0 violated the rule.
Value: `{"eligible": 2492, "verified": 2492}`

### F9-04 — Rejection penalty attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 26}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 114, "games": {"asteroid_capitalist": {"count": 29, "median_s": 6.210074, "p95_s": 11.662308}, "blarglike": {"count": 29, "median_s": 6.695072, "p95_s": 8.457019}, "cavebots": {"count": 27, "median_s": 10.20384, "p95_s": 13.843361}, "off_line": {"count": 29, "median_s": 6.472376, "p95_s": 11.601666}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": [], "inspected": 5938, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.5.
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6228, "observed_s": 299.6228}, "blarglike": {"fraction": 0.9954402546166629, "lifecycle_s": 299.5562, "observed_s": 298.1903}, "cavebots": {"fraction": 1.0, "lifecycle_s": 298.59029999999996, "observed_s": 298.59029999999996}, "off_line": {"fraction": 0.9706376365376937, "lifecycle_s": 299.5876, "observed_s": 290.791}}`

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.25.
Value: `{"asteroid_capitalist": {"attempts": 7, "fraction": 0.0, "lifecycle_s": 299.6228, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "blarglike": {"attempts": 4, "fraction": 0.0, "lifecycle_s": 299.5562, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "cavebots": {"attempts": 1, "fraction": 0.0, "lifecycle_s": 298.59029999999996, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "off_line": {"attempts": 4, "fraction": 0.011357946724096726, "lifecycle_s": 299.5876, "observed_s": 3.4027000000000003, "success_fraction": 0.0, "successful_transitions": 0}}`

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


