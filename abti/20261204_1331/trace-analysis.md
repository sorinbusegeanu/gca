# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.8-C", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "20261204_1331_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.03433905807559739, "errors": [], "expected_aggregate": 0.03433905807559739, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.8-B"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 60358, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 24991313, "dropped": 0, "dropped_essential": 0, "events": 15191, "flush_complete": true, "flush_duration_s": 0.00016731402138248086, "instrumentation_overhead_s": 0.6929941529524513, "producer_overhead_s": 0.028326358820777386, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 117, "saturation": 0, "serialization_s": 0.4297024699044414, "total_instrumentation_overhead_s": 0.7213205117732286, "trace_bytes": 24991313, "write_errors": 0, "writer_busy_s": 1.7389431890333071, "writer_terminated": true, "written": 15191}, {"bytes_written": 21513142, "dropped": 0, "dropped_essential": 0, "events": 14415, "flush_complete": true, "flush_duration_s": 5.7187979109585285e-05, "instrumentation_overhead_s": 0.6027762199519202, "producer_overhead_s": 0.02794723433908075, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 156, "saturation": 0, "serialization_s": 0.39158675842918456, "total_instrumentation_overhead_s": 0.630723454291001, "trace_bytes": 21513142, "write_errors": 0, "writer_busy_s": 1.2371206822572276, "writer_terminated": true, "written": 14415}, {"bytes_written": 24232633, "dropped": 0, "dropped_essential": 0, "events": 15023, "flush_complete": true, "flush_duration_s": 5.874998169019818e-05, "instrumentation_overhead_s": 0.6742141766590066, "producer_overhead_s": 0.027881238260306418, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 227, "saturation": 0, "serialization_s": 0.4186387815861963, "total_instrumentation_overhead_s": 0.702095414919313, "trace_bytes": 24232633, "write_errors": 0, "writer_busy_s": 1.55293675448047, "writer_terminated": true, "written": 15023}, {"bytes_written": 26047733, "dropped": 0, "dropped_essential": 0, "events": 15725, "flush_complete": true, "flush_duration_s": 5.324004450812936e-05, "instrumentation_overhead_s": 0.628228010435123, "producer_overhead_s": 0.025086117966566235, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 231, "saturation": 0, "serialization_s": 0.3547195807332173, "total_instrumentation_overhead_s": 0.6533141284016892, "trace_bytes": 26047733, "write_errors": 0, "writer_busy_s": 0.9438784687663428, "writer_terminated": true, "written": 15725}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.057221271180787195, "p95_s": 0.104366, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.008983503502334891, "p95_s": 0.01536, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5926, "mean_s": 0.2660947752452748, "p95_s": 0.3165560146444477, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 46, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: 6 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 6, "post_episode_parse_failures": 6}`
Evidence: `episodes/20261204_1331_r01_blarglike/trace.jsonl` event `c35b9ba813f14a12809112bcf27ae49f` at `300.54848871100694s`.
Evidence: `episodes/20261204_1331_r01_cavebots/trace.jsonl` event `81f9ee395afd4cb784f18a4cb6a57a49` at `301.67952409997815s`.
Evidence: `episodes/20261204_1331_r01_off_line/trace.jsonl` event `0b2c4e2b256d4a93a08643571f9726bb` at `300.48685917200055s`.
Evidence: `episodes/20261204_1331_r01_off_line/trace.jsonl` event `cb3d6c7e50c44975a311f3dff72a05b8` at `300.486966794997s`.
Evidence: `episodes/20261204_1331_r01_off_line/trace.jsonl` event `660fe84683574a969b20d15beeeec93e` at `300.48709319200134s`.
Evidence: `episodes/20261204_1331_r01_off_line/trace.jsonl` event `0d0a4b24fdb7432a88e9b50dcd606d9c` at `300.48716899502324s`.

