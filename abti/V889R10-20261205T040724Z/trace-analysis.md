# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E10", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889R10-20261205T040724Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.09739492193057335, "errors": [], "expected_aggregate": 0.09739492193057335, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E09"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 44985, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 24326737, "dropped": 0, "dropped_essential": 0, "events": 12171, "flush_complete": true, "flush_duration_s": 0.00019888399401679635, "instrumentation_overhead_s": 0.5575301999924704, "producer_overhead_s": 0.03576553426682949, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 184, "saturation": 0, "serialization_s": 0.3636886075255461, "total_instrumentation_overhead_s": 0.5932957342592999, "trace_bytes": 24326737, "write_errors": 0, "writer_busy_s": 1.1877528987824917, "writer_terminated": true, "written": 12171}, {"bytes_written": 21533251, "dropped": 0, "dropped_essential": 0, "events": 11779, "flush_complete": true, "flush_duration_s": 7.433997234329581e-05, "instrumentation_overhead_s": 0.48132621234981343, "producer_overhead_s": 0.033561040298081934, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 101, "saturation": 0, "serialization_s": 0.34095488698221743, "total_instrumentation_overhead_s": 0.5148872526478954, "trace_bytes": 21533251, "write_errors": 0, "writer_busy_s": 0.9121487076045014, "writer_terminated": true, "written": 11779}, {"bytes_written": 21362916, "dropped": 0, "dropped_essential": 0, "events": 10916, "flush_complete": true, "flush_duration_s": 0.00011905399151146412, "instrumentation_overhead_s": 0.5067220997298136, "producer_overhead_s": 0.032755145395640284, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 133, "saturation": 0, "serialization_s": 0.356408650346566, "total_instrumentation_overhead_s": 0.5394772451254539, "trace_bytes": 21362916, "write_errors": 0, "writer_busy_s": 0.9806693164864555, "writer_terminated": true, "written": 10916}, {"bytes_written": 19803247, "dropped": 0, "dropped_essential": 0, "events": 10115, "flush_complete": true, "flush_duration_s": 5.653599509969354e-05, "instrumentation_overhead_s": 0.39552809827728197, "producer_overhead_s": 0.023799183196388185, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 158, "saturation": 0, "serialization_s": 0.23453951691044495, "total_instrumentation_overhead_s": 0.41932728147367015, "trace_bytes": 19803247, "write_errors": 0, "writer_busy_s": 0.5012126960791647, "writer_terminated": true, "written": 10115}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.05652366044029353, "p95_s": 0.103815, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.0075612454969979995, "p95_s": 0.01695, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3817, "mean_s": 0.26975097893040656, "p95_s": 0.31676274025812745, "threshold_s": 2.0}`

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
Observed: 4 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 4, "post_episode_parse_failures": 4}`
Evidence: `episodes/V889R10-20261205T040724Z_r01_off_line/trace.jsonl` event `08c6054ae2084e6eba3b675ce46e85e3` at `300.3697596290149s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_off_line/trace.jsonl` event `48f99981b7c140b4907c6b5d5b439fed` at `300.36987925402354s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_off_line/trace.jsonl` event `99e36110da234e5dacbbf789d00ce8bf` at `300.3700266110245s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_off_line/trace.jsonl` event `8c99dcf8428443e896b3122f8ca76a3d` at `300.3702446510433s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "b5beaad908d04be1a38b338cbfc39d2b"}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "2febe1ca449b421685698bd3980c99b6"}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "05e46a6c1b584a1288b27ea44c49e4ac"}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "c7ee11b6cf564734b83a5b2cafe29c44"}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "28498599fb3a4975a91bde767de07923"}, {"episode_id": "V889R10-20261205T040724Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "b1096ef8c5574cb981f98634c4f3b211"}, {"episode_id": "V889R10-20261205T040724Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "50fc8bcacbb94842840510ffc4815cd7"}, {"episode_id": "V889R10-20261205T040724Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "b09348b1192040a5bd51f3f75d14bdc8"}, {"episode_id": "V889R10-20261205T040724Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "afb89808715e44309d0300ed370e18bc"}, {"episode_id": "V889R10-20261205T040724Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "c7c1ebca127d4cbd97cede5631419683"}, {"episode_id": "V889R10-20261205T040724Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "c7c35058817e4ebd944c2acc348cfd9d"}, {"episode_id": "V889R10-20261205T040724Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "208eb4b41a4a4eaf97bdf4870101dec3"}, {"episode_id": "V889R10-20261205T040724Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "0be38c05c6a64eb38e9287eeb0b09716"}, {"episode_id": "V889R10-20261205T040724Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "86f81f3af61641ddb164a901d6694670"}, {"episode_id": "V889R10-20261205T040724Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "4a753c46bbad41c99b635424a5be945f"}, {"episode_id": "V889R10-20261205T040724Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "9badadb61373481b91b89bf0b7bebf7b"}, {"episode_id": "V889R10-20261205T040724Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "075976370b7a4ae480d3d1566475b730"}, {"episode_id": "V889R10-20261205T040724Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "66c280d229804355a913c404ba92fd3d"}, {"episode_id": "V889R10-20261205T040724Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "96b569bbe025438c8723004d2e6d1008"}, {"episode_id": "V889R10-20261205T040724Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "81778998ee5b41a08b1f7635a46d6717"}, {"episode_id": "V889R10-20261205T040724Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "3a92511a02fd4982bd598422d5f842e6"}, {"episode_id": "V889R10-20261205T040724Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "bfeadfd53ba34570bf1b34c0ccc33a56"}, {"episode_id": "V889R10-20261205T040724Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "e9a6fe3c037441b9ac2d2da55c5b03f0"}, {"episode_id": "V889R10-20261205T040724Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "5a2304f5f06349349a8ff65a6a04bdcc"}, {"episode_id": "V889R10-20261205T040724Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "6af112065f434267877f6b9becb72691"}, {"episode_id": "V889R10-20261205T040724Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "36d244b3c8654a3d900f19632200b039"}, {"episode_id": "V889R10-20261205T040724Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "c28175b265c64fc8a3f8816d7a44c28f"}, {"episode_id": "V889R10-20261205T040724Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "bdcc577bd23048bcbdc616b831f3a16d"}, {"episode_id": "V889R10-20261205T040724Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "dacaef1a20a04d28b3e0c92d7a853ca0"}, {"episode_id": "V889R10-20261205T040724Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "c39f669523574db4839a2d3367681a08"}, {"episode_id": "V889R10-20261205T040724Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "bbdc4e9efd6c4ad59cb2bbc474e02b15"}, {"episode_id": "V889R10-20261205T040724Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "3bb8622870bd4a0caabfa68eb84f8633"}], "proposals": 74, "requests": 80, "responses": 80, "unmatched": 32}`
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `c30b4c6344124325b4e212acebc4cfc8` at `300.6915302469861s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `03a180c2fa9247199cc5bfcc652bacbe` at `300.6915971119888s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `657c517d4b7c4fd29fcc78c4453d98bd` at `300.6916643989971s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `08b061b208d046869ec1b417dc4b0f66` at `300.6917173579568s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `2f28b6d4fabc4045a521b1684dd0724f` at `300.6917836429784s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_blarglike/trace.jsonl` event `fad32e8505e34a8bba3e7af7cc77a08f` at `300.5187485750066s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_blarglike/trace.jsonl` event `b9419a40c3114e23882d5a6da97db68e` at `300.51877709897235s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_blarglike/trace.jsonl` event `32b7e06a576c4627b1dbf04f37d90997` at `300.5188148400048s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_blarglike/trace.jsonl` event `579735208a044dc8be972d736ef91188` at `300.51882369600935s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_blarglike/trace.jsonl` event `ae717cfe615b4b65b426dc84d00005a7` at `300.518861146993s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_blarglike/trace.jsonl` event `5f0121c354c344a18e5c51df5657db4f` at `300.51887028396595s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_cavebots/trace.jsonl` event `ce5883312243461eadf9e81e6b03bf89` at `301.662666624994s`.

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 18.4, "end_s": 284.0005, "first_observation_id": "V889R10-20261205T040724Z_r01_blarglike:1327", "game_id": "blarglike", "last_observation_id": "V889R10-20261205T040724Z_r01_blarglike:1418", "lifecycle_owned": false, "preceding_execution_id": "3478e50e9eec4d96a8f7940d57252849:90b99207", "start_s": 265.6006}, {"duration_s": 22.001, "end_s": 165.6013, "first_observation_id": "V889R10-20261205T040724Z_r01_off_line:717", "game_id": "off_line", "last_observation_id": "V889R10-20261205T040724Z_r01_off_line:826", "lifecycle_owned": false, "preceding_execution_id": "4a7ead7b2e7a4544a5db1229be5a6dfa:4f125e93", "start_s": 143.6003}]`
Evidence: `episodes/V889R10-20261205T040724Z_r01_blarglike/trace.jsonl` event `687f9c4a9c2a4a2d8108673089456d53` at `265.6006s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_off_line/trace.jsonl` event `32b5a3a0fa7747cc8e660f05ff895c5d` at `143.6003s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 504, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1496, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 581, "effective_actions": 504, "physical_inputs": 1691, "selected_decisions": 1496}, "blarglike": {"completed_actions": 615, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1488, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 616, "effective_actions": 615, "physical_inputs": 1233, "selected_decisions": 1488}, "cavebots": {"completed_actions": 428, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 535, "effective_actions": 428, "physical_inputs": 1235, "selected_decisions": 1495}, "off_line": {"completed_actions": 288, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1476, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 288, "effective_actions": 288, "physical_inputs": 1363, "selected_decisions": 1476}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5192559601781503, "execution_states": {"cancelled": 1982, "completed": 1835}, "terminal_executions": 3817}`
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `7f794b9e3e1f4f0096a0ad69e9eda1bf` at `1.6895290069514886s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `0bf272cf261b45a89fde006607caaa84` at `1.6989846649812534s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `9e598850d3fe483b9e5f09d31b83dbbc` at `2.105314470943995s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `711f352256844aeab64af709947be604` at `2.1143213649629615s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `cf4fd58a0d244619bc6026a8949a62a4` at `2.4880372109473683s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `e20b7904cfbd4d2b89697694330afe60` at `2.5021735599730164s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `d1840214ab3849059d396c5c7d4cb07a` at `2.8957962639979087s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `29a701bbdea14485beae9305d06cb069` at `2.908724781998899s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `b41faa6156df454f9013a8641f03cdf5` at `3.286363242950756s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `bdb17b2148614c85a8d18560bbbf2ca7` at `3.2978747969609685s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `69236f5cd32545b6b5d04cff3e21135e` at `3.6965676229447126s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `4a0680a43ba9486a80841e16c0f9eb34` at `3.7085372079745866s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 52 of 52 eligible samples. 0 violated the rule.
Value: `{"eligible": 52, "verified": 52}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 11 of 11 eligible samples. 0 violated the rule.
Value: `{"eligible": 11, "verified": 11}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1343 of 1343 eligible samples. 0 violated the rule.
Value: `{"eligible": 1343, "verified": 1343}`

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
Value: `{"deadline_comparisons": 78, "games": {"asteroid_capitalist": {"count": 24, "median_s": 11.281809500000001, "p95_s": 18.757563}, "blarglike": {"count": 12, "median_s": 21.199781, "p95_s": 38.510459}, "cavebots": {"count": 18, "median_s": 12.529276, "p95_s": 29.697658}, "off_line": {"count": 24, "median_s": 6.200640999999999, "p95_s": 23.359994}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5403, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889R10-20261205T040724Z_r01_asteroid_capitalist": 19.68440077395644, "V889R10-20261205T040724Z_r01_blarglike": 49.30399215995567, "V889R10-20261205T040724Z_r01_cavebots": 19.457632286008447, "V889R10-20261205T040724Z_r01_off_line": 37.96811111702118}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.201/299.602s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6003, "observed_s": 299.6003}, "blarglike": {"fraction": 0.9953237899931108, "lifecycle_s": 299.6016, "observed_s": 298.2006}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.6002, "observed_s": 299.6002}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.6003, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.401/299.600s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6003, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6016, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6002, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859823237827198, "lifecycle_s": 299.6003, "observed_s": 295.4006, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889R10-20261205T040724Z_r01_asteroid_capitalist": 19.68440077395644, "V889R10-20261205T040724Z_r01_blarglike": 49.30399215995567, "V889R10-20261205T040724Z_r01_cavebots": 19.457632286008447, "V889R10-20261205T040724Z_r01_off_line": 37.96811111702118}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889R10-20261205T040724Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 18.801339917990845, "first_observation_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.016329623002093285, "provisional_before_first_decision": true, "validated_objective_delay_s": 18.801091058994643}, "V889R10-20261205T040724Z_r01_blarglike": {"actionable_guidance_delay_s": 48.601877546985634, "first_observation_id": "V889R10-20261205T040724Z_r01_blarglike:0", "objective_request_delay_s": 10.009562425024342, "provisional_before_first_decision": true, "validated_objective_delay_s": 48.601639950997196}, "V889R10-20261205T040724Z_r01_cavebots": {"actionable_guidance_delay_s": 17.601769278000575, "first_observation_id": "V889R10-20261205T040724Z_r01_cavebots:0", "objective_request_delay_s": 0.008840642985887825, "provisional_before_first_decision": true, "validated_objective_delay_s": 17.601479372009635}, "V889R10-20261205T040724Z_r01_off_line": {"actionable_guidance_delay_s": 37.40096320898738, "first_observation_id": "V889R10-20261205T040724Z_r01_off_line:0", "objective_request_delay_s": 14.203315035032574, "provisional_before_first_decision": true, "validated_objective_delay_s": 37.40075131104095}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `6eb5a8b421c248ae91e4fd19a0fb0c1e` at `Nones`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_blarglike/trace.jsonl` event `31713a52226742bab4d39d06e120daf5` at `Nones`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_cavebots/trace.jsonl` event `110e15a755f040c3b533bf426ebd6fee` at `Nones`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_off_line/trace.jsonl` event `1c4d57c0f26c4a13bd7a0e43daf35362` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 2983, "association_rate": 0.0, "associations": [{"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "ca8334005c904ca8a445a3714fb7852f", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "8f40b0cc9a814838b1e445a7f57ab94f", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "7052a37c7c1849fe86447fdf76acfddd", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "e465d226463c4c6a989938259c865b92", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "713dd08f0d9443edbdabf7856697108b", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "0afc5ce362ab41348c0f0a28920cb5dd", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "0c6d44fd4a2e438fb7667595876d56a1", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "390129a800a1447f8894bca89c58f487", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "277249d8d9f24b1ca27748a9f5e604d3", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "776862cc2cdb4bbca2ef1c77b483942b", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "53075fe10193412fa1bda60300b5e859", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "792b8f3054754341960b35f6e58abd80", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "edc3a496610d4c8a8de9e2f11e979ace", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "0d93319559a6492fb2adb99bbc42b902", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "b42fcceb8a9748d6b683c3162cabcbb5", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "19a4774d7bc34153b94bb5069b226dab", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "8be00c7606e54815af1d32a6b5592d7a", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "d8dd48b86118420e8a4417cef612d3cc", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "db8477e4751f41c6b6f02cfff3a54032", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "584b3155637f4e60902063b547828122", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "5afa1c8469ab44be9efd0696d172e544", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "0cf914cd03b0461691261985934b1719", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "be448315624b4902b838279947bdc2f3", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "f0578fc36d8b4cdaa1c427ae7131ec96", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "620f5693ad354a2d96edd7918519a0d3", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "f2e490b4e94049709dc250c94e488e6a", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "90e074b5420a4602801eda65ce7ab35e", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "05e7b4cecca54132a80ce10914334bee", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "18a798232ad44cd39365b0507e258c6e", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "173876bef9144f5db88b6ea1cde89177", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "58c4774e2a8747399253a8cfc435dbef", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}, {"episode_id": "V889R10-20261205T040724Z_r01_asteroid_capitalist", "guidance_event_id": "71e897ad92a44b57b75b950c38330d0f", "guidance_request_id": "ac6b8fbb3faf469f8c927a53d1330a9d", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `ca8334005c904ca8a445a3714fb7852f` at `19.00125621299958s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `8f40b0cc9a814838b1e445a7f57ab94f` at `19.201057119993493s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `7052a37c7c1849fe86447fdf76acfddd` at `19.401239643979352s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `e465d226463c4c6a989938259c865b92` at `19.600488603988197s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `713dd08f0d9443edbdabf7856697108b` at `19.800361946981866s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `0afc5ce362ab41348c0f0a28920cb5dd` at `20.00059874402359s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `0c6d44fd4a2e438fb7667595876d56a1` at `20.20041405799566s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `390129a800a1447f8894bca89c58f487` at `20.40099299798021s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `277249d8d9f24b1ca27748a9f5e604d3` at `20.601335423009004s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `776862cc2cdb4bbca2ef1c77b483942b` at `20.800792092981283s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `53075fe10193412fa1bda60300b5e859` at `21.000645038031507s`.
Evidence: `episodes/V889R10-20261205T040724Z_r01_asteroid_capitalist/trace.jsonl` event `792b8f3054754341960b35f6e58abd80` at `21.20047203399008s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 22/22.
Value: `{"discovery_events": 22, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 193}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 193}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 193, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 408}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 193, "score_samples": 1193}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 703, "events": 5632, "malformed": 0, "scene_transitions": 1, "trial_events": 4928}`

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


