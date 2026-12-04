# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.4", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "20261203_2006_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0709691545739081, "errors": [], "expected_aggregate": 0.0709691545739081, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.8.3"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 73349, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 35928001, "dropped": 0, "dropped_essential": 0, "events": 20067, "flush_complete": true, "flush_duration_s": 6.636499892920256e-05, "instrumentation_overhead_s": 1.0939706337230746, "producer_overhead_s": 0.0447716235939879, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 125, "saturation": 0, "serialization_s": 0.6135998825775459, "total_instrumentation_overhead_s": 1.1387422573170625, "trace_bytes": 35928001, "write_errors": 0, "writer_busy_s": 1.8754664036969189, "writer_terminated": true, "written": 20067}, {"bytes_written": 27411665, "dropped": 0, "dropped_essential": 0, "events": 15661, "flush_complete": true, "flush_duration_s": 5.552399670705199e-05, "instrumentation_overhead_s": 0.8056971675541718, "producer_overhead_s": 0.042076678248122334, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 124, "saturation": 0, "serialization_s": 0.4902490899548866, "total_instrumentation_overhead_s": 0.8477738458022941, "trace_bytes": 27411665, "write_errors": 0, "writer_busy_s": 1.3790521527989767, "writer_terminated": true, "written": 15661}, {"bytes_written": 35070391, "dropped": 0, "dropped_essential": 0, "events": 18918, "flush_complete": true, "flush_duration_s": 0.00011633901158347726, "instrumentation_overhead_s": 1.0482899230555631, "producer_overhead_s": 0.04914224470849149, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 68, "saturation": 0, "serialization_s": 0.5787878315313719, "total_instrumentation_overhead_s": 1.0974321677640546, "trace_bytes": 35070391, "write_errors": 0, "writer_busy_s": 1.7114722258702386, "writer_terminated": true, "written": 18918}, {"bytes_written": 32244979, "dropped": 0, "dropped_essential": 0, "events": 18699, "flush_complete": true, "flush_duration_s": 3.616799949668348e-05, "instrumentation_overhead_s": 0.8212763959891163, "producer_overhead_s": 0.034619572426890954, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 194, "saturation": 0, "serialization_s": 0.4079206204623915, "total_instrumentation_overhead_s": 0.8558959684160072, "trace_bytes": 32244979, "write_errors": 0, "writer_busy_s": 1.2171592823578976, "writer_terminated": true, "written": 18699}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5952, "mean_s": 0.054523264952956986, "p95_s": 0.103392, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5952, "mean_s": 0.008926688508064516, "p95_s": 0.011777, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5293, "mean_s": 0.26598160451007186, "p95_s": 0.31649166956776753, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 44 decision boundaries were missed.
Value: `{"attribution": [{"clock": "recorded", "event_id": "734fe66998ba48139f7f6a2bdd5d6cc9", "game": "cavebots", "missed": 1, "observation_id": "20261203_2006_r01_cavebots:1418", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1417"}, {"clock": "recorded", "event_id": "ddc1e7803bc84e39b9026820942b8913", "game": "cavebots", "missed": 1, "observation_id": "20261203_2006_r01_cavebots:1419", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1418"}, {"clock": "recorded", "event_id": "92651cc2b2dc4d8286fafab223fea6ad", "game": "cavebots", "missed": 1, "observation_id": "20261203_2006_r01_cavebots:1420", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1419"}, {"clock": "recorded", "event_id": "6baf14c096104700a5c08d3c50356719", "game": "cavebots", "missed": 1, "observation_id": "20261203_2006_r01_cavebots:1422", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1421"}, {"clock": "recorded", "event_id": "f792c27be7dc4d1c9a7096a429cc03df", "game": "cavebots", "missed": 1, "observation_id": "20261203_2006_r01_cavebots:1423", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1422"}, {"clock": "recorded", "event_id": "f36dcdce4c004252a4e1de77994f31d9", "game": "cavebots", "missed": 1, "observation_id": "20261203_2006_r01_cavebots:1424", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1423"}, {"clock": "recorded", "event_id": "39bfae615ab84881837fee5d2a2223ee", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1425", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1424"}, {"clock": "recorded", "event_id": "ba4ef50756d84fbf94308f35b1b83b48", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1426", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1425"}, {"clock": "recorded", "event_id": "84076053bfe04d0299c80db1940ff448", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1427", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1426"}, {"clock": "recorded", "event_id": "575ccbd01c564970ba8b0cd4395ecd95", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1428", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1427"}, {"clock": "recorded", "event_id": "409362991e2643ee9655a6b4badfc222", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1429", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1428"}, {"clock": "recorded", "event_id": "521815ffed5344c08b33aa1e466bfa07", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1430", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1429"}, {"clock": "recorded", "event_id": "4f9ce73594604ce494201e8837155270", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1431", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1430"}, {"clock": "recorded", "event_id": "515e13ad9464454b8e2acfd29c0e5829", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1432", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1431"}, {"clock": "recorded", "event_id": "64be0a2b88e04e788261096a0e82f685", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1433", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1432"}, {"clock": "recorded", "event_id": "b381c1cad4504718b69e0d3182ed05aa", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1434", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1433"}, {"clock": "recorded", "event_id": "5db80727c2c04e56beed4fb81f1d4714", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1435", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1434"}, {"clock": "recorded", "event_id": "cdc9d17d0f3544e194b021e6d89e8ee5", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1436", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1435"}, {"clock": "recorded", "event_id": "9de2e77bd0614dfd906bb9c4ca6178c9", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1437", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1436"}, {"clock": "recorded", "event_id": "53e3171630544d20a70b06c411c94204", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1438", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1437"}, {"clock": "recorded", "event_id": "418156e36acb484599fbf1ee2b300919", "game": "cavebots", "missed": 1, "observation_id": "20261203_2006_r01_cavebots:1439", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1438"}, {"clock": "recorded", "event_id": "32fa5836ed154f7caa18024f02cb1822", "game": "cavebots", "missed": 1, "observation_id": "20261203_2006_r01_cavebots:1440", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1439"}, {"clock": "recorded", "event_id": "dea284f9144d448e977dbc9124d93678", "game": "cavebots", "missed": 1, "observation_id": "20261203_2006_r01_cavebots:1441", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1440"}, {"clock": "recorded", "event_id": "e11a2388e2174b18a22a922cacdd78b7", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1442", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1441"}, {"clock": "recorded", "event_id": "b58e829096e44ac4ac8073ccb9acd46a", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1443", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1442"}, {"clock": "recorded", "event_id": "bd7228e8128d46f3830d7ed095e122de", "game": "cavebots", "missed": 2, "observation_id": "20261203_2006_r01_cavebots:1444", "phase_overlap": {"cpu": 1, "recognition": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1443"}, {"clock": "recorded", "event_id": "72e1e7c740504e0dbb032c4e90c5f62b", "game": "cavebots", "missed": 1, "observation_id": "20261203_2006_r01_cavebots:1445", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_2006_r01_cavebots:1444"}], "count": 44}`
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `734fe66998ba48139f7f6a2bdd5d6cc9` at `284.00102334300755s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `ddc1e7803bc84e39b9026820942b8913` at `284.40203657001257s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `92651cc2b2dc4d8286fafab223fea6ad` at `284.8200654410175s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `6baf14c096104700a5c08d3c50356719` at `285.4042896180181s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `f792c27be7dc4d1c9a7096a429cc03df` at `285.8016987509909s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `f36dcdce4c004252a4e1de77994f31d9` at `286.2210585330031s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `39bfae615ab84881837fee5d2a2223ee` at `286.8043589130102s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `ba4ef50756d84fbf94308f35b1b83b48` at `287.4208960960095s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `84076053bfe04d0299c80db1940ff448` at `288.00439942700905s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `575ccbd01c564970ba8b0cd4395ecd95` at `288.6211867899983s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `409362991e2643ee9655a6b4badfc222` at `289.2216849550023s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `521815ffed5344c08b33aa1e466bfa07` at `289.82193025399465s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 0, "parse_failures": 17}`
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `b99b8cd13b154562aef4aa5610c60572` at `300.71521395398304s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `c2a9bdbb4cb74897bb685e4bd3686fda` at `300.71533300800365s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `ff60e7419d9146f78e5dac145552b77d` at `300.71543491000193s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `8a6fff05dbaa4604bb9f0729be1431f8` at `300.715546589985s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `bbdeca568ed04c7a9dd443680b344e5d` at `300.7156460369879s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `5ef5e8ca6b904c17b21faee9d0a93a1f` at `300.71581885099295s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `556a5cd4250e4660ba5984924a12e8e3` at `300.71588634798536s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `a116635bab9f43e59da59f54d9177ba1` at `300.71601724400534s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `33b93dd189324642b9bb9f79bc33436a` at `301.71562901101424s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `7ae072212e0d445f895471721a935cbe` at `301.7157617100165s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `d32e6b2cd42848d882c84c0412efa88e` at `301.71580467099557s`.
Evidence: `episodes/20261203_2006_r01_cavebots/trace.jsonl` event `9302f1ee6d564f23ae306b1287e57ecc` at `301.71592360400246s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 76, "requests": 95, "responses": 95, "unmatched": 0}`

### R-08 — Input ownership and cleanup: WARNING
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Inputs remained held at the end of recorded trace.
Value: `{"held_at_end": {"20261203_2006_r01_cavebots": ["ArrowDown"]}, "owner_conflicts": 0}`

### R-09 — Action starvation: INSUFFICIENT_EVIDENCE
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-10 — Lifecycle ownership: INSUFFICIENT_EVIDENCE
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "cavebots": {"decision_count": 1455, "lifecycle_samples": 1455, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 1416, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1489, "effective_actions": 1416, "physical_inputs": 3782, "selected_decisions": 1499}, "blarglike": {"completed_actions": 1492, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1493, "effective_actions": 1492, "physical_inputs": 2987, "selected_decisions": 1493}, "cavebots": {"completed_actions": 1040, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1425, "effective_actions": 1040, "physical_inputs": 5403, "selected_decisions": 1455}, "off_line": {"completed_actions": 886, "completed_without_physical_dispatch": 1, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 885, "effective_actions": 886, "physical_inputs": 4461, "selected_decisions": 1475}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5952 of 5952 eligible samples. 0 violated the rule.
Value: `{"eligible": 5952, "verified": 5952}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 77 of 77 eligible samples. 0 violated the rule.
Value: `{"eligible": 77, "verified": 77}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 6 of 6 eligible samples. 0 violated the rule.
Value: `{"eligible": 6, "verified": 6}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2576 of 2576 eligible samples. 0 violated the rule.
Value: `{"eligible": 2576, "verified": 2576}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 13}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 93, "games": {"asteroid_capitalist": {"count": 25, "median_s": 6.231497, "p95_s": 17.75588}, "blarglike": {"count": 18, "median_s": 6.0352715, "p95_s": 37.80917}, "cavebots": {"count": 22, "median_s": 6.4232585, "p95_s": 26.183075}, "off_line": {"count": 28, "median_s": 6.0061535, "p95_s": 18.333422}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: FAIL
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": ["evidence/frame_00000005.jpg", "evidence/frame_00000007.jpg", "evidence/frame_00000009.jpg", "evidence/frame_00000011.jpg", "evidence/frame_00000013.jpg", "evidence/frame_00000015.jpg", "evidence/frame_00000017.jpg", "evidence/frame_00000019.jpg", "evidence/frame_00000021.jpg", "evidence/frame_00000022.jpg", "evidence/frame_00000024.jpg", "evidence/frame_00000026.jpg"], "inspected": 5952, "missing_or_invalid": 5552}`
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `3aa9353a20af4b02908948865cd9f918` at `1.114662423991831s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `f070bd6ade764f6bb27452c7a75f7240` at `1.33225201498135s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `889cb85643514ad5a68a93590269ebe7` at `1.514574000990251s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `4363b9b8ef6e4f7ea7d9580346592eeb` at `1.7129490259976592s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `dbcde7f2fc1941efacf63244a80d65b9` at `1.9138412559987046s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `b26bd8c38ff34c32abe798924ca61f7e` at `2.113860201992793s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `66a3fbb4c727468d9dfbd1048d6b350c` at `2.3140780630055815s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `05a3b2004bc1446cadb6b89a481509af` at `2.5308345459925476s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `34fc009ed8d344daaaf5ba68b89a2296` at `2.7146634660020936s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `3c69b6341a2c474e9b20ab68feb1a996` at `2.918412686994998s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `d9e62d82fc30477a970b701de95fbfe4` at `3.117380797979422s`.
Evidence: `episodes/20261203_2006_r01_asteroid_capitalist/trace.jsonl` event `dfe9f3efe8a34bf9a617f611b23e7813` at `3.3323143019806594s`.

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"20261203_2006_r01_asteroid_capitalist": 49.52948098399793, "20261203_2006_r01_blarglike": 32.10752059999504, "20261203_2006_r01_cavebots": 25.89540443601436, "20261203_2006_r01_off_line": 30.76658199398662}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.500; success >= 0.200 after 3 attempts).
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.5997, "observed_s": 299.5997}, "blarglike": {"fraction": 0.9953284394764887, "lifecycle_s": 299.60010000000005, "observed_s": 298.20050000000003}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.6059, "observed_s": 299.6059}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.5995, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.399/299.599s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5997, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60010000000005, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6059, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859812850154958, "lifecycle_s": 299.5995, "observed_s": 295.3995, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 3, "cues": 3, "unattributed": 3, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"20261203_2006_r01_asteroid_capitalist": 49.52948098399793, "20261203_2006_r01_blarglike": 32.10752059999504, "20261203_2006_r01_cavebots": 25.89540443601436, "20261203_2006_r01_off_line": 30.76658199398662}`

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
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 1191}`

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Covered | F1-01 | PASS |
| F1-02 | Objective updates preserve provenance | Unimplemented | — | — |
| F1-03 | Objective consistency across strategy updates | Unimplemented | — | — |
| F1-04 | Intermediate objectives have observable completion criteria | Unimplemented | — | — |
| F1-05 | Objective changes have supporting evidence | Unimplemented | — | — |
| F1-06 | Completed or obsolete objectives are retired appropriately | Unimplemented | — | — |
| F2-01 | Screenshot availability and integrity | Covered | F2-01 | FAIL |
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
| F7-03 | Screenshot capture latency | Covered | R-01 | PASS |
| F7-04 | Decision computation latency | Covered | R-02 | PASS |
| F7-05 | Observation-to-action latency | Covered | R-03 | PASS |
| F7-06 | Exclusive execution ownership | Partial | R-08 | WARNING |
| F7-07 | Intended versus dispatched input consistency | Partial | F7-07 | PASS |
| F7-08 | Execution completion and cancellation | Partial | R-07 | PASS |
| F7-09 | Key and mouse release correctness | Partial | R-08 | WARNING |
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


