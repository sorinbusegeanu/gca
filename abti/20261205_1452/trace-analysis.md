# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "20261205_1452_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.06868387063783953, "errors": [], "expected_aggregate": 0.06868387063783953, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_reference", "compatible": false, "reference": "V8.8.9-E01"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 55980, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 29428876, "dropped": 0, "dropped_essential": 0, "events": 13965, "flush_complete": true, "flush_duration_s": 0.00018631998682394624, "instrumentation_overhead_s": 0.8491062186658382, "producer_overhead_s": 0.036050075432285666, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 162, "saturation": 0, "serialization_s": 0.4742291701841168, "total_instrumentation_overhead_s": 0.8851562940981239, "trace_bytes": 29428876, "write_errors": 0, "writer_busy_s": 1.9534293663455173, "writer_terminated": true, "written": 13965}, {"bytes_written": 25595262, "dropped": 0, "dropped_essential": 0, "events": 13748, "flush_complete": true, "flush_duration_s": 7.300800643861294e-05, "instrumentation_overhead_s": 0.7966476002475247, "producer_overhead_s": 0.04207662242697552, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 160, "saturation": 0, "serialization_s": 0.4791814479394816, "total_instrumentation_overhead_s": 0.8387242226745002, "trace_bytes": 25595262, "write_errors": 0, "writer_busy_s": 1.57513672177447, "writer_terminated": true, "written": 13748}, {"bytes_written": 33290261, "dropped": 0, "dropped_essential": 0, "events": 16067, "flush_complete": true, "flush_duration_s": 8.956901729106903e-05, "instrumentation_overhead_s": 1.282558589009568, "producer_overhead_s": 0.04198278457624838, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 172, "saturation": 0, "serialization_s": 0.6032449284684844, "total_instrumentation_overhead_s": 1.3245413735858165, "trace_bytes": 33290261, "write_errors": 0, "writer_busy_s": 2.880033554043621, "writer_terminated": true, "written": 16067}, {"bytes_written": 23682023, "dropped": 0, "dropped_essential": 0, "events": 12196, "flush_complete": true, "flush_duration_s": 0.00012107699876651168, "instrumentation_overhead_s": 0.6033479366451502, "producer_overhead_s": 0.025493697205092758, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 165, "saturation": 0, "serialization_s": 0.3501595068955794, "total_instrumentation_overhead_s": 0.6288416338502429, "trace_bytes": 23682023, "write_errors": 0, "writer_busy_s": 0.9734127463307232, "writer_terminated": true, "written": 12196}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5995, "mean_s": 0.04335463586321935, "p95_s": 0.080625, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5995, "mean_s": 0.010326572143452877, "p95_s": 0.019863, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2113, "mean_s": 0.2559637300481392, "p95_s": 0.2966101444326341, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 1 decision boundaries were missed.
Value: `{"attributed_boundaries": 1, "attribution": [{"clock": "recorded", "event_id": "5d3a50402d5b474fb84c2f50533d2309", "game": "cavebots", "missed": 1, "observation_id": "20261205_1452_r01_cavebots:492", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261205_1452_r01_cavebots:491"}], "count": 1, "phase_boundary_overlaps": {"cpu": 1}}`
Evidence: `episodes/20261205_1452_r01_cavebots/trace.jsonl` event `5d3a50402d5b474fb84c2f50533d2309` at `98.80112788500264s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: 12 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 12, "post_episode_parse_failures": 12}`
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `8108b6d1e9c5489b910732e9fab7482a` at `300.98841440398246s`.
Evidence: `episodes/20261205_1452_r01_blarglike/trace.jsonl` event `54fcafd50b7d4b09b3a95b8928ada767` at `300.7591038089595s`.
Evidence: `episodes/20261205_1452_r01_cavebots/trace.jsonl` event `af8ac2c6fd8f4ccd977e0ce4b18273f2` at `301.99292663898086s`.
Evidence: `episodes/20261205_1452_r01_off_line/trace.jsonl` event `9b41240f6b7e4b31a9dad5cfefe81f48` at `300.4575397759909s`.
Evidence: `episodes/20261205_1452_r01_off_line/trace.jsonl` event `5525aef92ff642338bf873ca9709b03b` at `300.45776509901043s`.
Evidence: `episodes/20261205_1452_r01_off_line/trace.jsonl` event `0758c281b6ec412c992c036117ff5ef0` at `300.457974784018s`.
Evidence: `episodes/20261205_1452_r01_off_line/trace.jsonl` event `201e399d1180472b94ff138013189daa` at `300.45812122902134s`.
Evidence: `episodes/20261205_1452_r01_off_line/trace.jsonl` event `4eb988d8e7b0448d82720a2884e3978d` at `300.4582266570069s`.
Evidence: `episodes/20261205_1452_r01_off_line/trace.jsonl` event `e6ae8b1461374ec1b6a4a36f7d320fac` at `300.45826220401796s`.
Evidence: `episodes/20261205_1452_r01_off_line/trace.jsonl` event `915e58167a8848feb66fc6fb1e185286` at `300.45829723001225s`.
Evidence: `episodes/20261205_1452_r01_off_line/trace.jsonl` event `5ba7791a51424bf2862843bbdfcbd069` at `300.4583321660175s`.
Evidence: `episodes/20261205_1452_r01_off_line/trace.jsonl` event `ce5f1775f9524a15a4b7bc257ef8f3b7` at `300.45836590899853s`.

