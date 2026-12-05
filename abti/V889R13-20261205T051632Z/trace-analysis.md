# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E13", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889R13-20261205T051632Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.06456506081946223, "errors": [], "expected_aggregate": 0.06456506081946223, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E12"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 59984, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 33339525, "dropped": 0, "dropped_essential": 0, "events": 15645, "flush_complete": true, "flush_duration_s": 7.537199417129159e-05, "instrumentation_overhead_s": 0.8587026904569939, "producer_overhead_s": 0.038872239587362856, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 120, "saturation": 0, "serialization_s": 0.5094827852444723, "total_instrumentation_overhead_s": 0.8975749300443567, "trace_bytes": 33339525, "write_errors": 0, "writer_busy_s": 1.8598641160060652, "writer_terminated": true, "written": 15645}, {"bytes_written": 27822118, "dropped": 0, "dropped_essential": 0, "events": 15024, "flush_complete": true, "flush_duration_s": 6.669503636658192e-05, "instrumentation_overhead_s": 0.6766145803849213, "producer_overhead_s": 0.035066883312538266, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 133, "saturation": 0, "serialization_s": 0.45036311470903456, "total_instrumentation_overhead_s": 0.7116814636974595, "trace_bytes": 27822118, "write_errors": 0, "writer_busy_s": 1.3982200045720674, "writer_terminated": true, "written": 15024}, {"bytes_written": 31346056, "dropped": 0, "dropped_essential": 0, "events": 15534, "flush_complete": true, "flush_duration_s": 8.606101619079709e-05, "instrumentation_overhead_s": 0.831549656635616, "producer_overhead_s": 0.03540252789389342, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 158, "saturation": 0, "serialization_s": 0.5091641141334549, "total_instrumentation_overhead_s": 0.8669521845295094, "trace_bytes": 31346056, "write_errors": 0, "writer_busy_s": 1.8162621387746185, "writer_terminated": true, "written": 15534}, {"bytes_written": 28626313, "dropped": 0, "dropped_essential": 0, "events": 13777, "flush_complete": true, "flush_duration_s": 6.446102634072304e-05, "instrumentation_overhead_s": 0.6284507457748987, "producer_overhead_s": 0.024692766135558486, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 197, "saturation": 0, "serialization_s": 0.34107344917720184, "total_instrumentation_overhead_s": 0.6531435119104572, "trace_bytes": 28626313, "write_errors": 0, "writer_busy_s": 0.9062074912362732, "writer_terminated": true, "written": 13777}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.057695998999332886, "p95_s": 0.106411, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.00875528852568379, "p95_s": 0.018515, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4475, "mean_s": 0.27199340604690514, "p95_s": 0.3191739485482685, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: 6 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 6, "post_episode_parse_failures": 6}`
Evidence: `episodes/V889R13-20261205T051632Z_r01_off_line/trace.jsonl` event `f316edf97f61483bb691a51bb12fed27` at `300.37248340499355s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_off_line/trace.jsonl` event `641ecef7ea1744ac8381edd09bb02fcb` at `300.3730485379929s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_off_line/trace.jsonl` event `dca0b2eb29224c7c8898530d6c4207c7` at `300.3731180090108s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_off_line/trace.jsonl` event `041d624f3ea44773849e152361e21a7a` at `300.37328979198355s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_off_line/trace.jsonl` event `b81779c602ef4e249341b5d1631a757f` at `300.3733902910026s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_off_line/trace.jsonl` event `f73b4b0996cc4f6c8c468c75fb70ca47` at `300.3735931419651s`.