### T-04 — Tactical recommendation age and processing stages: FAIL
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.706349 s; successful requests 1009/2031; stage samples 6068.
Value: `{"recommendation_age_s": {"count": 1008, "max": 0.920553, "mean": 0.625528, "median": 0.639298, "p95": 0.706349, "p99": 0.864558}, "stage_latency_s": {"arbitration_to_dispatch_s": {"count": 2, "max": 0.001607, "mean": 0.001604, "median": 0.001601, "p95": 0.001607, "p99": 0.001607}, "capture_to_arbitration_s": {"count": 1008, "max": 0.920553, "mean": 0.625528, "median": 0.639298, "p95": 0.706349, "p99": 0.864558}, "capture_to_completion_s": {"count": 1009, "max": 0.728985, "mean": 0.518894, "median": 0.519014, "p95": 0.645099, "p99": 0.694278}, "inference_s": {"count": 1009, "max": 0.458533, "mean": 0.369689, "median": 0.35574, "p95": 0.431607, "p99": 0.442117}, "preprocessing_s": {"count": 2031, "max": 0.03054, "mean": 0.010765, "median": 0.010096, "p95": 0.015247, "p99": 0.025323}, "queue_wait_s": {"count": 1009, "max": 0.196552, "mean": 0.087581, "median": 0.084388, "p95": 0.185467, "p99": 0.193287}}, "submitted": 2031, "successful": 1009}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 5, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 192, "selected": 598, "visual_view_counts": {"crop": 2068, "overview": 2031}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "20261204_1331_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "f6e77342048b4641b0a83ce4c749686e"}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "b39fc9a7d0e54cd8a83e5dcf22487e5e"}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "4b5ed6658885448cafdaacee424e8d44"}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "42e795403db84e3ca0b0a04f35dad498"}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "16ae91f163654f62b92b16747a718b1e"}, {"episode_id": "20261204_1331_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "1770c18d9f5e465284a2626ef577a765"}, {"episode_id": "20261204_1331_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "4907c4099a8a46eab355251117b1d4c5"}, {"episode_id": "20261204_1331_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "b0d1ad5d143248bda3c5e9168fc90048"}, {"episode_id": "20261204_1331_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "2e67e0820d5e4a90a01d9e71d085b815"}, {"episode_id": "20261204_1331_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "d8b83100b88c46cdacb08ad3877ef87b"}, {"episode_id": "20261204_1331_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "61d27281c4ef456e97c0547b187c71c5"}, {"episode_id": "20261204_1331_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "da268da776764f2f807429dbe5313fd6"}, {"episode_id": "20261204_1331_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "3bc5e6b59c8f49c5acdf2d8046bf2a25"}, {"episode_id": "20261204_1331_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "5b260711b33d4ad6a4e482a272c6e267"}, {"episode_id": "20261204_1331_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "5161028d31a243f4b6adaa941e52c6ae"}, {"episode_id": "20261204_1331_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "df0189d38b054c3fb3aa9acf5e3ee62e"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "43fb6163c7db444bbb0abcd96f935f28"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "fbab69cfe2c241aa84a316ae2642614e"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "72e1fe6945fe4565bc3a4754b9cc2941"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "dada28bc82844ac0a4941be4663e0f5c"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "77689acc5adf47c5861bf08c09135f3b"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "563a2e20837b43db8320aca688363c2e"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "c38ba59d61774600a93e29f7c437bb6c"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ebcd3006ea394456919fb335787fa4ec"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "6bbacf32a97d4a888ae6739f68f085cf"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "9434d6fa9f904bf2b683daf9c3145ba8"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "50deb686ea524f718bcaf96b49d547bc"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "20c33c929415417f8fa4db1ed06c75e0"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "df59f68359a04e5dbef438ba03623d44"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "272cc921160f4bacaf585f526a3f7f19"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "71829d93d343491190ee393cba2d6a91"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "c7ac0bd29b6342bba4b3854c325c76fb"}, {"episode_id": "20261204_1331_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "1c2eb591e31444d9bce8929e44cf1e5f"}], "proposals": 96, "requests": 106, "responses": 106, "unmatched": 33}`
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `02697ead7ed8468f84384f8799aceb77` at `300.7291471149656s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `3b81a70bb61244e4abffb84b32105e83` at `300.7292171869776s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `0a6dfe981e274dc9adc10fc8633b0744` at `300.72927493497264s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `82914bad8da24d03a959ddb3fbc18132` at `300.72934433596674s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `4f7888b8b2934853b47acbbd9632d7a3` at `300.7293994589709s`.
Evidence: `episodes/20261204_1331_r01_blarglike/trace.jsonl` event `ee61b462a56a43b891d40a7bf0457ccd` at `300.54865002504084s`.
Evidence: `episodes/20261204_1331_r01_blarglike/trace.jsonl` event `2f4563325f3d42a4b988713a071380e0` at `300.54870183201274s`.
Evidence: `episodes/20261204_1331_r01_blarglike/trace.jsonl` event `ab6a179e7d5d499f83d54c003fc1c42e` at `300.54874575400027s`.
Evidence: `episodes/20261204_1331_r01_blarglike/trace.jsonl` event `37e8e98f13484858953cd12bf4c35d9a` at `300.54878807399655s`.
Evidence: `episodes/20261204_1331_r01_blarglike/trace.jsonl` event `c0b5f8af061d42b5aeb4ef0a72121568` at `300.5488298020209s`.
Evidence: `episodes/20261204_1331_r01_blarglike/trace.jsonl` event `b31c26566ced4c18827c93be8a55c205` at `300.54884017200675s`.
Evidence: `episodes/20261204_1331_r01_cavebots/trace.jsonl` event `661f5c4eafc64e08bf071be8f5ce0f00` at `301.6796582220122s`.

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "cavebots": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 3, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 4, "effective_actions": 3, "physical_inputs": 12, "selected_decisions": 1499}, "blarglike": {"completed_actions": 14, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 15, "effective_actions": 14, "physical_inputs": 31, "selected_decisions": 1483}, "cavebots": {"completed_actions": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1, "effective_actions": 0, "physical_inputs": 3, "selected_decisions": 1498}, "off_line": {"completed_actions": 11, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 11, "effective_actions": 11, "physical_inputs": 22, "selected_decisions": 1473}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 82 of 82 eligible samples. 0 violated the rule.
Value: `{"eligible": 82, "verified": 82}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 19 of 19 eligible samples. 0 violated the rule.
Value: `{"eligible": 19, "verified": 19}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 28 of 28 eligible samples. 0 violated the rule.
Value: `{"eligible": 28, "verified": 28}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 45}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 102, "games": {"asteroid_capitalist": {"count": 26, "median_s": 9.556549, "p95_s": 14.995234}, "blarglike": {"count": 18, "median_s": 9.533235000000001, "p95_s": 38.9779}, "cavebots": {"count": 28, "median_s": 7.532246499999999, "p95_s": 11.050528}, "off_line": {"count": 30, "median_s": 5.535966999999999, "p95_s": 10.846779}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5596, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"20261204_1331_r01_asteroid_capitalist": 20.061683673004154, "20261204_1331_r01_blarglike": 34.91158184199594, "20261204_1331_r01_cavebots": 21.861873016983736, "20261204_1331_r01_off_line": 24.564817942038644}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6003, "observed_s": 299.6003}, "blarglike": {"fraction": 0.9953247725970994, "lifecycle_s": 299.6004, "observed_s": 298.1997}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.5993, "observed_s": 299.5993}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.6006, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.401/299.601s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6003, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6004, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5993, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.985983672929894, "lifecycle_s": 299.6006, "observed_s": 295.4013, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"20261204_1331_r01_asteroid_capitalist": 20.061683673004154, "20261204_1331_r01_blarglike": 34.91158184199594, "20261204_1331_r01_cavebots": 21.861873016983736, "20261204_1331_r01_off_line": 24.564817942038644}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"20261204_1331_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 19.201786852965597, "first_observation_id": "20261204_1331_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.018349670979660004, "provisional_before_first_decision": true, "validated_objective_delay_s": 19.201531441998668}, "20261204_1331_r01_blarglike": {"actionable_guidance_delay_s": 34.202035445021465, "first_observation_id": "20261204_1331_r01_blarglike:0", "objective_request_delay_s": 10.011736983025912, "provisional_before_first_decision": true, "validated_objective_delay_s": 34.20069281104952}, "20261204_1331_r01_cavebots": {"actionable_guidance_delay_s": 20.00034741795389, "first_observation_id": "20261204_1331_r01_cavebots:0", "objective_request_delay_s": 0.009693754953332245, "provisional_before_first_decision": true, "validated_objective_delay_s": 20.000062923994847}, "20261204_1331_r01_off_line": {"actionable_guidance_delay_s": 24.00016527500702, "first_observation_id": "20261204_1331_r01_off_line:0", "objective_request_delay_s": 5.004404851002619, "provisional_before_first_decision": true, "validated_objective_delay_s": 23.99994196597254}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `60c9c97cfe1e45f2b1caedbf89d8d62b` at `Nones`.
Evidence: `episodes/20261204_1331_r01_blarglike/trace.jsonl` event `6df6c2a9973f4c728f420542587bacc4` at `Nones`.
Evidence: `episodes/20261204_1331_r01_cavebots/trace.jsonl` event `b645e41f534f49d386c2fd2665e9058d` at `Nones`.
Evidence: `episodes/20261204_1331_r01_off_line/trace.jsonl` event `edb89eba2e00417ba5a677cea6b5efb1` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 4303, "association_rate": 0.0, "associations": [{"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "366ab8cd4c3e4d288e56fea1c9284a0c", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "8e0c7482adbf418f9652ef196fd23005", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "7e326dcddd754c70ae3df0b9071fd72a", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "ba237bd41d6b48c09d6c0d66fc01b561", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "c3b909df9cdd483e8f0e88cf779e5d43", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "24ba7dd50e4d416fad6ef7d613533819", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "2a660b5c8ffd4c6c84cf723fb185d8c6", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "c59898a4a14c41018a5737a44b1d37a4", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "b3e7e022d10b437da3ee64147714ff13", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "721bf85daa1e4c3f8fce8015927b2891", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "67988fa204e049a283a072ea53da44c4", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "acc0ef313f7a46d481a1dfe690d8800d", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "2d80938fcb834b158c1b06530de3276e", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "6de00d11df4b4115b3668444aca29def", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "835afdae521a4c7f9ca1aa3eff5d5373", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "af994b1c869145199fad42514842090c", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "7c515dce2c774529ae60beb8edd4f0bd", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "d5c34b0ac62d486a863ddb7b61d2c29a", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "869e8b87464a439e858ce06d8618b41c", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "66661256bf354300a140b0048f2e9f34", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "bbd053cc0b114a609533d8898a5ad3c6", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "5e1f6983f27546a3bb1994aa0b13c4a7", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "c491b52d08dc48afb5d12757abca0725", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "c1845e19f645435ca45213e877f784fc", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "f358749dfed54fb8bb26b83aa63a8fc0", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "419d5f58f01e480fbb3146a305644d94", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "517b24754a1b469c82bb3c34deaa172d", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "f78cc2bd2b734bc59027bba8dca3c41c", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "b905f2dc85af4535b4802fe9fc77ff18", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "a30da8864df14a10b44f920e3bde7988", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "8d3b37458ba941529ad6e481448768a8", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}, {"episode_id": "20261204_1331_r01_asteroid_capitalist", "guidance_event_id": "7ba544fda33e41f1a8e43d57ec48e154", "guidance_request_id": "28c87de4633d401fb92126fce23b2f9a", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `366ab8cd4c3e4d288e56fea1c9284a0c` at `19.40163738402771s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `8e0c7482adbf418f9652ef196fd23005` at `19.60130775399739s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `7e326dcddd754c70ae3df0b9071fd72a` at `19.80064512800891s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `ba237bd41d6b48c09d6c0d66fc01b561` at `20.000414493028075s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `c3b909df9cdd483e8f0e88cf779e5d43` at `20.200565106002614s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `24ba7dd50e4d416fad6ef7d613533819` at `20.40233289799653s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `2a660b5c8ffd4c6c84cf723fb185d8c6` at `20.60041045298567s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `c59898a4a14c41018a5737a44b1d37a4` at `20.80024366802536s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `b3e7e022d10b437da3ee64147714ff13` at `21.000556836021133s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `721bf85daa1e4c3f8fce8015927b2891` at `21.200909607985523s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `67988fa204e049a283a072ea53da44c4` at `21.400536074012052s`.
Evidence: `episodes/20261204_1331_r01_asteroid_capitalist/trace.jsonl` event `acc0ef313f7a46d481a1dfe690d8800d` at `21.600815928017255s`.

### V82-01 — Indicator discovery and objective association: FAIL
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 14/16.
Value: `{"discovery_events": 16, "invalid": 2}`
Evidence: `episodes/20261204_1331_r01_cavebots/trace.jsonl` event `0de966f0b0164784987f14306f91e4c5` at `122.06154613598483s`.
Evidence: `episodes/20261204_1331_r01_cavebots/trace.jsonl` event `6dc8e32fda3d46e6acb5f23e5985b073` at `161.8614660759922s`.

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
Value: `{"leaks": 0, "reward_records": 16}`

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
Value: `{"context_reuses": 183, "events": 12274, "malformed": 0, "scene_transitions": 0, "trial_events": 12091}`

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


