# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E14", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: FAIL
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 0/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": false, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 0, "expected": 4, "missing": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "run_id": "V889E14-20261205T003915Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.026839058075597385, "errors": [], "expected_aggregate": 0.026839058075597385, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_reference", "compatible": false, "reference": "V8.8.9-E13"}, {"classification": "incomplete_current_run", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 12069, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 6403732, "dropped": 0, "dropped_essential": 0, "events": 3154, "flush_complete": true, "flush_duration_s": 6.030302029103041e-05, "instrumentation_overhead_s": 0.16614805615972728, "producer_overhead_s": 0.008621288288850337, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 34, "saturation": 0, "serialization_s": 0.10247494088253006, "total_instrumentation_overhead_s": 0.1747693444485776, "trace_bytes": 6403732, "write_errors": 0, "writer_busy_s": 0.3751893765293062, "writer_terminated": true, "written": 3154}, {"bytes_written": 5609777, "dropped": 0, "dropped_essential": 0, "events": 3025, "flush_complete": true, "flush_duration_s": 5.950103513896465e-05, "instrumentation_overhead_s": 0.13703330146381631, "producer_overhead_s": 0.007582995458506048, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 19, "saturation": 0, "serialization_s": 0.08750562480418012, "total_instrumentation_overhead_s": 0.14461629692232236, "trace_bytes": 5609777, "write_errors": 0, "writer_busy_s": 0.23124473163625225, "writer_terminated": true, "written": 3025}, {"bytes_written": 7245589, "dropped": 0, "dropped_essential": 0, "events": 3819, "flush_complete": true, "flush_duration_s": 7.08930310793221e-05, "instrumentation_overhead_s": 0.18450947781093419, "producer_overhead_s": 0.00848582130856812, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 36, "saturation": 0, "serialization_s": 0.11451494361972436, "total_instrumentation_overhead_s": 0.1929952991195023, "trace_bytes": 7245589, "write_errors": 0, "writer_busy_s": 0.3775989303831011, "writer_terminated": true, "written": 3819}, {"bytes_written": 4313316, "dropped": 0, "dropped_essential": 0, "events": 2067, "flush_complete": true, "flush_duration_s": 7.585296407341957e-05, "instrumentation_overhead_s": 0.09606018092017621, "producer_overhead_s": 0.0042729752021841705, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 28, "saturation": 0, "serialization_s": 0.05416944215539843, "total_instrumentation_overhead_s": 0.10033315612236038, "trace_bytes": 4313316, "write_errors": 0, "writer_busy_s": 0.1242765968781896, "writer_terminated": true, "written": 2067}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1289, "mean_s": 0.056648525213343674, "p95_s": 0.108699, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1289, "mean_s": 0.008573034829310362, "p95_s": 0.016893, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1041, "mean_s": 0.27198419489295694, "p95_s": 0.32116390875307843, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 4, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0}`

