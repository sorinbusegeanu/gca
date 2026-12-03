# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.6.2", "duration_override_s": 120.0, "duration_s_per_game": 120.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: FAIL
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Score normalization or aggregate does not match official calculation.
Value: `{"aggregate": 0.056492, "errors": [{"aggregate": 0.056492, "expected_aggregate": 0.05649214415279556, "issue": "benchmark aggregate mismatch"}], "expected_aggregate": 0.05649214415279556, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: INSUFFICIENT_EVIDENCE
Expected: Comparisons identify protocol-compatible references.
Observed: No historical reference was selected.
Value: `[]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 23295, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 5879, "instrumentation_overhead_s": 0.14232731130323373, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 31800292, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 5676, "instrumentation_overhead_s": 0.13936319909407757, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 28622351, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 5128, "instrumentation_overhead_s": 0.1210803214344196, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 23152104, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 6608, "instrumentation_overhead_s": 0.10682987500331365, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 27077558, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2273, "mean_s": 0.062280852177738676, "p95_s": 0.125922, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2273, "mean_s": 0.019898494500659922, "p95_s": 0.195973, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2129, "mean_s": 0.29557114606421075, "p95_s": 0.6135572321072686, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 122 decision boundaries were missed.
Value: `{"attribution": [{"clock": "recorded", "event_id": "75f082f26b4b4de5a17b8d08f94e8ca0", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:300", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:299"}, {"clock": "recorded", "event_id": "89d6827e06be41c58a22d8a8a9a36348", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:303", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:302"}, {"clock": "recorded", "event_id": "dcb95ea8316347b595357c1f2b4f0996", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:306", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:305"}, {"clock": "recorded", "event_id": "8fa7598199314820aab665b833d0e3f9", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:307", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:306"}, {"clock": "recorded", "event_id": "bae98fdcbc4f4f5eb5d471555dd9c87b", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:309", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:308"}, {"clock": "recorded", "event_id": "9f9fc39ad5014ece92e3bd4417e8d622", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:310", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:309"}, {"clock": "recorded", "event_id": "6712967739f04e579b88595a2b4cf624", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:311", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:310"}, {"clock": "recorded", "event_id": "015e94e4aa7f4b2f986856d2a9ba88ba", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:312", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:311"}, {"clock": "recorded", "event_id": "00bd8eeb214d4598aa81e60aa6b48349", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:313", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:312"}, {"clock": "recorded", "event_id": "925696872f1046958fee9edd31314040", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:314", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:313"}, {"clock": "recorded", "event_id": "6413fbf357684ee0ac47309d256f53a4", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:315", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:314"}, {"clock": "recorded", "event_id": "5d8264c0a6d04513b29467260a64098a", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:316", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:315"}, {"clock": "recorded", "event_id": "cec7d7202a464b5eb34cf7f5c7a66b10", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:317", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:316"}, {"clock": "recorded", "event_id": "36959939a5fe4535bfa527dbd919f31b", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:318", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:317"}, {"clock": "recorded", "event_id": "e576b079388340779712f2c988e9be8a", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:319", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:318"}, {"clock": "recorded", "event_id": "a3e53a8e60274c3fac0e410e73f5894d", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:320", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:319"}, {"clock": "recorded", "event_id": "2ceea57ce5bf484fa866d5323e7ab483", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:321", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:320"}, {"clock": "recorded", "event_id": "49f78f0f00dd40639cec97cc15e34973", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:322", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:321"}, {"clock": "recorded", "event_id": "4853f65c1c9146faa5001574cbfce83b", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:323", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:322"}, {"clock": "recorded", "event_id": "40f8790e6c6f49cbb39360fc791f680f", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:324", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:323"}, {"clock": "recorded", "event_id": "d0262d551e964a8f9789cae43b3c8bd4", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:325", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:324"}, {"clock": "recorded", "event_id": "18b0aeaa4245410d8d49123d0e144b64", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:326", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:325"}, {"clock": "recorded", "event_id": "7c1a945caba94841961a263ffc9fae64", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:327", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:326"}, {"clock": "recorded", "event_id": "e894f275bf4c44658c0168f4817c22c3", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:328", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:327"}, {"clock": "recorded", "event_id": "063ad187c401417fa0a4fb38b0af4e8a", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:329", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:328"}, {"clock": "recorded", "event_id": "6a54c1ee1c1e4134b90c2ea764553204", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:330", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:329"}, {"clock": "recorded", "event_id": "48b106b3e7ae40f69b4c1217d61b70f0", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:331", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:330"}, {"clock": "recorded", "event_id": "da119a7f1a8645f88cb5257694f347f4", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:332", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:331"}, {"clock": "recorded", "event_id": "2be5da62fda1436087547113427f2ab3", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:333", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:332"}, {"clock": "recorded", "event_id": "30231a095e12434f98a40a0b669056be", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:335", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:334"}, {"clock": "recorded", "event_id": "c9f91fff997845eda68dfa992f69c8c8", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:337", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:336"}, {"clock": "recorded", "event_id": "2e41bdc08ac844b1a2202df1325efb11", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:341", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:340"}, {"clock": "recorded", "event_id": "30aafb994e594e4696dc1d9f4037b201", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:343", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:342"}, {"clock": "recorded", "event_id": "c3eb40d35cd949118137eb0505595985", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:344", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:343"}, {"clock": "recorded", "event_id": "1f83a0f4d99d4166833f40cf10471be8", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:346", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:345"}, {"clock": "recorded", "event_id": "5443c83a9dab40a78f13b24bab36b3a1", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:347", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:346"}, {"clock": "recorded", "event_id": "a1eebbe49bd54e0099a37c2fdd4751fe", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:348", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:347"}, {"clock": "recorded", "event_id": "6d4cd50e98074c7bba1edd843fecc52c", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:350", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:349"}, {"clock": "recorded", "event_id": "d17447f5e5aa4f12ab28efdfc6db12b7", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:351", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:350"}, {"clock": "recorded", "event_id": "4f45df4348214179a0778145bcdfe0a4", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:353", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:352"}, {"clock": "recorded", "event_id": "ac1a9771e2794c52b958941a1695a6d5", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:355", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:354"}, {"clock": "recorded", "event_id": "6673c32dd4544978b3fa0b8040ff74c4", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:356", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:355"}, {"clock": "recorded", "event_id": "1494719f11864ee5ab354d5a29d0cd24", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:357", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:356"}, {"clock": "recorded", "event_id": "02b934e8866f40058f175a52f2382722", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:358", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:357"}, {"clock": "recorded", "event_id": "f78a4e46e5df414db753fe30b21a0f36", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:359", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:358"}, {"clock": "recorded", "event_id": "1470bc42e1f7498e96d43d33a5dbe90e", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:360", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:359"}, {"clock": "recorded", "event_id": "472101cfd59b46d3a8b9160dc2daccca", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:363", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:362"}, {"clock": "recorded", "event_id": "5ae1fde50cf14ec79563aea2ae703f5c", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:364", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:363"}, {"clock": "recorded", "event_id": "db63e1fd4cbc486ca3ccc6dbb56193bd", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:365", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:364"}, {"clock": "recorded", "event_id": "209008f26c744672aa8783107ed10302", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:367", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:366"}, {"clock": "recorded", "event_id": "cd3413a534cf4b9198badfb0ea3256ad", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:368", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:367"}, {"clock": "recorded", "event_id": "6f00c73a94e04a19b329f6b03315d49e", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:369", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:368"}, {"clock": "recorded", "event_id": "92b09eca21f64ebebeee391e924a260a", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:370", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:369"}, {"clock": "recorded", "event_id": "ef328a1b99a040a59b6bbf6273c6bf19", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:371", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:370"}, {"clock": "recorded", "event_id": "631e5cd0a00d420b9fc171fe633eaf1d", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:372", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:371"}, {"clock": "recorded", "event_id": "e872fef87b864955b5d75438af7ec17f", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:373", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:372"}, {"clock": "recorded", "event_id": "2b0f347201e9454287e29e383edb5fb9", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:374", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:373"}, {"clock": "recorded", "event_id": "e32f6e2a501f4b2592497855d562244f", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:375", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:374"}, {"clock": "recorded", "event_id": "d5a246f02feb4a8d9235b481d73e9341", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:376", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:375"}, {"clock": "recorded", "event_id": "592afc792e8643149a0d9b93082af585", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:377", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:376"}, {"clock": "recorded", "event_id": "36f769720cb245fb9a1b03c8a5470c6d", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:378", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:377"}, {"clock": "recorded", "event_id": "3a7d2c693b2d40e1b3b54f5c312be745", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:379", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:378"}, {"clock": "recorded", "event_id": "c557f0c4383a4fc1af7c612fe22b697e", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:380", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:379"}, {"clock": "recorded", "event_id": "52c7136a581b4be09d6b97d029d2a5fe", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:381", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:380"}, {"clock": "recorded", "event_id": "33db8f629f0445b7ac2bec18abd90453", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:382", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:381"}, {"clock": "recorded", "event_id": "6988ae25346144f4b37dc9d11d9548d1", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:383", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:382"}, {"clock": "recorded", "event_id": "c3ee00fe356d4f499831396863d8495a", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:388", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:387"}, {"clock": "recorded", "event_id": "92729a3d49f044019d85e226029c948b", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:389", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:388"}, {"clock": "recorded", "event_id": "f676b11c319444a3adbb084434780277", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:390", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:389"}, {"clock": "recorded", "event_id": "a66f91aeeb38468583370ef0aaf0639b", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:391", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:390"}, {"clock": "recorded", "event_id": "9c075e44c69f4332b773bbfdfc2a45c0", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:392", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:391"}, {"clock": "recorded", "event_id": "9e31db5e219d48c6b42a1fa39a427b29", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:393", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:392"}, {"clock": "recorded", "event_id": "0337b91eef9c4297a1877d2b736b91a6", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:394", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:393"}, {"clock": "recorded", "event_id": "5030a21efe8e487d8a2ed23fff365ab0", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:395", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:394"}, {"clock": "recorded", "event_id": "c9d373a86d394f44b79f07e17b78619c", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:396", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:395"}, {"clock": "recorded", "event_id": "3d75d23e37e148dc8b7851b348fe04ee", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:397", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:396"}, {"clock": "recorded", "event_id": "6eb72f7685e44d6d900a6123ef8ed28c", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:399", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:398"}, {"clock": "recorded", "event_id": "baa9a34ad2f84deaa19913732e1158c5", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:400", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:399"}, {"clock": "recorded", "event_id": "7a74014bc9ca4bedbd3f3d07e175cb1f", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:401", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:400"}, {"clock": "recorded", "event_id": "1850d2bae4ce4822966b47648eb2886a", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:403", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:402"}, {"clock": "recorded", "event_id": "c71b01f292d243c18470b578323d932c", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:404", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:403"}, {"clock": "recorded", "event_id": "6ce760a702ff40f9b872e78d19b15a78", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:407", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:406"}, {"clock": "recorded", "event_id": "23606e73ba7c47a793c40265bf5a6534", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:408", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:407"}, {"clock": "recorded", "event_id": "50b68a8f24a04e0d82274a6e8e3773d3", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:409", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:408"}, {"clock": "recorded", "event_id": "002103a422154617a99f46a4b44da1fd", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:412", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:411"}, {"clock": "recorded", "event_id": "aaacb5f5c97d445fb4862f5b0f761c73", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:413", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:412"}, {"clock": "recorded", "event_id": "6765c49172e14972be4970ef9dfc5a3b", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:414", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:413"}, {"clock": "recorded", "event_id": "6d29a63ae0144c528d702b2ad44ab32e", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:415", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:414"}, {"clock": "recorded", "event_id": "da73e4a5fc5146b3b533def6b3c5e49a", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:416", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:415"}, {"clock": "recorded", "event_id": "a5aab6695416426eb2cacf45ceb14abd", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:417", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:416"}, {"clock": "recorded", "event_id": "687b5b84e7ef4bda944c2c2fbac3794f", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:418", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:417"}, {"clock": "recorded", "event_id": "169345a1638145b5b0a0218eb532631a", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:419", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:418"}, {"clock": "recorded", "event_id": "7fe0e75aeeaf4b79b57f747e1f5ec9fd", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:420", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:419"}, {"clock": "recorded", "event_id": "df331138c53047f09b7ebd0679969bff", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:422", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:421"}, {"clock": "recorded", "event_id": "b3758c3072224e37aaf44009358a0b30", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:443", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:442"}, {"clock": "recorded", "event_id": "034ca2513e044f9c9a9596a55105113e", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:444", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:443"}, {"clock": "recorded", "event_id": "5a78002da54b472e966e8976712f7f52", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:445", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:444"}, {"clock": "recorded", "event_id": "6b00b4333c2f4604aa3aacd27663296a", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:446", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:445"}, {"clock": "recorded", "event_id": "47ee1a9be25e496c8b990fe377233002", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:447", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:446"}, {"clock": "recorded", "event_id": "622393ba68894e9b9653e7b70ca53798", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:448", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:447"}, {"clock": "recorded", "event_id": "e7948b906ed74825bc805a8a079f0087", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:449", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:448"}, {"clock": "recorded", "event_id": "7f7f78ecfc9d45f38fad6db591c205a3", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:450", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:449"}, {"clock": "recorded", "event_id": "da86ece7615b48ec953988f83ba24039", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:451", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:450"}, {"clock": "recorded", "event_id": "5c139eb3e74c4874860b8a9b1c159088", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:452", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:451"}, {"clock": "recorded", "event_id": "814d4cb488e54066b6fd5a81701105ce", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:453", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:452"}, {"clock": "recorded", "event_id": "817098faeaac4902bb20866e35ce6c72", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:454", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:453"}, {"clock": "recorded", "event_id": "79f9710c39224433a780ce0b9acde0b9", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:455", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:454"}, {"clock": "recorded", "event_id": "d2c710b44fda4e8d83463406adea00ed", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:456", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:455"}, {"clock": "recorded", "event_id": "639d7ffb995d457f8bc291df922b5609", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:457", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:456"}, {"clock": "recorded", "event_id": "86f3bef082d14db3b1e87839e3a9f87d", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:458", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:457"}, {"clock": "recorded", "event_id": "47761d780bfc476fa01e304cad5064df", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:459", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:458"}, {"clock": "recorded", "event_id": "2fd7540d2ba54be292f7f790137d9e90", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:460", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:459"}, {"clock": "recorded", "event_id": "3047957f2d094095b666d77044bc64ef", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:461", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:460"}, {"clock": "recorded", "event_id": "3a122bd8c45e4e7f9c22150f15b2c5fd", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:462", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:461"}, {"clock": "recorded", "event_id": "524989c8d2c64299b665ab64e7964f43", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:465", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:464"}, {"clock": "recorded", "event_id": "5c6ffc9ce4b04b87a0221d0b7fdd3a2c", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:466", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:465"}, {"clock": "recorded", "event_id": "f7dc34f77eb84ddd833f3ec16b4a3a98", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:467", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:466"}, {"clock": "recorded", "event_id": "3a4ef7c69097401a9e7ebac06cc6607d", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:470", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:469"}, {"clock": "recorded", "event_id": "d0ae227dea86474383e5bf9fb22f1b35", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:471", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:470"}, {"clock": "recorded", "event_id": "9f8e0f91741e40f58f4cb48cb3675d3d", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:472", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:471"}, {"clock": "recorded", "event_id": "83ad583b49934640babf8c39adf079d6", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:473", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:472"}, {"clock": "recorded", "event_id": "9ef1f2a0c71e40559946861ada3576ca", "game": "cavebots", "missed": 1, "observation_id": "20261203_1620_r01_cavebots:475", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_1620_r01_cavebots:474"}], "count": 122}`
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `75f082f26b4b4de5a17b8d08f94e8ca0` at `60.40115921100369s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `89d6827e06be41c58a22d8a8a9a36348` at `61.20284610299859s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `dcb95ea8316347b595357c1f2b4f0996` at `62.00228025301476s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `8fa7598199314820aab665b833d0e3f9` at `62.40394136001123s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `bae98fdcbc4f4f5eb5d471555dd9c87b` at `63.0021943290194s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `9f9fc39ad5014ece92e3bd4417e8d622` at `63.402239079994615s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `6712967739f04e579b88595a2b4cf624` at `63.80060225300258s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `015e94e4aa7f4b2f986856d2a9ba88ba` at `64.20045573500101s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `00bd8eeb214d4598aa81e60aa6b48349` at `64.60313124599634s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `925696872f1046958fee9edd31314040` at `65.00895471000695s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `6413fbf357684ee0ac47309d256f53a4` at `65.40632379599265s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `5d8264c0a6d04513b29467260a64098a` at `65.80077502201311s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 0, "parse_failures": 9}`
Evidence: `episodes/20261203_1620_r01_asteroid_capitalist/trace.jsonl` event `5d8198623a0548f9b83bd420630cfbc4` at `120.67165534300148s`.
Evidence: `episodes/20261203_1620_r01_asteroid_capitalist/trace.jsonl` event `88264db9546447b18ef6ec8d2f9a8e26` at `120.67167577100918s`.
Evidence: `episodes/20261203_1620_r01_asteroid_capitalist/trace.jsonl` event `ac95166582d24b3fa5c3f1c4866cc5fd` at `120.67175958902226s`.
Evidence: `episodes/20261203_1620_r01_blarglike/trace.jsonl` event `95c20d0364e6432cab39d81cd19458b4` at `120.52105584400124s`.
Evidence: `episodes/20261203_1620_r01_blarglike/trace.jsonl` event `f11ae423c64646beb0f27f5ce37ad119` at `120.52112453299924s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `799e012c65894198b46c03ca6f13af1e` at `121.68458662598277s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `2a5df77f8895478b89e06eb03d50ef60` at `121.68462995800655s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `a5f0c3b74ca94bc9af77949dc3f9bca8` at `121.68467329899431s`.
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `d440399a0b194b43abafd96ed45344b9` at `121.68475791800302s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "20261203_1620_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "32f1e125120c40789c2fe5d3bc97d431"}], "proposals": 36, "requests": 45, "responses": 45, "unmatched": 1}`
Evidence: `episodes/20261203_1620_r01_cavebots/trace.jsonl` event `ee1e653272c4449b8f35f62bf7b09fed` at `121.68566164199729s`.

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
Value: `{"asteroid_capitalist": {"decision_count": 599, "lifecycle_samples": 599, "recovery": {"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "blarglike": {"decision_count": 599, "lifecycle_samples": 599, "recovery": {"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}}, "cavebots": {"decision_count": 476, "lifecycle_samples": 476, "recovery": {"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "off_line": {"decision_count": 599, "lifecycle_samples": 599, "recovery": {"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0, "transitions": 2}}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 513, "completed_without_physical_dispatch": 0, "cpu_opportunities": 599, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 583, "effective_actions": 513, "physical_inputs": 1442, "selected_decisions": 598}, "blarglike": {"completed_actions": 592, "completed_without_physical_dispatch": 0, "cpu_opportunities": 599, "cpu_suppressed_by_lifecycle": 7, "dispatched_actions": 593, "effective_actions": 592, "physical_inputs": 1187, "selected_decisions": 593}, "cavebots": {"completed_actions": 296, "completed_without_physical_dispatch": 0, "cpu_opportunities": 476, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 451, "effective_actions": 296, "physical_inputs": 1381, "selected_decisions": 476}, "off_line": {"completed_actions": 481, "completed_without_physical_dispatch": 0, "cpu_opportunities": 599, "cpu_suppressed_by_lifecycle": 21, "dispatched_actions": 481, "effective_actions": 481, "physical_inputs": 2298, "selected_decisions": 581}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 2273 of 2273 eligible samples. 0 violated the rule.
Value: `{"eligible": 2273, "verified": 2273}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 36 of 36 eligible samples. 0 violated the rule.
Value: `{"eligible": 36, "verified": 36}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 1 of 1 eligible samples. 0 violated the rule.
Value: `{"eligible": 1, "verified": 1}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1088 of 1088 eligible samples. 0 violated the rule.
Value: `{"eligible": 1088, "verified": 1088}`