### T-04 — Tactical recommendation age and processing stages: FAIL
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.839359 s; successful requests 876/1904; stage samples 5414.
Value: `{"recommendation_age_s": {"count": 876, "max": 0.8941, "mean": 0.6508, "median": 0.639473, "p95": 0.839359, "p99": 0.888242}, "stage_latency_s": {"arbitration_to_dispatch_s": {"count": 6, "max": 0.598744, "mean": 0.266547, "median": 0.200138, "p95": 0.598744, "p99": 0.598744}, "capture_to_arbitration_s": {"count": 876, "max": 0.8941, "mean": 0.6508, "median": 0.639473, "p95": 0.839359, "p99": 0.888242}, "capture_to_completion_s": {"count": 876, "max": 0.772314, "mean": 0.552219, "median": 0.553615, "p95": 0.669796, "p99": 0.726777}, "inference_s": {"count": 876, "max": 0.498217, "mean": 0.406766, "median": 0.404506, "p95": 0.466717, "p99": 0.488131}, "preprocessing_s": {"count": 1904, "max": 0.060284, "mean": 0.016056, "median": 0.014277, "p95": 0.030524, "p99": 0.038078}, "queue_wait_s": {"count": 876, "max": 0.195543, "mean": 0.088502, "median": 0.087152, "p95": 0.185093, "p99": 0.192033}}, "submitted": 1904, "successful": 876}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 13, "cpu_agreement": 0, "dispatched": 12, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 82, "selected": 20, "visual_view_counts": {"crop": 1946, "overview": 1904}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "20261205_1452_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "44d0be0263cd48cfa8319edb7a932523"}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "5a9eaa3214834a22bd2f333c5bf8c6b0"}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "1ece44448b264969b2cb4e24f1e28aa5"}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "c696928076694a5e9b5ed84c3cc6f591"}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "08334fa92322470c951ae4f6185e1afc"}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "f088d76ae8da4f76974faf71103a73b0"}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "aa5796f27d364bcd8e14651f45bd1c98"}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "4e882c19038645b0a769da03f7050881"}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "4d556f4b547b4fbf951ebe8bf485e255"}, {"episode_id": "20261205_1452_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "7989c24792074f98bc654d211acaf473"}, {"episode_id": "20261205_1452_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "fe25030fb6d04d958277cc9cc242ee8b"}, {"episode_id": "20261205_1452_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "25af60e443b54df8a529a295ee78c426"}, {"episode_id": "20261205_1452_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "2f3bf502f482426bb2b917729e071ad0"}, {"episode_id": "20261205_1452_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "92e644bc10b4443498f86d56a1499a3e"}, {"episode_id": "20261205_1452_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "f0d863f9510b4705b8aad78350a3369d"}, {"episode_id": "20261205_1452_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "7fc44294f072410a975b066e6d89468e"}, {"episode_id": "20261205_1452_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "9d6e4b88950b4d4faf0c3ee3b165b93e"}, {"episode_id": "20261205_1452_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "0345af837cb74859878b55313cc1b5b3"}, {"episode_id": "20261205_1452_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "2c42f80014cb4da780150ce59e3d8973"}, {"episode_id": "20261205_1452_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "e98bcaff133b470db179fde578080b71"}, {"episode_id": "20261205_1452_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "2a973d4759ef4aba9533b4fe02bb6e41"}, {"episode_id": "20261205_1452_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "7ca1650820f841b4b51e4cfafd540a66"}, {"episode_id": "20261205_1452_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "0e596336b24e484c8e02f4d282472c44"}, {"episode_id": "20261205_1452_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "eeee41d262374a53a0a57edb427c4b9c"}, {"episode_id": "20261205_1452_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "454c2c085b774a7880051e46e4c45ae3"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "2319e52691df4f9bb565556b18d6dcfa"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "bdb35a82e8214ea8865e0eada3084238"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "f2ff487b0f334e91ac5dbb5a7f4071f1"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "4001c572388d4c24b1720d601646083d"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "7557864a24d04c40b65028e0d05753e1"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "0dd0c4afac3349dabf3a84bcc27339a6"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "5deee0bc4eb6450691f0f2cd60536524"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "0825a438d2d54a11a6f7a3046dff225d"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "2702c5938a8841ef995053b9da9d9e83"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b57543373f4645efb636a25bcede95ff"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "e6ff28720e1c4b48ba8cf5d9ed233744"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "838dba9b40434d98a325cad1df1f0faa"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "d96fea10e2a94cc88b86025993ca64c3"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "5993b42a1a284db5bd74046c74e65821"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ce19bd85c80c4b2cb3fe0cd00e9898ee"}, {"episode_id": "20261205_1452_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "64cd4069d3644856b9af45c1b289b2ef"}], "proposals": 85, "requests": 101, "responses": 101, "unmatched": 41}`
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `17116794b31f450887abe04e9c5f80d7` at `300.9886055639945s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `bce5571b985941ceb3d417d0d71675bc` at `300.9886390569736s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `7acd2cd5e0794beb93f113d35a59d8f0` at `300.98866002599243s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `f65f4287ab3c403a806150516790b444` at `300.98871884698747s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `510285cd01204791bec63164ed14f158` at `300.9887876469875s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `673f45c0ab8d4d78b48f363cf9ca620f` at `300.98889937700005s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `a878a69dfbc74bf9a414a4ffff2efc94` at `300.98896177497227s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `325562208bbc4bc1a0e0c2e6771cbb81` at `300.98899327398976s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `03a8bb1898b2469e91cf249a5e6d68c2` at `300.9891350310063s`.
Evidence: `episodes/20261205_1452_r01_blarglike/trace.jsonl` event `cd15b665e2624d2f89d96d92f243e5d4` at `300.76044556399575s`.
Evidence: `episodes/20261205_1452_r01_blarglike/trace.jsonl` event `3af96eb2bc8745929ba3768d658b5469` at `300.7606213649851s`.
Evidence: `episodes/20261205_1452_r01_blarglike/trace.jsonl` event `6d91747f56094943bba62f01fdd9422e` at `300.76076409296365s`.

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "cavebots": {"decision_count": 1498, "lifecycle_samples": 1498, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 619, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1494, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 619, "effective_actions": 619, "physical_inputs": 1560, "selected_decisions": 1494}, "blarglike": {"completed_actions": 760, "completed_without_physical_dispatch": 6, "cpu_opportunities": 1477, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 754, "effective_actions": 760, "physical_inputs": 1509, "selected_decisions": 1477}, "cavebots": {"completed_actions": 460, "completed_without_physical_dispatch": 9, "cpu_opportunities": 1425, "cpu_suppressed_by_lifecycle": 10, "dispatched_actions": 455, "effective_actions": 460, "physical_inputs": 1156, "selected_decisions": 1425}, "off_line": {"completed_actions": 273, "completed_without_physical_dispatch": 16, "cpu_opportunities": 929, "cpu_suppressed_by_lifecycle": 97, "dispatched_actions": 257, "effective_actions": 273, "physical_inputs": 816, "selected_decisions": 929}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.007518796992481203, "execution_states": {"cancelled": 16, "completed": 2112}, "terminal_executions": 2128}`
Evidence: `episodes/20261205_1452_r01_blarglike/trace.jsonl` event `6f7c4bb231d74fe2bf0edf6afb274c5d` at `143.0897003429709s`.
Evidence: `episodes/20261205_1452_r01_blarglike/trace.jsonl` event `8aab1d78946343edb66d3b84027210cc` at `206.09070972597692s`.
Evidence: `episodes/20261205_1452_r01_blarglike/trace.jsonl` event `da0ac1cb8aa74240bfd3473acc78247b` at `293.2912538489909s`.
Evidence: `episodes/20261205_1452_r01_cavebots/trace.jsonl` event `503badd4af9a48508ee625ad4501c455` at `192.2702318469528s`.
Evidence: `episodes/20261205_1452_r01_cavebots/trace.jsonl` event `e70ba47f450e404b896f398180e210fc` at `204.4663605709793s`.
Evidence: `episodes/20261205_1452_r01_cavebots/trace.jsonl` event `2095398652ab419385ce71dac438f883` at `211.66789162397617s`.
Evidence: `episodes/20261205_1452_r01_cavebots/trace.jsonl` event `ad13ea13df3d440e82f1471ecc9953ca` at `232.47096911194967s`.
Evidence: `episodes/20261205_1452_r01_cavebots/trace.jsonl` event `6bdd483cf89d40f49423e0237758eac9` at `246.8684039239888s`.
Evidence: `episodes/20261205_1452_r01_off_line/trace.jsonl` event `97ea7ea502b04337927d3a89a68cae10` at `74.46307283698115s`.
Evidence: `episodes/20261205_1452_r01_off_line/trace.jsonl` event `2b54dacd93b349d0998f4b2727cc4810` at `74.863922242017s`.
Evidence: `episodes/20261205_1452_r01_off_line/trace.jsonl` event `e1609fd8fe0345a7a02c28340feb848b` at `81.66090980899753s`.
Evidence: `episodes/20261205_1452_r01_off_line/trace.jsonl` event `eba519efa99d4e14bdc7633e8f8fdb9e` at `108.86101450101705s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5995 of 5995 eligible samples. 0 violated the rule.
Value: `{"eligible": 5995, "verified": 5995}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 64 of 64 eligible samples. 0 violated the rule.
Value: `{"eligible": 64, "verified": 64}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 23 of 23 eligible samples. 0 violated the rule.
Value: `{"eligible": 23, "verified": 23}`

