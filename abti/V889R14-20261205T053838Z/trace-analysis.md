# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E14", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889R14-20261205T053838Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.06524543409446579, "errors": [], "expected_aggregate": 0.06524543409446579, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E13"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 56483, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 29241490, "dropped": 0, "dropped_essential": 0, "events": 14398, "flush_complete": true, "flush_duration_s": 7.761601591482759e-05, "instrumentation_overhead_s": 0.7371535482234322, "producer_overhead_s": 0.03436545695876703, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 150, "saturation": 0, "serialization_s": 0.4687537460704334, "total_instrumentation_overhead_s": 0.7715190051821992, "trace_bytes": 29241490, "write_errors": 0, "writer_busy_s": 1.6320772971375845, "writer_terminated": true, "written": 14398}, {"bytes_written": 25971308, "dropped": 0, "dropped_essential": 0, "events": 14458, "flush_complete": true, "flush_duration_s": 5.8770005125552416e-05, "instrumentation_overhead_s": 0.623156760702841, "producer_overhead_s": 0.03386754839448258, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 118, "saturation": 0, "serialization_s": 0.4203368747839704, "total_instrumentation_overhead_s": 0.6570243090973236, "trace_bytes": 25971308, "write_errors": 0, "writer_busy_s": 1.2328049177885987, "writer_terminated": true, "written": 14458}, {"bytes_written": 28921131, "dropped": 0, "dropped_essential": 0, "events": 14230, "flush_complete": true, "flush_duration_s": 7.20660318620503e-05, "instrumentation_overhead_s": 0.743089294526726, "producer_overhead_s": 0.03305713093141094, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 117, "saturation": 0, "serialization_s": 0.4707237315014936, "total_instrumentation_overhead_s": 0.776146425458137, "trace_bytes": 28921131, "write_errors": 0, "writer_busy_s": 1.5453492394881323, "writer_terminated": true, "written": 14230}, {"bytes_written": 26852946, "dropped": 0, "dropped_essential": 0, "events": 13393, "flush_complete": true, "flush_duration_s": 4.388298839330673e-05, "instrumentation_overhead_s": 0.591040221392177, "producer_overhead_s": 0.025208265928085893, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 210, "saturation": 0, "serialization_s": 0.3358571479911916, "total_instrumentation_overhead_s": 0.6162484873202629, "trace_bytes": 26852946, "write_errors": 0, "writer_busy_s": 0.8083085343823768, "writer_terminated": true, "written": 13393}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5995, "mean_s": 0.05668405104253544, "p95_s": 0.106022, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5995, "mean_s": 0.008262556130108425, "p95_s": 0.017782, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4005, "mean_s": 0.2696072924338321, "p95_s": 0.31901247950736433, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 1 decision boundaries were missed.
Value: `{"attributed_boundaries": 1, "attribution": [{"clock": "recorded", "event_id": "58be647a4f8b41d59d6a78ba9d1f7440", "game": "cavebots", "missed": 1, "observation_id": "V889R14-20261205T053838Z_r01_cavebots:1146", "phase_overlap": {"decision": 1}, "previous_observation_id": "V889R14-20261205T053838Z_r01_cavebots:1145"}], "count": 1, "phase_boundary_overlaps": {"decision": 1}}`
Evidence: `episodes/V889R14-20261205T053838Z_r01_cavebots/trace.jsonl` event `58be647a4f8b41d59d6a78ba9d1f7440` at `229.6016076609958s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: 10 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 10, "post_episode_parse_failures": 10}`
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `098fc9f4007742b4b096e9d6d52bb04f` at `300.6994963880279s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_off_line/trace.jsonl` event `e1b4fd6e302d4e3986e8f56cb91eeba6` at `300.54595773498295s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_off_line/trace.jsonl` event `3d7899c7c3b94f23863f534ea32388ff` at `300.54620258603245s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_off_line/trace.jsonl` event `9e61f01d4b27430f95f98e146a9dfe6e` at `300.5462726280093s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_off_line/trace.jsonl` event `549ef12510fd42e5b173ba31ec16c262` at `300.54651241900865s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_off_line/trace.jsonl` event `72e1ec8aeeb9496b8b66ec49bcf58ce6` at `300.5465471140342s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_off_line/trace.jsonl` event `43004bb7904d4e86b40f51c3fec02751` at `300.5466859760345s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_off_line/trace.jsonl` event `9e4377f2018a483385d0ff3c01711fe0` at `300.54675361298723s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_off_line/trace.jsonl` event `299fd931b6284f7aa647ba5d7b4770d6` at `300.5468207990052s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_off_line/trace.jsonl` event `83d7ede4812148c598ea771860e626ab` at `300.5468976839911s`.