### T-04 — Tactical recommendation age and processing stages: WARNING
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is unavailable s; successful requests 0/2998; stage samples 2998.
Value: `{"recommendation_age_s": {"count": 0, "max": null, "mean": null, "median": null, "p95": null, "p99": null}, "stage_latency_s": {"arbitration_to_dispatch_s": {"count": 0, "max": null, "mean": null, "median": null, "p95": null, "p99": null}, "capture_to_arbitration_s": {"count": 0, "max": null, "mean": null, "median": null, "p95": null, "p99": null}, "capture_to_completion_s": {"count": 0, "max": null, "mean": null, "median": null, "p95": null, "p99": null}, "inference_s": {"count": 0, "max": null, "mean": null, "median": null, "p95": null, "p99": null}, "preprocessing_s": {"count": 2998, "max": 0.10133, "mean": 0.012122, "median": 0.013288, "p95": 0.018251, "p99": 0.020098}, "queue_wait_s": {"count": 0, "max": null, "mean": null, "median": null, "p95": null, "p99": null}}, "submitted": 2998, "successful": 0}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 0, "selected": 0, "visual_view_counts": {"overview": 2998}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "7298848463dc43b1b67a4debe0c1e0d6"}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "5c0c6e3abdd2491fbdfccace6d3105d7"}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "a3afbbec036a4a47adcc8635ef913df6"}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "64679a47dfd84a4c990711921b4e2271"}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "3920f13ad19941beaee2fe244c6df83a"}, {"episode_id": "V889R13-20261205T051632Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "a899c48c7d754c42b40224ce1c233f42"}, {"episode_id": "V889R13-20261205T051632Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "90ce7a97a0fd4934842807bfb3ca56b6"}, {"episode_id": "V889R13-20261205T051632Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "551229e1d5a24c2c91fa0e270c5722a6"}, {"episode_id": "V889R13-20261205T051632Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "5398ab4d5f5f41c3afcd1e9886237cdf"}, {"episode_id": "V889R13-20261205T051632Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "18ff72c2cb5f42258380d71d57a9bd45"}, {"episode_id": "V889R13-20261205T051632Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "2a7a2e89f1024862b66b72a4653a47f4"}, {"episode_id": "V889R13-20261205T051632Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "116f9894c1a0443e90a62a1ba8e8dcfe"}, {"episode_id": "V889R13-20261205T051632Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "01b459caf8414a23b5915ce4137eb264"}, {"episode_id": "V889R13-20261205T051632Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "acc8953a966941c38f408aa3c1ffaa26"}, {"episode_id": "V889R13-20261205T051632Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "bb5b7413d09c44419147fd56229e183a"}, {"episode_id": "V889R13-20261205T051632Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "85ac9c272bb14afbb242b4780b65f981"}, {"episode_id": "V889R13-20261205T051632Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "253d9994135b4e8a9af755de5a16533c"}, {"episode_id": "V889R13-20261205T051632Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "ab09e41ba6fd4da18a530aee681b7fd0"}, {"episode_id": "V889R13-20261205T051632Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "12f68bdcde95404d944f8cffdc0bde9e"}, {"episode_id": "V889R13-20261205T051632Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "cc846b897b9c4d65ba4dd93d0a66cf31"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "1f519fb987f34d0f9bc6f05200271715"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "fd1ef850ccd5414aae11d86df6b62d10"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "1d4d98bdcfad4c5091d064839d25f038"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "a69e1d7a82564a669e8a9869deb8ac04"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ff435056005f45aab9243733a3dfe91f"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "a9324ab07a714f1b99a355dee5b749ec"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "4bfc04c88fc5438fadc0dc8fb443f7a2"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "f4ed8cc99c0d41c7a7da4fed53635e6f"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "7fa00a175401455c825326d582737402"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "32436959653f42f58a138e6e13d11d68"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "82595232e4de46febf23c410c2c9780c"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "f88367167f1d4fcc8009aa11b262cc83"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "5e4968c36ae140e59a7ff5a58714c9a2"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "e8e1b1282ce24859a795aef3a98e7641"}, {"episode_id": "V889R13-20261205T051632Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "73d5995e08994986a40036dab33ddb9c"}], "proposals": 86, "requests": 95, "responses": 95, "unmatched": 35}`
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `094d471deee54dcb875a65abbf58ea3c` at `300.7208898940007s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `dd6e8c96bf584aa8b8150ad58355d146` at `300.72094087000005s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `e8a3153652184b0a831a78789bdecd4f` at `300.72100070200395s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `249ed44b06b0488b88960625e114905b` at `300.7210612659692s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `f33bb6d0b7154812b1ae894182a3adaa` at `300.7211230020039s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_blarglike/trace.jsonl` event `142fd98d187b471cb88ec6ac1307e0d1` at `300.5082127589849s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_blarglike/trace.jsonl` event `90b2de3a83b647caa0e64c931aa24f6c` at `300.50826103898s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_blarglike/trace.jsonl` event `b1e65aaaf71846a5a9e3ca52a74a5460` at `300.5083078069729s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_blarglike/trace.jsonl` event `ee123d8faa1a4bd2a8a8b6d787265a59` at `300.50835354300216s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_blarglike/trace.jsonl` event `4c00b71080bd4e91a1fa3956e7ccc62b` at `300.50836484500905s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_blarglike/trace.jsonl` event `6d47901b38e34ee384b5b9868ef5423a` at `300.5084127250011s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_cavebots/trace.jsonl` event `9dedf19a2e1a43c5b9cce20a058ce46c` at `301.60597396997036s`.

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 8.4, "end_s": 299.8012, "first_observation_id": "V889R13-20261205T051632Z_r01_blarglike:1456", "game_id": "blarglike", "last_observation_id": "V889R13-20261205T051632Z_r01_blarglike:1498", "lifecycle_owned": false, "preceding_execution_id": "cd0f63734af3494db86148532742f603:95137315", "start_s": 291.4008}, {"duration_s": 20.599, "end_s": 71.8007, "first_observation_id": "V889R13-20261205T051632Z_r01_cavebots:255", "game_id": "cavebots", "last_observation_id": "V889R13-20261205T051632Z_r01_cavebots:357", "lifecycle_owned": false, "preceding_execution_id": "cd834bae185441bebe7e2f1723a62387:720c2c17", "start_s": 51.2013}, {"duration_s": 22.201, "end_s": 196.602, "first_observation_id": "V889R13-20261205T051632Z_r01_cavebots:871", "game_id": "cavebots", "last_observation_id": "V889R13-20261205T051632Z_r01_cavebots:981", "lifecycle_owned": false, "preceding_execution_id": "faf43d9c352e41ec961c737727ef6f19", "start_s": 174.4007}, {"duration_s": 23.0, "end_s": 115.2014, "first_observation_id": "V889R13-20261205T051632Z_r01_off_line:460", "game_id": "off_line", "last_observation_id": "V889R13-20261205T051632Z_r01_off_line:574", "lifecycle_owned": false, "preceding_execution_id": "55229931502b46a9887e599d28439d94:d2294fb7", "start_s": 92.201}]`
Evidence: `episodes/V889R13-20261205T051632Z_r01_blarglike/trace.jsonl` event `efd4261decda4d58befbd77d56d6dbf9` at `291.4008s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_cavebots/trace.jsonl` event `8b0ac2490ea9461c98c19dece4464185` at `51.2013s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_cavebots/trace.jsonl` event `cb866fce6d5c44f8b6c6fe84c5c2c0da` at `174.4007s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_off_line/trace.jsonl` event `a0d33706f8f7433ba78758b211e7ab78` at `92.201s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "cavebots": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 605, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 672, "effective_actions": 605, "physical_inputs": 1588, "selected_decisions": 1495}, "blarglike": {"completed_actions": 642, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1486, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 643, "effective_actions": 642, "physical_inputs": 1287, "selected_decisions": 1486}, "cavebots": {"completed_actions": 450, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 593, "effective_actions": 450, "physical_inputs": 1154, "selected_decisions": 1495}, "off_line": {"completed_actions": 287, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1473, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 287, "effective_actions": 287, "physical_inputs": 1349, "selected_decisions": 1473}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5566480446927374, "execution_states": {"cancelled": 2491, "completed": 1984}, "terminal_executions": 4475}`
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `8e039db536834b518945e42d0a09a149` at `2.1205053930170834s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `a13024f41c8340edbfc734d0d558efb1` at `2.1305337449884973s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `cd10bfc0c8224c20ae3c553e85b35cfa` at `2.531811786000617s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `d030b4db3ff441bfa1a2c81d1ac19132` at `2.5415233619860373s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `30d5b6eaa3fa49c5b1719ab253486b40` at `2.9186647160095163s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `c168beaa2aa347db95b4e3553f9ec2d6` at `2.9314679370145313s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `fcfbb861a9cd4daab52fee7be415f23b` at `3.334767420019489s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `5fa73026f1044211be983975018abb4b` at `3.3474453049711883s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `f5142a0616bb4c7197da89adf70d935b` at `3.7333732749684714s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `d5aea0bbb12c46a8b3275466e227b0a3` at `3.7456894100178033s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `aae9c0e781e3489bb9d66fa3b487c50c` at `4.1418155310093425s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `1b1a218a649f40a892f9b7bacd752057` at `4.152953630022239s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 64 of 64 eligible samples. 0 violated the rule.
Value: `{"eligible": 64, "verified": 64}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 15 of 15 eligible samples. 0 violated the rule.
Value: `{"eligible": 15, "verified": 15}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1632 of 1632 eligible samples. 0 violated the rule.
Value: `{"eligible": 1632, "verified": 1632}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 36}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 92, "games": {"asteroid_capitalist": {"count": 25, "median_s": 10.834368, "p95_s": 16.681958}, "blarglike": {"count": 15, "median_s": 8.481622, "p95_s": 41.182845}, "cavebots": {"count": 22, "median_s": 7.0321975000000005, "p95_s": 23.90847}, "off_line": {"count": 30, "median_s": 6.335183000000001, "p95_s": 12.165472}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5381, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889R13-20261205T051632Z_r01_asteroid_capitalist": 19.917484550969675, "V889R13-20261205T051632Z_r01_blarglike": 38.90422065497842, "V889R13-20261205T051632Z_r01_cavebots": 25.795684114971664, "V889R13-20261205T051632Z_r01_off_line": 44.771034459990915}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.601s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.618/299.618s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.5999, "observed_s": 299.5999}, "blarglike": {"fraction": 0.9953254448337403, "lifecycle_s": 299.6007, "observed_s": 298.2002}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.6176, "observed_s": 299.6176}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.60060000000004, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 252.200/299.601s=0.842 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5999, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6007, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6176, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.8417890351354435, "lifecycle_s": 299.60060000000004, "observed_s": 252.20049999999998, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889R13-20261205T051632Z_r01_asteroid_capitalist": 19.917484550969675, "V889R13-20261205T051632Z_r01_blarglike": 38.90422065497842, "V889R13-20261205T051632Z_r01_cavebots": 25.795684114971664, "V889R13-20261205T051632Z_r01_off_line": 44.771034459990915}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889R13-20261205T051632Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 19.000514051003847, "first_observation_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.017609039961826056, "provisional_before_first_decision": true, "validated_objective_delay_s": 19.00027473003138}, "V889R13-20261205T051632Z_r01_blarglike": {"actionable_guidance_delay_s": 38.20107482699677, "first_observation_id": "V889R13-20261205T051632Z_r01_blarglike:0", "objective_request_delay_s": 10.010219549003523, "provisional_before_first_decision": true, "validated_objective_delay_s": 38.20083732000785}, "V889R13-20261205T051632Z_r01_cavebots": {"actionable_guidance_delay_s": 24.000782203045674, "first_observation_id": "V889R13-20261205T051632Z_r01_cavebots:0", "objective_request_delay_s": 0.0107968530501239, "provisional_before_first_decision": true, "validated_objective_delay_s": 24.000531380996108}, "V889R13-20261205T051632Z_r01_off_line": {"actionable_guidance_delay_s": 44.20062143699033, "first_observation_id": "V889R13-20261205T051632Z_r01_off_line:0", "objective_request_delay_s": 24.405099889962003, "provisional_before_first_decision": true, "validated_objective_delay_s": 44.200373699946795}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `afea970c0d1a43ddb1674007ea4573ac` at `Nones`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_blarglike/trace.jsonl` event `8b75959b3e854f03b402bf2bcde7141f` at `Nones`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_cavebots/trace.jsonl` event `ff2ab3b55fe747ceb97cb1605ec29810` at `Nones`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_off_line/trace.jsonl` event `1f6530261195463fbd851f0a03fa3ec8` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 3640, "association_rate": 0.0, "associations": [{"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "61f94c1c7fc242bead02ff7acd28a9d9", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "bf4b3ad0143c40c5bd286cdbae86e66b", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "51790a72ef714e41be9a24b4f02424fd", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "e630d4876a2045e2af0554763785417b", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "85487fae390c4e8a827b113722dcdf90", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "c4eb442ac1454431a2de53cf4fa50647", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "829ff336c8484c50a3dbf48edb2b9560", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "ffca3611d6294aa2a459e25872ea6875", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "e4126714e59f423a8913a292324d8810", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "c8a3f009fd8649a4b594d6c876a0ae31", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "aa5f1dd4e8fc4a838c476c8b0fe4a689", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "c73a4caccf964c78961747031ab0abcb", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "73b5a0ff47ee4a94938d98fb2a5ef820", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "3c27a848c5c3456db5ce539da7d12b0f", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "809a478b4f854c14b4a6435a3b3944b2", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "51a1155292e446dc8f7a8215a7fe0cd8", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "9f2f628699844b87a72340e10c72aae7", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "07731b9bb8554ccb89b25ddce3e2b961", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "befbef68bc234999a814cd3e1ee1aa0f", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "954ed95ed466409b92b6ff624cd1e5f8", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "8ef5ccec0d90463cb116e279e3c183ef", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "85d7b27afddd41f4b8dec36b7dbd1329", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "c05ed874032e4e639d0dd767e6095f44", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "6d059392efcc424cac0935b2f6bb6d5e", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "8ea8be4402b442fe9e7683048f69393b", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "615ef7f2520147bd87a74ddfa9c3dcce", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "7fca54f47f2b4b77b06cedb517ee3ac7", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "a254373319694697aa3ce9ba9db0870a", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "61d5559fbfca462798521b8594b8df5b", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "81ea4f78a13e4ba5936df6b590353c3e", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "815ce711394f45bdaf401011fd1154ab", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}, {"episode_id": "V889R13-20261205T051632Z_r01_asteroid_capitalist", "guidance_event_id": "aec753ee89a34651b5515771313bf450", "guidance_request_id": "c37a9d1a96b34336b242f67a48adcc31", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `61f94c1c7fc242bead02ff7acd28a9d9` at `35.20094692602288s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `bf4b3ad0143c40c5bd286cdbae86e66b` at `35.40102278103586s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `51790a72ef714e41be9a24b4f02424fd` at `35.600978730013594s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `e630d4876a2045e2af0554763785417b` at `35.80097645800561s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `85487fae390c4e8a827b113722dcdf90` at `36.001215731026605s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `c4eb442ac1454431a2de53cf4fa50647` at `36.20117958501214s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `829ff336c8484c50a3dbf48edb2b9560` at `36.400827084027696s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `ffca3611d6294aa2a459e25872ea6875` at `36.60065050399862s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `e4126714e59f423a8913a292324d8810` at `36.800522465026006s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `c8a3f009fd8649a4b594d6c876a0ae31` at `37.00051306904061s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `aa5f1dd4e8fc4a838c476c8b0fe4a689` at `37.201235770015046s`.
Evidence: `episodes/V889R13-20261205T051632Z_r01_asteroid_capitalist/trace.jsonl` event `c73a4caccf964c78961747031ab0abcb` at `37.40130810800474s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 20/20.
Value: `{"discovery_events": 20, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 215}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 215}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 215, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 450}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 215, "score_samples": 1193}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 1516, "events": 7082, "malformed": 0, "scene_transitions": 2, "trial_events": 5564}`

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
| F7-01 | Decision cadence against the 200 ms target | Partial | R-04 | PASS |
| F7-02 | Missed decision boundaries and scheduling gaps | Covered | R-04 | PASS |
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


