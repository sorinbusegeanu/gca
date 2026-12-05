# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E08", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889R08-20261205T032434Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0893188264689145, "errors": [], "expected_aggregate": 0.0893188264689145, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E07"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 45183, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 23106699, "dropped": 0, "dropped_essential": 0, "events": 11762, "flush_complete": true, "flush_duration_s": 5.842896644026041e-05, "instrumentation_overhead_s": 0.5373840074171312, "producer_overhead_s": 0.035286510828882456, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 164, "saturation": 0, "serialization_s": 0.3516181442537345, "total_instrumentation_overhead_s": 0.5726705182460137, "trace_bytes": 23106699, "write_errors": 0, "writer_busy_s": 1.0790500274742953, "writer_terminated": true, "written": 11762}, {"bytes_written": 21631302, "dropped": 0, "dropped_essential": 0, "events": 11775, "flush_complete": true, "flush_duration_s": 6.40999642200768e-05, "instrumentation_overhead_s": 0.4884674694039859, "producer_overhead_s": 0.03362759528681636, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 105, "saturation": 0, "serialization_s": 0.3369011780596338, "total_instrumentation_overhead_s": 0.5220950646908022, "trace_bytes": 21631302, "write_errors": 0, "writer_busy_s": 0.8939119522110559, "writer_terminated": true, "written": 11775}, {"bytes_written": 23041852, "dropped": 0, "dropped_essential": 0, "events": 11819, "flush_complete": true, "flush_duration_s": 9.3635986559093e-05, "instrumentation_overhead_s": 0.5355110129457898, "producer_overhead_s": 0.03417563869152218, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 130, "saturation": 0, "serialization_s": 0.3746868970338255, "total_instrumentation_overhead_s": 0.569686651637312, "trace_bytes": 23041852, "write_errors": 0, "writer_busy_s": 1.1283822119003162, "writer_terminated": true, "written": 11819}, {"bytes_written": 19283822, "dropped": 0, "dropped_essential": 0, "events": 9823, "flush_complete": true, "flush_duration_s": 7.329799700528383e-05, "instrumentation_overhead_s": 0.3801141942967661, "producer_overhead_s": 0.024377278983592987, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 174, "saturation": 0, "serialization_s": 0.23073769244365394, "total_instrumentation_overhead_s": 0.40449147328035906, "trace_bytes": 19283822, "write_errors": 0, "writer_busy_s": 0.4896235486958176, "writer_terminated": true, "written": 9823}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.056795578719146096, "p95_s": 0.103239, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.007783994663108739, "p95_s": 0.017234, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3951, "mean_s": 0.2700823329242243, "p95_s": 0.315295385022182, "threshold_s": 2.0}`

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
Observed: 5 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 5, "post_episode_parse_failures": 5}`
Evidence: `episodes/V889R08-20261205T032434Z_r01_cavebots/trace.jsonl` event `73d91d0146194f22a60eab32c133c71d` at `301.5960431279964s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_off_line/trace.jsonl` event `c28bcad9e20a4ba593dc8a1f1afdc860` at `300.38602262799395s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_off_line/trace.jsonl` event `9cf7f901d9e7468a8a709bab437f4a95` at `300.3862708749948s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_off_line/trace.jsonl` event `8ac0e9b7841f48b99b9514b5e799632f` at `300.3865425759577s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_off_line/trace.jsonl` event `1891e39a862c43779dc690db46c14804` at `300.3866511399974s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "08e5d1c72e9540a1ab82b4458f89f771"}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "93ff0bbccf4a4cc7b362be4ad4b019fd"}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "c267c1c6d1594de3a2753ed8d0c2fefc"}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "9b633318424f4cdda4058f90846963ea"}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "1707137a9e514c41be045e7d2616dbd7"}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "d37562b95d0b46f898472b6a9ecfb0a6"}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "845b0c77fd824b05862b332c8c013dbd"}, {"episode_id": "V889R08-20261205T032434Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "fb6aec7c29054787a8ef1403e83ca3b3"}, {"episode_id": "V889R08-20261205T032434Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "68f27fef27cf4c1aad2f95a430ab9f63"}, {"episode_id": "V889R08-20261205T032434Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "a4f6334ef4f14fa882d2b2174dddfbf4"}, {"episode_id": "V889R08-20261205T032434Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "c7cc8e02f4474594a50a1a81c7490c34"}, {"episode_id": "V889R08-20261205T032434Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "95b8714dbfa7473db8960438e720f825"}, {"episode_id": "V889R08-20261205T032434Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "0e28cf71ef5e4a769b9632c2d384cce9"}, {"episode_id": "V889R08-20261205T032434Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "450f1dbe6fe64463980bed83b3d1dad2"}, {"episode_id": "V889R08-20261205T032434Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "78dd18ea47034f35aa99a5c25ea11f7a"}, {"episode_id": "V889R08-20261205T032434Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "df1d381f61fb4f84aa51c75f0f9a2a09"}, {"episode_id": "V889R08-20261205T032434Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "918190f3750742d39bafb449b91f577d"}, {"episode_id": "V889R08-20261205T032434Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "4c8c5be29b7e48c7bdfc317e03196587"}, {"episode_id": "V889R08-20261205T032434Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "c7515b08a6a94b8492d0c4fcd92405f1"}, {"episode_id": "V889R08-20261205T032434Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "235601858daa49fea9d19734220de914"}, {"episode_id": "V889R08-20261205T032434Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "3d87d1a3b06b4bd18c715573d30d0b11"}, {"episode_id": "V889R08-20261205T032434Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "62ee8094e1db41b1af19420d5550d4a0"}, {"episode_id": "V889R08-20261205T032434Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "3c56615258b34edfa5f8739898331067"}, {"episode_id": "V889R08-20261205T032434Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b230d2e98f414732b4f5bc5e3431f0de"}, {"episode_id": "V889R08-20261205T032434Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "d5ac518b76ba49d2937fba07918b6e0c"}, {"episode_id": "V889R08-20261205T032434Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "be649fc6588b43cb84c12a3cf159dc4f"}, {"episode_id": "V889R08-20261205T032434Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "88290351fc554559962f8618b8efa2ae"}, {"episode_id": "V889R08-20261205T032434Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "389b138c0c334193a5d08c6f87f9e417"}, {"episode_id": "V889R08-20261205T032434Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "df4ac8c4b38749849538831399546a72"}, {"episode_id": "V889R08-20261205T032434Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "46938eed6a2e4c4191c7ab04295f4b5d"}, {"episode_id": "V889R08-20261205T032434Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "973d7cd8bf9e406daa1e0985442ef574"}, {"episode_id": "V889R08-20261205T032434Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "c9607d7c414d405694079a08d71faf55"}, {"episode_id": "V889R08-20261205T032434Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "48019ad4d12c4df0ba17baeeb35fcc88"}, {"episode_id": "V889R08-20261205T032434Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "6e275e2088554aa594b663ffdc3ccee4"}, {"episode_id": "V889R08-20261205T032434Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "7e93d724f6444d479e9f08222a37093b"}], "proposals": 75, "requests": 83, "responses": 83, "unmatched": 35}`
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `3ef58da1d8fe463c94041f1a661e1da9` at `300.74175392696634s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `bc91ef52629b461bb3ea79bfd716fd81` at `300.74181698501343s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `58452f3ba8eb4f708647f868a18e8648` at `300.7418920659693s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `a247595d496d41c894c8d302350fc51d` at `300.74203342199326s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `0916c4ce6c04426bb993ccb5cced1a6e` at `300.7421437299927s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `7a432e0f3903458682b98b5d723857eb` at `300.74232931801816s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `d806d058fdd84aae9230ad939f2ea67b` at `300.74238589499146s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_blarglike/trace.jsonl` event `cd3699bdc1584f85a526cf3ed19482a5` at `300.52011862699874s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_blarglike/trace.jsonl` event `3d2f48a38f0e494c8728110ca030e7de` at `300.52016491402173s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_blarglike/trace.jsonl` event `71cb99fadc774876ba80c2650182a5cd` at `300.52021096099634s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_blarglike/trace.jsonl` event `bc5054b9f3584605ac0d3faecef1d8a2` at `300.52022157103056s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_blarglike/trace.jsonl` event `0b41e78aad814d60ba41b8da1acae7cf` at `300.52026463201037s`.

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 21.4, "end_s": 263.601, "first_observation_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist:1210", "game_id": "asteroid_capitalist", "last_observation_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist:1316", "lifecycle_owned": false, "preceding_execution_id": "74182a5be7a74cf6b3689111384b319e:9ee6f259", "start_s": 242.201}, {"duration_s": 19.2, "end_s": 270.8011, "first_observation_id": "V889R08-20261205T032434Z_r01_blarglike:1257", "game_id": "blarglike", "last_observation_id": "V889R08-20261205T032434Z_r01_blarglike:1352", "lifecycle_owned": false, "preceding_execution_id": "48a9b58eb6da4740b65f4b96dd36156d:dd551066", "start_s": 251.6012}]`
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `9fd99a9da63341aa84ecb78ff22efa89` at `242.201s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_blarglike/trace.jsonl` event `6d4fdf464b4f4df68eca3937f376b8e9` at `251.6012s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 510, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 564, "effective_actions": 510, "physical_inputs": 1326, "selected_decisions": 1495}, "blarglike": {"completed_actions": 617, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1488, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 618, "effective_actions": 617, "physical_inputs": 1237, "selected_decisions": 1488}, "cavebots": {"completed_actions": 393, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1497, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 586, "effective_actions": 393, "physical_inputs": 1490, "selected_decisions": 1497}, "off_line": {"completed_actions": 306, "completed_without_physical_dispatch": 1, "cpu_opportunities": 1476, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 305, "effective_actions": 306, "physical_inputs": 1553, "selected_decisions": 1476}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5378385218931916, "execution_states": {"cancelled": 2125, "completed": 1826}, "terminal_executions": 3951}`
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `8ea8ce3bb86340afba638610c7add817` at `1.950751976983156s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `46f375f810c9497fb0152d215a1740c2` at `2.350342345016543s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `c82f4e275ad145fead766bab87311414` at `2.3621109839878045s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `78c6849af03a4f909db152bbe37d7cc8` at `2.762457472970709s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `717b0fd4bf7341099ff62a3b46d79c41` at `2.7701579859713092s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `ae4a90bd18df421ba03c4f7debf03aef` at `3.1428419040166773s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `57ef92e09ac34a1d84e00c37c65eeaec` at `3.1587202069931664s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `5bd9d3249bcc413daa038924b73977ef` at `3.5500280680134892s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `9567540e63e54a1a9fdce589b13cdacc` at `3.95097176998388s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `9657ed108bf74045ac07a20caedf471d` at `4.354319739970379s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `313c82e22e194bbc87cf2701d8cc2761` at `4.752276788989548s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `1bc5ecccc66941e9b465a894d149c8db` at `5.151884529972449s`.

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
Observed: Verified 10 of 10 eligible samples. 0 violated the rule.
Value: `{"eligible": 10, "verified": 10}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1356 of 1356 eligible samples. 0 violated the rule.
Value: `{"eligible": 1356, "verified": 1356}`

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
Value: `{"deadline_comparisons": 80, "games": {"asteroid_capitalist": {"count": 23, "median_s": 11.944894, "p95_s": 19.407547}, "blarglike": {"count": 13, "median_s": 24.87671, "p95_s": 36.459676}, "cavebots": {"count": 21, "median_s": 9.903503, "p95_s": 24.480412}, "off_line": {"count": 23, "median_s": 6.706766, "p95_s": 23.367883}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5596, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889R08-20261205T032434Z_r01_asteroid_capitalist": 22.33948025200516, "V889R08-20261205T032434Z_r01_blarglike": 35.71160217700526, "V889R08-20261205T032434Z_r01_cavebots": 18.994377814990003, "V889R08-20261205T032434Z_r01_off_line": 26.98412225296488}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.60020000000003, "observed_s": 299.60020000000003}, "blarglike": {"fraction": 0.9953247694761219, "lifecycle_s": 299.6002, "observed_s": 298.1995}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.6009, "observed_s": 299.6009}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.59990000000005, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.400/299.600s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60020000000003, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6002, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6009, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859803023966296, "lifecycle_s": 299.59990000000005, "observed_s": 295.3996, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889R08-20261205T032434Z_r01_asteroid_capitalist": 22.33948025200516, "V889R08-20261205T032434Z_r01_blarglike": 35.71160217700526, "V889R08-20261205T032434Z_r01_cavebots": 18.994377814990003, "V889R08-20261205T032434Z_r01_off_line": 26.98412225296488}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889R08-20261205T032434Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 21.40057562995935, "first_observation_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.015728040016256273, "provisional_before_first_decision": true, "validated_objective_delay_s": 21.40033548901556}, "V889R08-20261205T032434Z_r01_blarglike": {"actionable_guidance_delay_s": 35.0024374719942, "first_observation_id": "V889R08-20261205T032434Z_r01_blarglike:0", "objective_request_delay_s": 10.01353391999146, "provisional_before_first_decision": true, "validated_objective_delay_s": 35.0013793730177}, "V889R08-20261205T032434Z_r01_cavebots": {"actionable_guidance_delay_s": 17.20241117797559, "first_observation_id": "V889R08-20261205T032434Z_r01_cavebots:0", "objective_request_delay_s": 0.009597048978321254, "provisional_before_first_decision": true, "validated_objective_delay_s": 17.202207845984958}, "V889R08-20261205T032434Z_r01_off_line": {"actionable_guidance_delay_s": 26.401146226970013, "first_observation_id": "V889R08-20261205T032434Z_r01_off_line:0", "objective_request_delay_s": 4.603402165987063, "provisional_before_first_decision": true, "validated_objective_delay_s": 26.400804304983467}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `d105e02ef6f843e4aa0c36e8b34f1241` at `Nones`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_blarglike/trace.jsonl` event `9d5a9ef7c9884598aee30f90d6d9025c` at `Nones`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_cavebots/trace.jsonl` event `9ddd518a09d344338e50c1a337c6c95c` at `Nones`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_off_line/trace.jsonl` event `5be2e17c2f60415e879091a21a11dcbc` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 3058, "association_rate": 0.0, "associations": [{"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "24b633b4e6064f7c92147031376cc6c2", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "3ee91685488d4d77a473ee54e9d8392c", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "dda236e4505e480498cf206a992c9d83", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "c2126ef56cc2469c8a7a9628588aeb8f", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "7993ae5c617445fb8f7c0dad89b2eb92", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "1e80742eb1994fab89e530867612a815", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "a8e998be0a844477b7f2a860d781d897", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "0c887a1959ac442dabe4af4d68f10435", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "57016a92185a4551a4ff10f14ef9e1a7", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "1d599e8ba61f4b95af16ef36e9aa8873", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "c42ddd63f35947cbb152aacee22bb057", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "53d82a06e54d4af9912a118a444ff1bd", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "a4a3ad710aa54ffaaf2a4efc15a664f8", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "a49cf24d621945779728021cdcf56318", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "c912fe31cb144f7eb848024b6c0c0596", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "cffeed714d3a448dbfba7a7e70a35830", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "8e690d2f89bf468d87ab6a15411af766", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "d60c96b658494f6296585aefc73d2341", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "9261fa9ec4ff4e5fb8392ff7ed71dffb", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "2058fbe700304a3cac979de3860193fe", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "69bcea41782c43c5a3fc6ca725a3709e", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "9589afb9bac4446393efe4dbf246bc72", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "e4a537b2185c477197bb74abb0f07de8", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "fd83355b3db24740a314f199186e8682", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "dd6d74df90784c97a38be39d935fc73d", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "d9f528f554fb47b1afe48f1cef342c0c", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "902296bb138d4f92a959adad3796e9ba", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "943d8bd1eb3c485e89583beb403ecf42", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "7e303789f0644c92b5cc8cab08e81465", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "08cbc3889fc24298863bd7f52fb62c4e", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "d1e481b61add43318fb72a4d091ccf54", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}, {"episode_id": "V889R08-20261205T032434Z_r01_asteroid_capitalist", "guidance_event_id": "ab41ce43a3964f27b9f84c1b6aa2b559", "guidance_request_id": "e41e256f92824299a78585ddd7cad6a4", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `24b633b4e6064f7c92147031376cc6c2` at `44.00080090895062s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `3ee91685488d4d77a473ee54e9d8392c` at `44.20084008097183s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `dda236e4505e480498cf206a992c9d83` at `44.41955730796326s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `c2126ef56cc2469c8a7a9628588aeb8f` at `44.60151187097654s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `7993ae5c617445fb8f7c0dad89b2eb92` at `44.808031532971654s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `1e80742eb1994fab89e530867612a815` at `45.00049048796063s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `a8e998be0a844477b7f2a860d781d897` at `45.20302112295758s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `0c887a1959ac442dabe4af4d68f10435` at `45.401162848982494s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `57016a92185a4551a4ff10f14ef9e1a7` at `45.60625977697782s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `1d599e8ba61f4b95af16ef36e9aa8873` at `45.80075837596087s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `c42ddd63f35947cbb152aacee22bb057` at `46.00220884097507s`.
Evidence: `episodes/V889R08-20261205T032434Z_r01_asteroid_capitalist/trace.jsonl` event `53d82a06e54d4af9912a118a444ff1bd` at `46.201297837949824s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 23/23.
Value: `{"discovery_events": 23, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 23}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 1192}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 726, "events": 5722, "malformed": 0, "scene_transitions": 1, "trial_events": 4995}`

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