### T-04 — Tactical recommendation age and processing stages: FAIL
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.711891 s; successful requests 790/1900; stage samples 5100.
Value: `{"recommendation_age_s": {"count": 788, "max": 0.91277, "mean": 0.641103, "median": 0.639503, "p95": 0.711891, "p99": 0.878135}, "stage_latency_s": {"arbitration_to_dispatch_s": {"count": 42, "max": 0.231102, "mean": 0.192013, "median": 0.199632, "p95": 0.213439, "p99": 0.231102}, "capture_to_arbitration_s": {"count": 788, "max": 0.91277, "mean": 0.641103, "median": 0.639503, "p95": 0.711891, "p99": 0.878135}, "capture_to_completion_s": {"count": 790, "max": 0.750622, "mean": 0.531392, "median": 0.529389, "p95": 0.65564, "p99": 0.704894}, "inference_s": {"count": 790, "max": 0.469126, "mean": 0.38905, "median": 0.390141, "p95": 0.428957, "p99": 0.447417}, "preprocessing_s": {"count": 1900, "max": 0.031679, "mean": 0.011169, "median": 0.01062, "p95": 0.01669, "p99": 0.025378}, "queue_wait_s": {"count": 790, "max": 0.197757, "mean": 0.078851, "median": 0.069372, "p95": 0.182769, "p99": 0.19284}}, "submitted": 1900, "successful": 790}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 47, "cpu_agreement": 0, "dispatched": 42, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 267, "selected": 122, "visual_view_counts": {"crop": 2248, "overview": 1900}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "2e4ba39daf4743728bcd11561100676a"}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "a588d847ca4b4b669836be69ac0f921a"}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "559054edf7f8434a891727d0c41df3c1"}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "135219fbac1c4ed3bd928bdefe2b806a"}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "b664efdb59134811b70a608e9bb644f7"}, {"episode_id": "V889R14-20261205T053838Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "0bb725e503f449f1814292b7f7a21cf0"}, {"episode_id": "V889R14-20261205T053838Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "a7d4f0b91a8c45779cf65a697aa53178"}, {"episode_id": "V889R14-20261205T053838Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "ca298e8552b043bcac001f4d1d4d7dab"}, {"episode_id": "V889R14-20261205T053838Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "3f28a495e35b43bd8315d0ca8c1f8743"}, {"episode_id": "V889R14-20261205T053838Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "810914c085b8405783dfd9dae1ffaebe"}, {"episode_id": "V889R14-20261205T053838Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "56019a79990f437db37c226690367b0d"}, {"episode_id": "V889R14-20261205T053838Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "4c3a23fc291b44b5a89b797bbc786722"}, {"episode_id": "V889R14-20261205T053838Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "b0ecfa75e4f349c79290889fcd8256d1"}, {"episode_id": "V889R14-20261205T053838Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "973acd9f7a5048b5a0cee96333ad1f0b"}, {"episode_id": "V889R14-20261205T053838Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "e45f5fe6d1a345a490b3c6316ad95cd8"}, {"episode_id": "V889R14-20261205T053838Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "646b3cda37be4fc39fa2432830959c9f"}, {"episode_id": "V889R14-20261205T053838Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "b19452c8ab4c463facab036bd39061ea"}, {"episode_id": "V889R14-20261205T053838Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "16af8c8960ec4f99b35bf24d0ed42c48"}, {"episode_id": "V889R14-20261205T053838Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "4be0874433af4194859b60779bedb3ae"}, {"episode_id": "V889R14-20261205T053838Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "b85ff8e49e5c458e9b25c3c7e8c0c115"}, {"episode_id": "V889R14-20261205T053838Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "1634191d606a4090b1ebf7c63a8464ab"}, {"episode_id": "V889R14-20261205T053838Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "e2edf33bc32a4af597b097a4323f8db9"}, {"episode_id": "V889R14-20261205T053838Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "be44c31425084d29baef88dc76b2593c"}, {"episode_id": "V889R14-20261205T053838Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "7e02c505bff24f17909399a7220274f5"}, {"episode_id": "V889R14-20261205T053838Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "39c99a19ff1b4bf78d99c8ae8dcbb48a"}, {"episode_id": "V889R14-20261205T053838Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "9780e141cb8f480590ab10dac9e11911"}, {"episode_id": "V889R14-20261205T053838Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "1cbd03b2044441fa9a336468b213065a"}, {"episode_id": "V889R14-20261205T053838Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "8645e4a7b7bb4bfea199b683bea5498c"}, {"episode_id": "V889R14-20261205T053838Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "5b484ce087824a159eef1e4133e4c552"}, {"episode_id": "V889R14-20261205T053838Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "3c6aa7f6a27841aca6558728bd2a5cf1"}, {"episode_id": "V889R14-20261205T053838Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "9c420311c1504e13a2292bc4744410c4"}, {"episode_id": "V889R14-20261205T053838Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "779c45b173ec40d994c858b9eede6409"}], "proposals": 81, "requests": 94, "responses": 94, "unmatched": 32}`
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `55b224cfaf1245268cc926355eb98e08` at `300.69982389500365s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `4035629533014fcdb1172121e7d76fd5` at `300.69988442998147s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `7619258d72f342f0bed476d512aa478b` at `300.699949552014s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `6ba56d46ae614ce0bb0468ccb18e266b` at `300.7000060690334s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `8fe620c961c3415a8e6f80c74865fda6` at `300.700072585023s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_blarglike/trace.jsonl` event `ba05eafef81f425d9cc6c70c1653eacb` at `300.5702969740378s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_blarglike/trace.jsonl` event `852fe416852e429cb90650b00719242c` at `300.5703424499952s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_blarglike/trace.jsonl` event `f7c830c4275543f888b4888805b3e578` at `300.57038462004857s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_blarglike/trace.jsonl` event `aebee17056ab421a9d1a419c2ab88695` at `300.570426218037s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_blarglike/trace.jsonl` event `7bad4ba0bd844a759cf0c7ea43147fb1` at `300.5704661530326s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_blarglike/trace.jsonl` event `4e9ab6641d2744778b883c72846dd0ad` at `300.57047624205006s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_blarglike/trace.jsonl` event `2929cbf4fc314cf6b46da6d29809d985` at `300.57054347899975s`.

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 10.599, "end_s": 299.8004, "first_observation_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist:1445", "game_id": "asteroid_capitalist", "last_observation_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist:1498", "lifecycle_owned": false, "preceding_execution_id": "7c5b02cc904c4b2982230a41641d940a:a26e5480", "start_s": 289.2015}, {"duration_s": 17.601, "end_s": 262.6011, "first_observation_id": "V889R14-20261205T053838Z_r01_blarglike:1224", "game_id": "blarglike", "last_observation_id": "V889R14-20261205T053838Z_r01_blarglike:1311", "lifecycle_owned": false, "preceding_execution_id": "efc2f1511e1e44dd9788288ebb35cf75:8a068912", "start_s": 245.0003}, {"duration_s": 11.001, "end_s": 105.202, "first_observation_id": "V889R14-20261205T053838Z_r01_off_line:470", "game_id": "off_line", "last_observation_id": "V889R14-20261205T053838Z_r01_off_line:524", "lifecycle_owned": false, "preceding_execution_id": "d111a340f6e24b058be9d51fe766648f", "start_s": 94.2012}]`
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `7d7f458850f9448598b074696aeb9ec9` at `289.2015s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_blarglike/trace.jsonl` event `de25e004c3bc454e8ea6e638be837811` at `245.0003s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_off_line/trace.jsonl` event `06c63b8487ea451ba95fbb6dc8b89693` at `94.2012s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 494, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1497, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 552, "effective_actions": 494, "physical_inputs": 1363, "selected_decisions": 1497}, "blarglike": {"completed_actions": 605, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1489, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 606, "effective_actions": 605, "physical_inputs": 1213, "selected_decisions": 1489}, "cavebots": {"completed_actions": 465, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1493, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 554, "effective_actions": 465, "physical_inputs": 1394, "selected_decisions": 1493}, "off_line": {"completed_actions": 322, "completed_without_physical_dispatch": 3, "cpu_opportunities": 1471, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 319, "effective_actions": 322, "physical_inputs": 1360, "selected_decisions": 1471}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5295584933898728, "execution_states": {"cancelled": 2123, "completed": 1886}, "terminal_executions": 4009}`
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `437ba382a1cf4575a7d1e7fdb4efa5fe` at `1.6930632709991187s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `708d7f599d4642e69b9383f9b6a7eb34` at `1.7022269220324233s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `1e9ec931f3cc4579beef4b1b5c109e62` at `2.1021285940078087s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `1fe2f161783a4fe89c8f6f0a853a0db9` at `2.1111641239840537s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `5e764ee737594dccab71def8d61fe640` at `2.479678887000773s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `5f4c0f796a5d4043b93e4bf53cd03167` at `2.493128988018725s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `b10c6a73c96a4aa99905a8af46b5a4b1` at `2.8853965559974313s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `9c439829a36c412d94b152bcf687e0bc` at `2.8968463049968705s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `c1c48edf773e4f3fa4c919c8427e774d` at `3.279934732010588s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `e7428d0dbb734b0baef29e50282c17ea` at `3.2911987529951148s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `f3b72f7b734c47129f2fe269d28f5875` at `3.680474174034316s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `f8a9686bc2ec4a29aa450b198112fb52` at `3.6955343420268036s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5995 of 5995 eligible samples. 0 violated the rule.
Value: `{"eligible": 5995, "verified": 5995}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 66 of 66 eligible samples. 0 violated the rule.
Value: `{"eligible": 66, "verified": 66}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 17 of 17 eligible samples. 0 violated the rule.
Value: `{"eligible": 17, "verified": 17}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1397 of 1397 eligible samples. 0 violated the rule.
Value: `{"eligible": 1397, "verified": 1397}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 34}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 91, "games": {"asteroid_capitalist": {"count": 24, "median_s": 10.54012, "p95_s": 15.491293}, "blarglike": {"count": 14, "median_s": 17.9613195, "p95_s": 34.837432}, "cavebots": {"count": 24, "median_s": 8.078123999999999, "p95_s": 21.350409}, "off_line": {"count": 29, "median_s": 7.818195, "p95_s": 12.402119}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5595, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889R14-20261205T053838Z_r01_asteroid_capitalist": 17.879584299982525, "V889R14-20261205T053838Z_r01_blarglike": 33.728430824994575, "V889R14-20261205T053838Z_r01_cavebots": 21.812743605987635, "V889R14-20261205T053838Z_r01_off_line": 41.765997548995074}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.799/299.600s=0.997 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.5996, "observed_s": 299.5996}, "blarglike": {"fraction": 0.9973274339059752, "lifecycle_s": 299.5997, "observed_s": 298.799}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.60020000000003, "observed_s": 299.60020000000003}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.59920000000005, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.400/299.599s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5996, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5997, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60020000000003, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.985983941212126, "lifecycle_s": 299.59920000000005, "observed_s": 295.40000000000003, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889R14-20261205T053838Z_r01_asteroid_capitalist": 17.879584299982525, "V889R14-20261205T053838Z_r01_blarglike": 33.728430824994575, "V889R14-20261205T053838Z_r01_cavebots": 21.812743605987635, "V889R14-20261205T053838Z_r01_off_line": 41.765997548995074}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889R14-20261205T053838Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 17.00100210297387, "first_observation_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.018382295966148376, "provisional_before_first_decision": true, "validated_objective_delay_s": 17.00072957103839}, "V889R14-20261205T053838Z_r01_blarglike": {"actionable_guidance_delay_s": 33.00020712497644, "first_observation_id": "V889R14-20261205T053838Z_r01_blarglike:0", "objective_request_delay_s": 10.21022897597868, "provisional_before_first_decision": true, "validated_objective_delay_s": 32.999945710995235}, "V889R14-20261205T053838Z_r01_cavebots": {"actionable_guidance_delay_s": 20.00273546797689, "first_observation_id": "V889R14-20261205T053838Z_r01_cavebots:0", "objective_request_delay_s": 0.013116853020619601, "provisional_before_first_decision": true, "validated_objective_delay_s": 20.002507899014745}, "V889R14-20261205T053838Z_r01_off_line": {"actionable_guidance_delay_s": 41.20015772402985, "first_observation_id": "V889R14-20261205T053838Z_r01_off_line:0", "objective_request_delay_s": 17.603946388990153, "provisional_before_first_decision": true, "validated_objective_delay_s": 41.19993382296525}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `0b22543c15fe4dad8a51076f2fbaebe4` at `Nones`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_blarglike/trace.jsonl` event `7fb3b7977c6e4b7a8797ac22a984a62d` at `Nones`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_cavebots/trace.jsonl` event `47dec0245415409bad39e04955b340c9` at `Nones`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_off_line/trace.jsonl` event `b7804a648f7f409c94e3925147e98e9e` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 3734, "association_rate": 0.0, "associations": [{"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "edb16e9e191b4813a5ec819dcd6bf653", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "d2a3042d89384445bdb94c82b1641506", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "86826ba10411414b90c50d9ea0de2ab2", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "27f4a1140d9749f5ac52f509c4c1e732", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "fa8d3681c3ac44e4ad194c0d4d51212c", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "4551c6a5230b48bc820f2398bbbdf9bc", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "58a10cc49318434988b2265785929091", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "b5957d9f034c43ad90005f28e484ad82", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "98d0d9cfec5a42fea698540a2134f86c", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "50ac2dbda790456486ac3cc02355a067", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "54d3791faa7b46f4b9e85950c0e86bcb", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "171e07972ff144ba8dbe3b44444f03ae", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "c9d980bdc63d4e568056fd7bff7e449e", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "fc35899e09a844318730862aad148d7c", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "b33e48f8feb24c02b51422c7533aa947", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "f9a30373b0944fb98699319cdb921153", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "a161a58250884e78935373b4e769abc4", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "e93aeee3d63a4962851f095212ce88ec", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "4f34a6a8c568477ebbe9a4ab811951d5", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "2bbbd90945e24fefa796417d766c012c", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "1b6af83c0d09435f8cc702fd91a06e48", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "9a2aa1e118fb4c4d8e7132d34be38e09", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "35db2a2a07a8495da3a6c56d45251936", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "3aecace1beb64e90bfd31439b0a6ee48", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "b7f74d1ed54e49c484f8f70aa43723e6", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "8f899012611e457a8771c473ac0fcdf9", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "67b819ef934341129c3272f53fa26913", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "d320c855008f449896607c917f46da33", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "d7004786664a492fa3b6d6cae5e07e43", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "cd6a2956cacb4909b03c5dd9967cc0ed", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "9146441bf7b64e12bbd220419a672dd7", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}, {"episode_id": "V889R14-20261205T053838Z_r01_asteroid_capitalist", "guidance_event_id": "bafa973301d0425eb7447f2e0e73ecb8", "guidance_request_id": "eb6a4a9a21824907984fc82d3e6927db", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `edb16e9e191b4813a5ec819dcd6bf653` at `17.20113613898866s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `d2a3042d89384445bdb94c82b1641506` at `17.400934642995708s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `86826ba10411414b90c50d9ea0de2ab2` at `17.601421120984014s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `27f4a1140d9749f5ac52f509c4c1e732` at `17.800737229001243s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `fa8d3681c3ac44e4ad194c0d4d51212c` at `18.000687188003212s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `4551c6a5230b48bc820f2398bbbdf9bc` at `18.201342363026924s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `58a10cc49318434988b2265785929091` at `18.401025851024315s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `b5957d9f034c43ad90005f28e484ad82` at `18.60109279997414s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `98d0d9cfec5a42fea698540a2134f86c` at `18.80035716999555s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `50ac2dbda790456486ac3cc02355a067` at `19.001069854013622s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `54d3791faa7b46f4b9e85950c0e86bcb` at `19.201188109000213s`.
Evidence: `episodes/V889R14-20261205T053838Z_r01_asteroid_capitalist/trace.jsonl` event `171e07972ff144ba8dbe3b44444f03ae` at `19.401232265983708s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 21/21.
Value: `{"discovery_events": 21, "invalid": 0}`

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

### V82-08 — Evaluator isolation: PASS
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 21}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 1193}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 984, "events": 6043, "malformed": 0, "scene_transitions": 1, "trial_events": 5058}`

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