### T-04 — Tactical recommendation age and processing stages: FAIL
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.727242 s; successful requests 315/478; stage samples 1741.
Value: `{"recommendation_age_s": {"count": 313, "max": 0.89558, "mean": 0.646331, "median": 0.641289, "p95": 0.727242, "p99": 0.875533}, "stage_latency_s": {"arbitration_to_dispatch_s": {"count": 5, "max": 0.237344, "mean": 0.207439, "median": 0.200103, "p95": 0.237344, "p99": 0.237344}, "capture_to_arbitration_s": {"count": 313, "max": 0.89558, "mean": 0.646331, "median": 0.641289, "p95": 0.727242, "p99": 0.875533}, "capture_to_completion_s": {"count": 315, "max": 0.749466, "mean": 0.533819, "median": 0.53219, "p95": 0.663642, "p99": 0.699797}, "inference_s": {"count": 315, "max": 0.439686, "mean": 0.391532, "median": 0.399973, "p95": 0.427323, "p99": 0.434736}, "preprocessing_s": {"count": 478, "max": 0.032616, "mean": 0.014658, "median": 0.01436, "p95": 0.024063, "p99": 0.026335}, "queue_wait_s": {"count": 315, "max": 0.196378, "mean": 0.076373, "median": 0.063368, "p95": 0.181419, "p99": 0.190652}}, "submitted": 478, "successful": 315}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 5, "cpu_agreement": 0, "dispatched": 5, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 61, "selected": 13, "visual_view_counts": {"overview": 478}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "352063963e454df8b34cca3f264a058a"}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "e615f15874e3438989f43f8daf568cf6"}, {"episode_id": "V889E14-20261205T003915Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "8d48a7f3c4f04c2b94eebcda51b81579"}, {"episode_id": "V889E14-20261205T003915Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "08e489ed644a4657ae975468da76a41d"}, {"episode_id": "V889E14-20261205T003915Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "cc36aed3561a4e80b31f89aeb9d40789"}, {"episode_id": "V889E14-20261205T003915Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "b03f25774a1a43cb87563396c8d217ef"}, {"episode_id": "V889E14-20261205T003915Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "4b4aec0ee0624cd2a51a6c97737128ca"}, {"episode_id": "V889E14-20261205T003915Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "bd8aaabbe54a4f2887339f42139d8dcb"}, {"episode_id": "V889E14-20261205T003915Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "022ae595b18c4664aa04e7572c043434"}], "proposals": 17, "requests": 17, "responses": 17, "unmatched": 9}`
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `161315b30b2747d1904561937ccfee1b` at `67.33038295601727s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `b7fba2a1f78242f7b95e1204bf10e050` at `67.33045449102065s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_blarglike/trace.jsonl` event `47c1754904044d419dafcd279f6601cf` at `67.03328657604288s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_blarglike/trace.jsonl` event `a41d147225684c22b8691123aeff769a` at `67.03332297404995s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_cavebots/trace.jsonl` event `702224ab11da4a248bc8541028db556f` at `76.6566655759816s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_cavebots/trace.jsonl` event `9b281276578544a6ac897b0657681ce7` at `76.65674028598005s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_off_line/trace.jsonl` event `82eeacf43f3b4cab823b741ff8af3e1b` at `50.297702283016406s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_off_line/trace.jsonl` event `3d47e1b79f234f2a8103bd6f229b1cb3` at `50.29773422301514s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_off_line/trace.jsonl` event `c7648f8587c94451950c515e773b1f9d` at `50.2977540899883s`.

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 24.391, "end_s": 68.4011, "first_observation_id": "V889E14-20261205T003915Z_r01_cavebots:219", "game_id": "cavebots", "last_observation_id": "V889E14-20261205T003915Z_r01_cavebots:340", "lifecycle_owned": false, "preceding_execution_id": "fc7c86237872468aa6aa8953f76741e2:5103ae61", "start_s": 44.0105}]`
Evidence: `episodes/V889E14-20261205T003915Z_r01_cavebots/trace.jsonl` event `f37a5ea8ee4d495fab8dea4a265bed48` at `44.0105s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: WARNING
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 333, "lifecycle_samples": 332, "recovery": null}, "blarglike": {"decision_count": 332, "lifecycle_samples": 331, "recovery": null}, "cavebots": {"decision_count": 375, "lifecycle_samples": 374, "recovery": null}, "off_line": {"decision_count": 249, "lifecycle_samples": 248, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 140, "completed_without_physical_dispatch": 0, "cpu_opportunities": 328, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 157, "effective_actions": 140, "physical_inputs": 281, "selected_decisions": 328}, "blarglike": {"completed_actions": 140, "completed_without_physical_dispatch": 0, "cpu_opportunities": 325, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 141, "effective_actions": 140, "physical_inputs": 283, "selected_decisions": 325}, "cavebots": {"completed_actions": 66, "completed_without_physical_dispatch": 0, "cpu_opportunities": 372, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 107, "effective_actions": 66, "physical_inputs": 252, "selected_decisions": 372}, "off_line": {"completed_actions": 56, "completed_without_physical_dispatch": 0, "cpu_opportunities": 230, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 57, "effective_actions": 56, "physical_inputs": 231, "selected_decisions": 230}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.6138328530259366, "execution_states": {"cancelled": 639, "completed": 402}, "terminal_executions": 1041}`
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `6234f1749cc14d66b27f1de8dee34681` at `2.1396251500118524s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `98187ff5258b4da09ffeae302c2e256f` at `2.1502952380105853s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `e9208f15f485488f8ef8a44942b8afbf` at `2.5276221730164252s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `0d1af85fe2bc4988b4e45543daf5aaeb` at `2.543719489010982s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `59e7fd13771e4cbc98a75e20614ffbce` at `2.93187878804747s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `c9bb890212a54c9a8148ed4f51f203ba` at `2.944905142998323s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `8c3df9bdd11847ae9327c796496a7359` at `3.326338414044585s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `56ed1d806e614290af02bb0f0c187cf6` at `3.3420958910137415s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `5df1e1334d8b4e8ebb01a498d2adae41` at `3.726617385051213s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `2f4008d399cb462b9b20420f3dcf7208` at `3.7396684770355932s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `ac42fbca095e4cd3b2d3a7c2b0fc4936` at `4.139983956003562s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `3e74446119804fe6833e30b0f59aaf39` at `4.153523386048619s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 1285 of 1285 eligible samples. 0 violated the rule.
Value: `{"eligible": 1285, "verified": 1285}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 7 of 7 eligible samples. 0 violated the rule.
Value: `{"eligible": 7, "verified": 7}`

### F6-03 — Macro horizon: NOT_APPLICABLE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 347 of 347 eligible samples. 0 violated the rule.
Value: `{"eligible": 347, "verified": 347}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 7}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 17, "games": {"asteroid_capitalist": {"count": 5, "median_s": 11.37086, "p95_s": 18.949188}, "blarglike": {"count": 3, "median_s": 22.862213, "p95_s": 32.933225}, "cavebots": {"count": 5, "median_s": 5.551919, "p95_s": 26.489392}, "off_line": {"count": 4, "median_s": 10.07761, "p95_s": 20.766181}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 889, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889E14-20261205T003915Z_r01_asteroid_capitalist": 16.924863672000356, "V889E14-20261205T003915Z_r01_blarglike": 33.900860407040454, "V889E14-20261205T003915Z_r01_cavebots": 19.649319320975337, "V889E14-20261205T003915Z_r01_off_line": 26.168844414001796}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 66.400/66.400s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 64.800/66.200s=0.979 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 74.800/74.800s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 66.3998, "observed_s": 66.3998}, "blarglike": {"fraction": 0.9788504851201132, "lifecycle_s": 66.20009999999999, "observed_s": 64.8}, "cavebots": {"fraction": 1.0, "lifecycle_s": 74.80030000000001, "observed_s": 74.80030000000001}, "off_line": {"fraction": 0.0, "lifecycle_s": 49.601800000000004, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 45.401/49.602s=0.915 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 66.3998, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 66.20009999999999, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 74.80030000000001, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9153155732251652, "lifecycle_s": 49.601800000000004, "observed_s": 45.401300000000006, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889E14-20261205T003915Z_r01_asteroid_capitalist": 16.924863672000356, "V889E14-20261205T003915Z_r01_blarglike": 33.900860407040454, "V889E14-20261205T003915Z_r01_cavebots": 19.649319320975337, "V889E14-20261205T003915Z_r01_off_line": 26.168844414001796}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889E14-20261205T003915Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 16.000678712967783, "first_observation_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.016351422993466258, "provisional_before_first_decision": true, "validated_objective_delay_s": 16.00042359402869}, "V889E14-20261205T003915Z_r01_blarglike": {"actionable_guidance_delay_s": 33.201340470986906, "first_observation_id": "V889E14-20261205T003915Z_r01_blarglike:0", "objective_request_delay_s": 10.210567423026077, "provisional_before_first_decision": true, "validated_objective_delay_s": 33.200965385942254}, "V889E14-20261205T003915Z_r01_cavebots": {"actionable_guidance_delay_s": 17.8003823220497, "first_observation_id": "V889E14-20261205T003915Z_r01_cavebots:0", "objective_request_delay_s": 0.009678676025941968, "provisional_before_first_decision": true, "validated_objective_delay_s": 17.80014550697524}, "V889E14-20261205T003915Z_r01_off_line": {"actionable_guidance_delay_s": 25.60051196202403, "first_observation_id": "V889E14-20261205T003915Z_r01_off_line:0", "objective_request_delay_s": 4.803698001021985, "provisional_before_first_decision": true, "validated_objective_delay_s": 25.600285096035805}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `6143393a21da449384b2fd8ac4bdc672` at `Nones`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_blarglike/trace.jsonl` event `95fe6f0aa3f84e00816b949d378c6504` at `Nones`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_cavebots/trace.jsonl` event `31adcec72b914e41a1cbf68d15f0b0da` at `Nones`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_off_line/trace.jsonl` event `77c15a011e0447b09164551be2d95d2c` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 493, "association_rate": 0.0, "associations": [{"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "f4737a08de3e4bc3915a06f45e992bb4", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "18163aaef0b942149595a086a627e406", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "adf1910939ac43ee826c42a337f1c5d2", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "847bacf566e84cb8b49c71c7c72826b3", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "8302965a2b53494db9632cb22dc49831", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "5d25bc79ae914af8a8b3eafe45941727", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "4c6480379f214076bb59a3cb95fa9d87", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "d080b77bf2da45a0a1c02689c8c849aa", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "1146cd051ba54e35976a11eea0e3cfb9", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "0b820d5a87bd4bdbae1308545af9f35f", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "b1612cc1d70149868615ff5bfad29378", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "61efb2f2707c430da917d826a817b58a", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "cd24130c9ca843a6bb9c10a961f5c3d3", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "1ff20092fe1f4274bd97aa51d455bc49", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "0a4c316bb2b14dc08a6e503cda9ad5e4", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "0f9566fb65e64e4e8ef6743bdd55b6ce", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "367a7951ff264a17a7b4f197582af0df", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "65884d7d608d434d9cb9e9f6da5ba8ca", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "4878f147c950411da5a120a7969a0963", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "8aa02414faea4e7bb669ae390975af36", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "1394e0d1ab2d4d8a8d9d7fb336d98019", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "18882f1f6a6b4aecafd5e32538c28b08", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "35eedd7ad4c74691b403709c6d26c382", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "00af02c4cb3649a78e9d306b9812564d", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "6a8a07c19c0646258e41e63a640b67ce", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "5ad3dd616d10465586da228fd3245107", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "4d5bd9ec4fc04c44b16a3aaea7c87c2c", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "59be358e69da4f80a1bb89dee4dbb2fc", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "8e5c2ac8e49c47eeb7bf7763cd646b40", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "afa83c2b69d64e31bddcc5f4f626e68d", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "f0dc80a05ff94fedb723ca30ed863863", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}, {"episode_id": "V889E14-20261205T003915Z_r01_asteroid_capitalist", "guidance_event_id": "07fb6990970a49e9af45af846ef6742c", "guidance_request_id": "1dac2b132f214dd9a23b822f9d35ef7a", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `f4737a08de3e4bc3915a06f45e992bb4` at `31.40301738702692s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `18163aaef0b942149595a086a627e406` at `31.60112491901964s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `adf1910939ac43ee826c42a337f1c5d2` at `31.801292552030645s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `847bacf566e84cb8b49c71c7c72826b3` at `32.000941711012274s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `8302965a2b53494db9632cb22dc49831` at `32.20066944800783s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `5d25bc79ae914af8a8b3eafe45941727` at `32.40092438500142s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `4c6480379f214076bb59a3cb95fa9d87` at `32.60109785903478s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `d080b77bf2da45a0a1c02689c8c849aa` at `32.80129354505334s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `1146cd051ba54e35976a11eea0e3cfb9` at `33.002260490029585s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `0b820d5a87bd4bdbae1308545af9f35f` at `33.20127153000794s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `b1612cc1d70149868615ff5bfad29378` at `33.40085210005054s`.
Evidence: `episodes/V889E14-20261205T003915Z_r01_asteroid_capitalist/trace.jsonl` event `61efb2f2707c430da917d826a817b58a` at `33.60108307201881s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 4/4.
Value: `{"discovery_events": 4, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 4}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 257}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 333, "events": 1624, "malformed": 0, "scene_transitions": 1, "trial_events": 1290}`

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
| F6-03 | Macro timing and execution horizon | Not applicable | F6-03 | NOT_APPLICABLE |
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
| M-02 | Response contract and schema validity | Partial | R-06 | PASS |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Partial | R-06 | PASS |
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
| B-02 | Game and episode coverage | Covered | B-02 | FAIL |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | PASS |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