### F7-07 — Dispatch reconciliation: FAIL
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1847 of 1847 eligible samples. 1 violated the rule.
Value: `{"eligible": 1847, "verified": 1847}`
Evidence: `episodes/20261205_1452_r01_blarglike/trace.jsonl` event `01442ee556664c65a455dd6e5ca31491` at `292.5591237669578s`.

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 35}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 97, "games": {"asteroid_capitalist": {"count": 24, "median_s": 9.3708145, "p95_s": 20.669502}, "blarglike": {"count": 19, "median_s": 8.519237, "p95_s": 44.781109}, "cavebots": {"count": 24, "median_s": 6.413644, "p95_s": 20.508493}, "off_line": {"count": 30, "median_s": 5.4088645, "p95_s": 15.278074}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 4743, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"20261205_1452_r01_asteroid_capitalist": 21.652891572972294, "20261205_1452_r01_blarglike": 30.88168761599809, "20261205_1452_r01_cavebots": 19.258662483945955, "20261205_1452_r01_off_line": 68.85820891801268}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: blarglike: uncertain/unknown 298.200/299.601s=0.995 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 0.07943651347300892, "lifecycle_s": 299.59900000000005, "observed_s": 23.799100000000003}, "blarglike": {"fraction": 0.9953251126165217, "lifecycle_s": 299.6008, "observed_s": 298.2002}, "cavebots": {"fraction": 0.22497610986890237, "lifecycle_s": 299.6007, "observed_s": 67.40300000000006}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.59999999999997, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 137.605/299.600s=0.459 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.59900000000005, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6008, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6007, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.45929405874499346, "lifecycle_s": 299.59999999999997, "observed_s": 137.60450000000003, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 8, "cues": 39, "unattributed": 8, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: WARNING
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"20261205_1452_r01_asteroid_capitalist": 21.652891572972294, "20261205_1452_r01_blarglike": 30.88168761599809, "20261205_1452_r01_cavebots": 19.258662483945955, "20261205_1452_r01_off_line": 68.85820891801268}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"20261205_1452_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 20.800625869014766, "first_observation_id": "20261205_1452_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.018781101040076464, "provisional_before_first_decision": true, "validated_objective_delay_s": 20.800341702997684}, "20261205_1452_r01_blarglike": {"actionable_guidance_delay_s": 30.20234336104477, "first_observation_id": "20261205_1452_r01_blarglike:0", "objective_request_delay_s": 10.00835212302627, "provisional_before_first_decision": true, "validated_objective_delay_s": 30.202056712005287}, "20261205_1452_r01_cavebots": {"actionable_guidance_delay_s": 17.400754351983778, "first_observation_id": "20261205_1452_r01_cavebots:0", "objective_request_delay_s": 0.01223552698502317, "provisional_before_first_decision": true, "validated_objective_delay_s": 17.400405456020962}, "20261205_1452_r01_off_line": {"actionable_guidance_delay_s": 68.20246301498264, "first_observation_id": "20261205_1452_r01_off_line:0", "objective_request_delay_s": 29.008882673981134, "provisional_before_first_decision": true, "validated_objective_delay_s": 68.20226870902115}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `2c293de5c0e5423084490b23c4e5ae63` at `Nones`.
Evidence: `episodes/20261205_1452_r01_blarglike/trace.jsonl` event `ee30d1d49c7540c1b8a19a5c602f0c3f` at `Nones`.
Evidence: `episodes/20261205_1452_r01_cavebots/trace.jsonl` event `2e2d516f26da4a8ea5f8f6fd4c17ce7c` at `Nones`.
Evidence: `episodes/20261205_1452_r01_off_line/trace.jsonl` event `574c52cb416743e0a6974a08de0b8027` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 2984, "association_rate": 0.0, "associations": [{"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "58541eb06c464081bd767ca2f524becb", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "ad0b8b6dd59b463da156fb88baebed27", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "75d6ab06cd2f4d02b563de148c32b070", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "be73aa1288f24ee7be3c79fd98b76fce", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "0708f79b658d4bcf9721d8875d7ea9e2", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "0156c1c16c0345ec8db7cea540f43eff", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "9c45fdd656d64427b45126ea913210ce", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "d34018516c4a4e01843d2f15432e26ba", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "31611a32bc1f41978f10e7dd49de930c", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "c9c8c831f9ad41e88937616a95f67a7a", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "384bd4847dc74c78a68b9e6d82608bff", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "4538adf072634f55ad4395e7d1ae28c7", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "8ab96f92741241d4b22b742ebe0d455e", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "8ae7630938cf476994177bd5364189cd", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "9a6edffbf2b649fe947122eed28adddc", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "0c412da09359477f9858cbb218c864d7", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "3cb3d5df1c7345d9bf5b00556fec2cef", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "e25de3aadda64c58b2c0817d6ff36fd3", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "f20310ed48c1491c9a1194f00df95831", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "c4f0641369ce426b95d16cea58558971", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "78c04af0b0fa42b4ac6d433ee8148388", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "4b28a00277d14eed892373157098f69a", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "726636902c734533b784f58116e9cca9", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "5efe58000f9044a58744f412f434ff8b", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "15d021da1cf54516a9a22c4b10d354e8", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "65de4f39c3a04fb89e9e926bd5bb86a8", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "e8b923d7cbfe44be9b7850832a1109da", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "94590ea82b204ba8a3edc67f92d8ee18", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "313370bcb8ac4477bce231c75fe1f28e", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "cfaee7347dea4a64847c0695af73221a", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "d9b91e95bc3b4d689f2a6618d4d79e13", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}, {"episode_id": "20261205_1452_r01_asteroid_capitalist", "guidance_event_id": "2cbda02d25fc478d945c1785e185fa78", "guidance_request_id": "540c595233104a5dab39753bfa1e1f6f", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `58541eb06c464081bd767ca2f524becb` at `42.20112263399642s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `ad0b8b6dd59b463da156fb88baebed27` at `42.40128453599755s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `75d6ab06cd2f4d02b563de148c32b070` at `42.60126962297363s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `be73aa1288f24ee7be3c79fd98b76fce` at `42.800658655993175s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `0708f79b658d4bcf9721d8875d7ea9e2` at `43.00129718595417s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `0156c1c16c0345ec8db7cea540f43eff` at `43.20049740298418s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `9c45fdd656d64427b45126ea913210ce` at `43.40178922296036s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `d34018516c4a4e01843d2f15432e26ba` at `43.60127356299199s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `31611a32bc1f41978f10e7dd49de930c` at `43.80138049798552s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `c9c8c831f9ad41e88937616a95f67a7a` at `44.00112763396464s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `384bd4847dc74c78a68b9e6d82608bff` at `44.20372099796077s`.
Evidence: `episodes/20261205_1452_r01_asteroid_capitalist/trace.jsonl` event `4538adf072634f55ad4395e7d1ae28c7` at `44.40078514296329s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 14/14.
Value: `{"discovery_events": 14, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 1732}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 1732}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 1732, "invalid": 0}`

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

### V82-08 — Evaluator isolation: PASS
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 3478}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 1732, "score_samples": 1191}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 361, "events": 3192, "malformed": 0, "scene_transitions": 6, "trial_events": 2825}`

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Covered | F1-01 | PASS |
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
| F7-07 | Intended versus dispatched input consistency | Partial | F7-07 | FAIL |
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
| F9-04 | Penalty applicability and contextual consistency | Not applicable | F9-04 | NOT_APPLICABLE |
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