### F9-04 — Rejection penalty attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 11}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 45, "games": {"asteroid_capitalist": {"count": 12, "median_s": 5.738514, "p95_s": 8.219128}, "blarglike": {"count": 12, "median_s": 5.4103045000000005, "p95_s": 9.271631}, "cavebots": {"count": 12, "median_s": 5.1868490000000005, "p95_s": 13.522094}, "off_line": {"count": 9, "median_s": 5.134211, "p95_s": 28.394668}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": [], "inspected": 2273, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.500; success >= 0.200 after 3 attempts).
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 119.6006, "observed_s": 119.6006}, "blarglike": {"fraction": 0.988296822742475, "lifecycle_s": 119.6, "observed_s": 118.2003}, "cavebots": {"fraction": 1.0, "lifecycle_s": 119.40010000000001, "observed_s": 119.40010000000001}, "off_line": {"fraction": 0.0, "lifecycle_s": 119.6007, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 115.400/119.601s=0.965 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"attempts": 0, "exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 119.6006, "observed_s": 0, "program_success_warning": false, "successful_transitions": 0}, "blarglike": {"attempts": 0, "exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 119.6, "observed_s": 0, "program_success_warning": false, "successful_transitions": 0}, "cavebots": {"attempts": 0, "exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 119.40010000000001, "observed_s": 0, "program_success_warning": false, "successful_transitions": 0}, "off_line": {"attempts": 0, "exhaustion_duration_warning": true, "fraction": 0.9648806403307004, "lifecycle_s": 119.6007, "observed_s": 115.4004, "program_success_warning": false, "successful_transitions": 0}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 1, "cues": 1, "unattributed": 1, "unattributed_fraction": 1.0}`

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
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 469}`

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
| F7-03 | Screenshot capture latency | Covered | R-01 | PASS |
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
| B-04 | Score validity and normalization | Covered | B-03 | FAIL |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | FAIL |
| B-06 | Historical comparison compatibility | Missing evidence | B-04 | INSUFFICIENT_EVIDENCE |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


