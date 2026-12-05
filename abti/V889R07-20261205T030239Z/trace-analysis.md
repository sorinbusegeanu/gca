# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E07", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889R07-20261205T030239Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.10954769970835111, "errors": [], "expected_aggregate": 0.10954769970835111, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.8.9-E06"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 44535, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 23251405, "dropped": 0, "dropped_essential": 0, "events": 11945, "flush_complete": true, "flush_duration_s": 8.675298886373639e-05, "instrumentation_overhead_s": 0.5489462960977107, "producer_overhead_s": 0.03463977004867047, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 161, "saturation": 0, "serialization_s": 0.3524889899417758, "total_instrumentation_overhead_s": 0.5835860661463812, "trace_bytes": 23251405, "write_errors": 0, "writer_busy_s": 1.1951436094823293, "writer_terminated": true, "written": 11945}, {"bytes_written": 21190201, "dropped": 0, "dropped_essential": 0, "events": 11724, "flush_complete": true, "flush_duration_s": 5.8149045798927546e-05, "instrumentation_overhead_s": 0.4816540937172249, "producer_overhead_s": 0.03250167006626725, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 72, "saturation": 0, "serialization_s": 0.3454790057730861, "total_instrumentation_overhead_s": 0.5141557637834921, "trace_bytes": 21190201, "write_errors": 0, "writer_busy_s": 0.886257239675615, "writer_terminated": true, "written": 11724}, {"bytes_written": 21745934, "dropped": 0, "dropped_essential": 0, "events": 11115, "flush_complete": true, "flush_duration_s": 8.663302287459373e-05, "instrumentation_overhead_s": 0.526865593448747, "producer_overhead_s": 0.0331237789359875, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 133, "saturation": 0, "serialization_s": 0.3452322094235569, "total_instrumentation_overhead_s": 0.5599893723847345, "trace_bytes": 21745934, "write_errors": 0, "writer_busy_s": 0.9597473720205016, "writer_terminated": true, "written": 11115}, {"bytes_written": 18868827, "dropped": 0, "dropped_essential": 0, "events": 9747, "flush_complete": true, "flush_duration_s": 6.775703513994813e-05, "instrumentation_overhead_s": 0.3802345464937389, "producer_overhead_s": 0.02372528286650777, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 172, "saturation": 0, "serialization_s": 0.23067981359781697, "total_instrumentation_overhead_s": 0.40395982936024666, "trace_bytes": 18868827, "write_errors": 0, "writer_busy_s": 0.49024803790962324, "writer_terminated": true, "written": 9747}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.05736269396264176, "p95_s": 0.104572, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.007961473148765844, "p95_s": 0.017901, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3919, "mean_s": 0.271179617078611, "p95_s": 0.3190795051632449, "threshold_s": 2.0}`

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
Evidence: `episodes/V889R07-20261205T030239Z_r01_cavebots/trace.jsonl` event `d22fce11a3c94ce28b3db124a8214863` at `301.59282802103553s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_cavebots/trace.jsonl` event `18a47527aa5045d9a8589533533c7503` at `301.5929016090231s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_off_line/trace.jsonl` event `3a69f7efa08e4bfaa94430f4ae429477` at `300.36148968402995s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_off_line/trace.jsonl` event `1d8d6e26563f4c58a9fa63d3c66723c1` at `300.3616853810381s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_off_line/trace.jsonl` event `0fcb8c58141944ffac49b24836c80823` at `300.361990194011s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_off_line/trace.jsonl` event `346376c095344379ba263ccd9a863bbf` at `300.3621678780182s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "d0e7fbe816304373950cb5e255134c4c"}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "27f7954a7bb640bc927c9b2bb70d407a"}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "a49dfcfdd24649318f84c8dadfaffc7e"}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "66896da97e1d4f15a965c5a9f6e5ac86"}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "d2fea22340ea4118b3697ca534661e7a"}, {"episode_id": "V889R07-20261205T030239Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "ce78e6c141654f95afb8e9f59117d3c0"}, {"episode_id": "V889R07-20261205T030239Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "6f47f5548ed544c09ef8f1c1d1e2be54"}, {"episode_id": "V889R07-20261205T030239Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "c1f56273fc9e4cd49ebe26a4b0073ebc"}, {"episode_id": "V889R07-20261205T030239Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "e16fa130a41e4e0883f7ebfa0c3743c3"}, {"episode_id": "V889R07-20261205T030239Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "b790e124c60c4d8299a9a924bf6cccc5"}, {"episode_id": "V889R07-20261205T030239Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "3d5ee84b27b343eaba8a8d3c40cf512f"}, {"episode_id": "V889R07-20261205T030239Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "040f7e92573541ad8bae7ab664b96987"}, {"episode_id": "V889R07-20261205T030239Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "6860a5ffee7f45c59b36d871c5c70eba"}, {"episode_id": "V889R07-20261205T030239Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "bfa241059b114fe6b33c4c16270e7135"}, {"episode_id": "V889R07-20261205T030239Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "de8f0a94025246dfa56bd9d986d2636e"}, {"episode_id": "V889R07-20261205T030239Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "5bec9cffdcdd49ceb3890d48fd2f0889"}, {"episode_id": "V889R07-20261205T030239Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "c7cf84aa234e47449d1266ee9ece07b2"}, {"episode_id": "V889R07-20261205T030239Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "2a183830ff8f4b489ae4de2fb056e30b"}, {"episode_id": "V889R07-20261205T030239Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "1eb5d012212b49ff8e68b9629c6f9ebc"}, {"episode_id": "V889R07-20261205T030239Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "a7b4edab86e341659d512f05b68e39a3"}, {"episode_id": "V889R07-20261205T030239Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "576ba5faade244d6b5b9a770afa899f4"}, {"episode_id": "V889R07-20261205T030239Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "958ad5486cf949818623e2972899c793"}, {"episode_id": "V889R07-20261205T030239Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "e61ca979739d4100aa38514553651221"}, {"episode_id": "V889R07-20261205T030239Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "c60479b3d7154dae9977729b28f3b3da"}, {"episode_id": "V889R07-20261205T030239Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "08962d88e42a4662aab056481c10a19e"}, {"episode_id": "V889R07-20261205T030239Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b2f0f50b2efb4866b2674a47a4f3d230"}, {"episode_id": "V889R07-20261205T030239Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "09ea9c88662f41e9a477daf61e51456a"}, {"episode_id": "V889R07-20261205T030239Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "f3ae07f1f72341398979ea8d0520eb37"}, {"episode_id": "V889R07-20261205T030239Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "bb72a8517a6d430386d7074ad1d6f2c9"}, {"episode_id": "V889R07-20261205T030239Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "daab9e2f5a0543e29bf69b85c92a2bf4"}, {"episode_id": "V889R07-20261205T030239Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "a71d80ef6bda41cc8012bb55db50fed6"}, {"episode_id": "V889R07-20261205T030239Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "9ba99bfafcee4a1c9322f2b1f93847f3"}], "proposals": 72, "requests": 81, "responses": 81, "unmatched": 32}`
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `5cb086a215cf4babb314bdd5cb60a951` at `300.687158567016s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `355ea7b42ed940a18c1c666ef04f4982` at `300.68720982404193s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `58913b53d4ad4c45b83a451864621e23` at `300.68726643000264s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `932f50a36dcb4b4e89dbc8cac26eaee8` at `300.6873702950543s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `c01355d4ce584b4a848c96de7bd9b054` at `300.68739756703144s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_blarglike/trace.jsonl` event `2c0c77ca8c1f4d3692b5ffe0fcc20729` at `300.51986055099405s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_blarglike/trace.jsonl` event `acd84ffbc86c42db806c39f9cb83fe90` at `300.5199121980113s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_blarglike/trace.jsonl` event `53e950edfa5349b6b78e5924f9b7d54a` at `300.5199568410171s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_blarglike/trace.jsonl` event `6b05f44da1504ea589b5b108e10ab216` at `300.5199677320197s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_blarglike/trace.jsonl` event `bc6baeedbe13402ead8aaba0601eedf2` at `300.5200108230347s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_blarglike/trace.jsonl` event `29c15cd0a2a947eb92cada9a18bafd07` at `300.52002165303566s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_blarglike/trace.jsonl` event `ea8d3d4e432747d383252f1ef48bd857` at `300.520090111997s`.

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 18.201, "end_s": 282.0012, "first_observation_id": "V889R07-20261205T030239Z_r01_blarglike:1318", "game_id": "blarglike", "last_observation_id": "V889R07-20261205T030239Z_r01_blarglike:1408", "lifecycle_owned": false, "preceding_execution_id": "46ff4ac4c9d14d28a1ff208dfee851ad:387341f6", "start_s": 263.8003}]`
Evidence: `episodes/V889R07-20261205T030239Z_r01_blarglike/trace.jsonl` event `cbd3eb818d7749b78e3ebf52931467c8` at `263.8003s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 532, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1497, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 598, "effective_actions": 532, "physical_inputs": 1498, "selected_decisions": 1497}, "blarglike": {"completed_actions": 610, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1489, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 611, "effective_actions": 610, "physical_inputs": 1223, "selected_decisions": 1489}, "cavebots": {"completed_actions": 393, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 549, "effective_actions": 393, "physical_inputs": 1378, "selected_decisions": 1495}, "off_line": {"completed_actions": 307, "completed_without_physical_dispatch": 1, "cpu_opportunities": 1476, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 306, "effective_actions": 307, "physical_inputs": 1453, "selected_decisions": 1476}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5304613815957175, "execution_states": {"cancelled": 2081, "completed": 1842}, "terminal_executions": 3923}`
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `767c9de395fc458a83f0b8659c2b4bb6` at `1.6834162840386853s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `0723a369a708491fadcd0cbe032331e9` at `1.69210635102354s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `e73fa8b2ba2943d2a979c2eb588cf80d` at `2.0930844450485893s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `3d937aa9bc0b4441adfd2b6661581ca9` at `2.1025634960387833s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `c566616a02484e27a8f529e02666ff2d` at `2.491727749002166s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `963a287f8eee4a59b24f0916a8794186` at `2.5064808150054887s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `ba0ad2dff370435da5a24d6121ab5c22` at `2.8970242920331657s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `369b9167dd5d4b6486a46786186aad11` at `2.908641061047092s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `ea297c5dcdc9484693844ab1c3390248` at `3.2996833360521123s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `6f552d503cc344a49d63a8a1a6163cd6` at `3.3108699270524085s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `b4a0ab22a16943c497fdf7c61723a198` at `3.692375612037722s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `b5277a8ddc8b4607bb2bcde429b7f2e4` at `3.703021797002293s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 49 of 49 eligible samples. 0 violated the rule.
Value: `{"eligible": 49, "verified": 49}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 9 of 9 eligible samples. 0 violated the rule.
Value: `{"eligible": 9, "verified": 9}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1348 of 1348 eligible samples. 0 violated the rule.
Value: `{"eligible": 1348, "verified": 1348}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 29}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 78, "games": {"asteroid_capitalist": {"count": 23, "median_s": 9.400569, "p95_s": 19.084198}, "blarglike": {"count": 12, "median_s": 26.6296115, "p95_s": 40.455507}, "cavebots": {"count": 20, "median_s": 11.0294515, "p95_s": 26.046684}, "off_line": {"count": 23, "median_s": 9.606467, "p95_s": 27.543158}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5596, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889R07-20261205T030239Z_r01_asteroid_capitalist": 22.083306700049434, "V889R07-20261205T030239Z_r01_blarglike": 33.11274921800941, "V889R07-20261205T030239Z_r01_cavebots": 20.19142925203778, "V889R07-20261205T030239Z_r01_off_line": 41.5589068600093}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6002, "observed_s": 299.6002}, "blarglike": {"fraction": 0.995325770810567, "lifecycle_s": 299.60020000000003, "observed_s": 298.19980000000004}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.6002, "observed_s": 299.6002}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.6001, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.401/299.600s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6002, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60020000000003, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6002, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859826482033885, "lifecycle_s": 299.6001, "observed_s": 295.4005, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889R07-20261205T030239Z_r01_asteroid_capitalist": 22.083306700049434, "V889R07-20261205T030239Z_r01_blarglike": 33.11274921800941, "V889R07-20261205T030239Z_r01_cavebots": 20.19142925203778, "V889R07-20261205T030239Z_r01_off_line": 41.5589068600093}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889R07-20261205T030239Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 21.201270570978522, "first_observation_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.018778964993543923, "provisional_before_first_decision": true, "validated_objective_delay_s": 21.201022494991776}, "V889R07-20261205T030239Z_r01_blarglike": {"actionable_guidance_delay_s": 32.40125368500594, "first_observation_id": "V889R07-20261205T030239Z_r01_blarglike:0", "objective_request_delay_s": 10.008116092009004, "provisional_before_first_decision": true, "validated_objective_delay_s": 32.40106307796668}, "V889R07-20261205T030239Z_r01_cavebots": {"actionable_guidance_delay_s": 18.401470228971448, "first_observation_id": "V889R07-20261205T030239Z_r01_cavebots:0", "objective_request_delay_s": 0.010073042998556048, "provisional_before_first_decision": true, "validated_objective_delay_s": 18.401161448971834}, "V889R07-20261205T030239Z_r01_off_line": {"actionable_guidance_delay_s": 41.00046778295655, "first_observation_id": "V889R07-20261205T030239Z_r01_off_line:0", "objective_request_delay_s": 18.60424106795108, "provisional_before_first_decision": true, "validated_objective_delay_s": 41.00008267897647}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `b3b76616a97647c89fbdeacceae09ed6` at `Nones`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_blarglike/trace.jsonl` event `83176076310f42db96c226570ee0194d` at `Nones`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_cavebots/trace.jsonl` event `aa3e07fee91446dda3cd9398ce37a6b4` at `Nones`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_off_line/trace.jsonl` event `e9a62b578d734b37a9f258013abf3ba5` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 2728, "association_rate": 0.0, "associations": [{"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "560c20d7e6d14cf7949e06dff45c1815", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "6e3f166ab21b41e49d7ce69c48bded9e", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "253c2ee0f7e94f6cb64b910586827f46", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "9615936a2b9f44c985f1f6b8780cfb52", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "de2262e2ac574d60bff93c19f86975b9", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "64081f2b26bf42fc87eac84ebe85b7da", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "b1b0ada9122a458988b81e3721f43371", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "2548218d04b44490976227373a030f8d", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "ffaf5fbdaba4461b9dbc2f0fa8817bcd", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "cdd20501f3644fa58aaff262f256a151", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "7802d28141ba4929abf4a718c58c8fc0", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "0d1fe4af21714a4fb06bfcd1fabb6b01", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "823906df20304c20892bfef10a1c67f2", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "a966570c93514ecc9802baf1359c9d09", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "bd8477b71fae4279bb05d74f99b70a83", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "d0c9053854c74ce396f402e2e753ca5e", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "a85751f89efe4e20a5f44054539cdca2", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "3957257255704d8884303ce70a5f4b50", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "eb32ebd4259b474abbf261699793d1d4", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "fad485459cc34125bf8b0fbbdce96e83", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "509aa309942c46888db6c5b2c84aea76", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "94b3463cc2164aef95b53aed4fef35db", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "4f16cfba5d564575944b2af1adc6419d", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "3b509e25daed462fbabde1bd632db104", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "312bdf476e5945a7810a1929fd9e6c0d", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "a8badc5238c847f58e13328192c887a2", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "4424af655e28407e8dd3d65e30905473", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "ce0a16f5293d463f9e4c7c53758d0033", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "63d7da53c14b4bc6bc3cd7ff7dbbc0da", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "172684615c344cadb7f0ca454ca0f9cc", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "2ea453e7b5a44794906a5c8843e75dd1", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}, {"episode_id": "V889R07-20261205T030239Z_r01_asteroid_capitalist", "guidance_event_id": "c6d185e035374cf485a0b574da088685", "guidance_request_id": "f74730e6b6324426bfb94617b386440e", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `560c20d7e6d14cf7949e06dff45c1815` at `21.40181053901324s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `6e3f166ab21b41e49d7ce69c48bded9e` at `21.602140270988457s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `253c2ee0f7e94f6cb64b910586827f46` at `21.801004609034862s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `9615936a2b9f44c985f1f6b8780cfb52` at `22.00102235499071s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `de2262e2ac574d60bff93c19f86975b9` at `22.20099655800732s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `64081f2b26bf42fc87eac84ebe85b7da` at `22.40098085103091s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `b1b0ada9122a458988b81e3721f43371` at `22.602259817998856s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `2548218d04b44490976227373a030f8d` at `22.801506765012164s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `ffaf5fbdaba4461b9dbc2f0fa8817bcd` at `23.00084551400505s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `cdd20501f3644fa58aaff262f256a151` at `23.200896191992797s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `7802d28141ba4929abf4a718c58c8fc0` at `23.400528943981044s`.
Evidence: `episodes/V889R07-20261205T030239Z_r01_asteroid_capitalist/trace.jsonl` event `0d1fe4af21714a4fb06bfcd1fabb6b01` at `23.601202152029146s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 22/22.
Value: `{"discovery_events": 22, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 22}`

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
Value: `{"context_reuses": 736, "events": 5540, "malformed": 0, "scene_transitions": 1, "trial_events": 4803}`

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


