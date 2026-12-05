# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E03", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889R03-20261205T013242Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.058870308075597386, "errors": [], "expected_aggregate": 0.058870308075597386, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E02"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 46775, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 23220754, "dropped": 0, "dropped_essential": 0, "events": 12091, "flush_complete": true, "flush_duration_s": 5.9440964832901955e-05, "instrumentation_overhead_s": 0.5340939593152143, "producer_overhead_s": 0.03527525928802788, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 234, "saturation": 0, "serialization_s": 0.35958319198107347, "total_instrumentation_overhead_s": 0.5693692186032422, "trace_bytes": 23220754, "write_errors": 0, "writer_busy_s": 1.1577481520944275, "writer_terminated": true, "written": 12091}, {"bytes_written": 22663990, "dropped": 0, "dropped_essential": 0, "events": 12909, "flush_complete": true, "flush_duration_s": 5.583500023931265e-05, "instrumentation_overhead_s": 0.5156221659271978, "producer_overhead_s": 0.03506188793107867, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 310, "saturation": 0, "serialization_s": 0.34692963323323056, "total_instrumentation_overhead_s": 0.5506840538582765, "trace_bytes": 22663990, "write_errors": 0, "writer_busy_s": 1.069120593369007, "writer_terminated": true, "written": 12909}, {"bytes_written": 21212444, "dropped": 0, "dropped_essential": 0, "events": 11184, "flush_complete": true, "flush_duration_s": 7.158395601436496e-05, "instrumentation_overhead_s": 0.5098218054627068, "producer_overhead_s": 0.03261230600764975, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 130, "saturation": 0, "serialization_s": 0.5596128747565672, "total_instrumentation_overhead_s": 0.5424341114703566, "trace_bytes": 21212444, "write_errors": 0, "writer_busy_s": 1.2595285509014502, "writer_terminated": true, "written": 11184}, {"bytes_written": 18837909, "dropped": 0, "dropped_essential": 0, "events": 10587, "flush_complete": true, "flush_duration_s": 6.658496567979455e-05, "instrumentation_overhead_s": 0.39542518043890595, "producer_overhead_s": 0.02433609712170437, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 264, "saturation": 0, "serialization_s": 0.23019199311966076, "total_instrumentation_overhead_s": 0.4197612775606103, "trace_bytes": 18837909, "write_errors": 0, "writer_busy_s": 0.5970486982841976, "writer_terminated": true, "written": 10587}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5995, "mean_s": 0.05293394979149291, "p95_s": 0.103184, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5995, "mean_s": 0.008218813511259384, "p95_s": 0.018567, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3786, "mean_s": 0.2687390212519896, "p95_s": 0.31715057365363464, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 1 decision boundaries were missed.
Value: `{"attributed_boundaries": 1, "attribution": [{"clock": "recorded", "event_id": "ee588b77cca946979e78e35ffada8d13", "game": "cavebots", "missed": 1, "observation_id": "V889R03-20261205T013242Z_r01_cavebots:996", "phase_overlap": {"cpu": 1}, "previous_observation_id": "V889R03-20261205T013242Z_r01_cavebots:995"}], "count": 1, "phase_boundary_overlaps": {"cpu": 1}}`
Evidence: `episodes/V889R03-20261205T013242Z_r01_cavebots/trace.jsonl` event `ee588b77cca946979e78e35ffada8d13` at `199.60075262200553s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: 15 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 15, "post_episode_parse_failures": 15}`
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `0ce5c4089d4b423cb56013b9d737294b` at `300.7448901809985s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_blarglike/trace.jsonl` event `137004da3ebd42589fb34fbcc26eb247` at `300.5145519130165s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_blarglike/trace.jsonl` event `ff4e2f3a845642d68cd8a4e6a39b7e51` at `300.514743724023s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_cavebots/trace.jsonl` event `643e01b7e7da4ac7ad9bafb7a89b3c2d` at `301.58766181004466s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_cavebots/trace.jsonl` event `1fc6e0e3e1e14be7b8e6bef24e9f5211` at `301.5876962650218s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_cavebots/trace.jsonl` event `d999cc68b9aa4122927861cf54bb81dd` at `301.5877635810175s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_cavebots/trace.jsonl` event `e83a1d3e871946e68310615d597cba9f` at `301.5879328890005s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_off_line/trace.jsonl` event `4f21950ead7b4b73820d5a2c6c0b1326` at `300.37992582598235s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_off_line/trace.jsonl` event `446ce83e495d44949b68563d5ecbadb8` at `300.38000646798173s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_off_line/trace.jsonl` event `bcc2eacda4064ac68d08d75017e9e944` at `300.38008893298684s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_off_line/trace.jsonl` event `c2694c25caee4304b9da3f005b00f9be` at `300.38042226899415s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_off_line/trace.jsonl` event `a14451d3e04c4896afc10e27a43a7fc2` at `300.38064113096334s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "940d4158aea14c25b211a1071dd92719"}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "00dbf874eac74077a73a7c1070317eef"}, {"episode_id": "V889R03-20261205T013242Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "cc4243ea7f3c4bff9c9d98b0d3038326"}, {"episode_id": "V889R03-20261205T013242Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "c7a50a5fb36d49e6a2e478ca5c46e391"}, {"episode_id": "V889R03-20261205T013242Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "b22f23d6b0474730bad5e9a38e6544c4"}, {"episode_id": "V889R03-20261205T013242Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "efaea0960e594670a0fb97a54c42a662"}, {"episode_id": "V889R03-20261205T013242Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "4f3fd77bb1464fdf909a1bbbc9b75e54"}, {"episode_id": "V889R03-20261205T013242Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ad003e4458494263b82cd3d6d8d81e09"}, {"episode_id": "V889R03-20261205T013242Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "fe18fc72fa8c4280b2c0fed52e472bc4"}, {"episode_id": "V889R03-20261205T013242Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "e5c63e7dc35545239440a8b43dbd3231"}, {"episode_id": "V889R03-20261205T013242Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "9307f24cb94941f6abb69f841412523b"}, {"episode_id": "V889R03-20261205T013242Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "f859cb63077e4fb5bb158fd918d46156"}, {"episode_id": "V889R03-20261205T013242Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "a7d635bca92046e4b84f57566cab8c6b"}], "proposals": 100, "requests": 118, "responses": 118, "unmatched": 13}`
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `ca75c54ebbf94c349130ffb752728712` at `300.7457679210347s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `134c9ac1dd1748e0bdf7d02fa78f1743` at `300.74577986402437s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_blarglike/trace.jsonl` event `8ad71f75e0a54b0899ce1d8706cbf132` at `300.5156540450407s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_cavebots/trace.jsonl` event `5b720f271ff94b9187eb6ce1d25fa66d` at `301.5889441400068s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_cavebots/trace.jsonl` event `2648159c01e24385a938242984ed6042` at `301.58895500103245s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_off_line/trace.jsonl` event `4de68cfe7aa947d6a324a14f894bc5c9` at `300.3809770019725s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_off_line/trace.jsonl` event `9be41d9b7db6431aaa9e769f2e86e879` at `300.38104966899846s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_off_line/trace.jsonl` event `1503cca728ef45eca509c7faac2e135a` at `300.3810979889822s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_off_line/trace.jsonl` event `4cacb8d2cefe4fd0bd12a9d85868025a` at `300.3811499970034s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_off_line/trace.jsonl` event `84e0c58330224afbbaacaf6927d67482` at `300.38116023596376s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_off_line/trace.jsonl` event `2b286a7152154227a81cb4c9b2b7f281` at `300.38122501800535s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_off_line/trace.jsonl` event `5d3597a970a04fffa1f8e3ef632025e6` at `300.38126813899726s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 549, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1494, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 601, "effective_actions": 549, "physical_inputs": 1508, "selected_decisions": 1494}, "blarglike": {"completed_actions": 689, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1468, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 690, "effective_actions": 689, "physical_inputs": 1381, "selected_decisions": 1468}, "cavebots": {"completed_actions": 379, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1490, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 494, "effective_actions": 379, "physical_inputs": 1265, "selected_decisions": 1490}, "off_line": {"completed_actions": 311, "completed_without_physical_dispatch": 1, "cpu_opportunities": 1467, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 310, "effective_actions": 311, "physical_inputs": 1362, "selected_decisions": 1467}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.49169522805167415, "execution_states": {"cancelled": 1865, "completed": 1928}, "terminal_executions": 3793}`
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `7ecadf67a8724585ae5812b17869c2b0` at `1.9433265080442652s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `63ec7f7ba9064b99a4692355c71f248f` at `2.3375069739995524s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `96671ffdc5534f529a81f97a781f9e45` at `2.345824841002468s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `2b3888f5550d4bfca624b9a2dd7bffe3` at `2.7542718769982457s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `271e825303644bfa9836e1eaa5332597` at `2.762352357036434s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `aed3d656ce2349a4adb3fb4e01da0dcb` at `3.143824482045602s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `bf9c4c6c1e534bdd906c6c3ef25b5e52` at `3.158035929023754s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `2b0462c922754312b8dc239f93188615` at `3.543342161050532s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `ada9d330e24e429bbc41b08744ab3cb2` at `3.9425229160115123s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `fe9ddf24f88d47f099dee2b239494815` at `4.342125966039021s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `02405da3cbab42e3ba4b0bdef8bb7893` at `4.740753912017681s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `1dbc2de2bbed452da514de48a19f0c0d` at `5.141201328020543s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5995 of 5995 eligible samples. 0 violated the rule.
Value: `{"eligible": 5995, "verified": 5995}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 126 of 126 eligible samples. 0 violated the rule.
Value: `{"eligible": 126, "verified": 126}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 40 of 40 eligible samples. 0 violated the rule.
Value: `{"eligible": 40, "verified": 40}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1400 of 1400 eligible samples. 0 violated the rule.
Value: `{"eligible": 1400, "verified": 1400}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 54}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 115, "games": {"asteroid_capitalist": {"count": 28, "median_s": 8.1694925, "p95_s": 11.60676}, "blarglike": {"count": 28, "median_s": 8.170883, "p95_s": 12.332468}, "cavebots": {"count": 29, "median_s": 7.66096, "p95_s": 11.337122}, "off_line": {"count": 30, "median_s": 7.31219, "p95_s": 12.128654}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5595, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.199/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.611/299.611s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.59909999999996, "observed_s": 299.59909999999996}, "blarglike": {"fraction": 0.9953227621237524, "lifecycle_s": 299.5999, "observed_s": 298.1986}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.61120000000005, "observed_s": 299.61120000000005}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.6009, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.401/299.601s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.59909999999996, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5999, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.61120000000005, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859823518554183, "lifecycle_s": 299.6009, "observed_s": 295.4012, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: INSUFFICIENT_EVIDENCE
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889R03-20261205T013242Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 26.00699727598112, "first_observation_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R03-20261205T013242Z_r01_blarglike": {"actionable_guidance_delay_s": 25.406967051967513, "first_observation_id": "V889R03-20261205T013242Z_r01_blarglike:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R03-20261205T013242Z_r01_cavebots": {"actionable_guidance_delay_s": 46.206397197966, "first_observation_id": "V889R03-20261205T013242Z_r01_cavebots:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R03-20261205T013242Z_r01_off_line": {"actionable_guidance_delay_s": 11.000919427955523, "first_observation_id": "V889R03-20261205T013242Z_r01_off_line:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `0cbad3c526ae4a3c944f4731f58d7de1` at `Nones`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_blarglike/trace.jsonl` event `2bed327beccb4cfca1036bf06b692370` at `Nones`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_cavebots/trace.jsonl` event `ddb7c9d4d95e46309c15d58bd85405df` at `Nones`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_off_line/trace.jsonl` event `fdc28803de2a4523841fdaab208f7e8e` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 5219, "association_rate": 0.0, "associations": [{"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "68889e4d824345398702399522b9069a", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "85c63a0b50e342348e500a3862e1b791", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "75fd62f17bc74a07bf9ddac4df0141af", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "170a9a5f151f415d97403576a63511c8", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "15a4aa1dfefb4d75ac7a9c5aea351e33", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "41a168a400974ba194049b2a1789b33c", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "6ff4c6e977a44657abef0aa77bf41207", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "db96d7aeacac4ca9b28c15a17abcd91d", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "933d23e5c98648e18c2a0b9e39d0ca84", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "bb9023172dd144ed830a8dfba63c8f8e", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "338ad7bd543c4adfa4c8c52074ff2c77", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "0a03424e80b8494a98967137e7fe740e", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "c7b7ed09b0db434298b03f8d973423b0", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "3e7d7894b8ad47bd9fa1470a5695a3c5", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "de4ff110797447e98ec1c5cd3ec68f60", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "2e1c915d37034fe19567576c6440b457", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "82ad0f48871345b490fcaffe4dfffee4", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "a4eb7ea434034b949c265cd0ad4df7b1", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "9e808bfb4fdf4b1794cc193f175150b0", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "12279c6f2d2d45bda137b50653237c40", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "2d6a9df25c684d23a97c033acaa88c6e", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "4777fdda47ae4308a81ca46112f3ac9d", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "fdb106111da841f3a44c985e130c788f", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "1eb0f24b624644208b027511dddde1a8", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "edfed1eb3f8a45f2b834dae118bf1d66", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "2de2df65ffa8499396147e14bb5c4b15", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "3cb593ed98164af3b31bd86fab6c901b", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "f23c3d590e37408eadb5eb8e4f9e62e9", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "d8ab466e5be248ba983b993d56306fac", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "69e1a2e0cf2643c19fc9c5281d60afe6", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "d1cf9f4306a04fdeb62f6fe1a8ffe6d4", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}, {"episode_id": "V889R03-20261205T013242Z_r01_asteroid_capitalist", "guidance_event_id": "22d0627e943c40628ad2baac08ac26b7", "guidance_request_id": "e2ad6af4a6064cffa71b7c040a0a3b80", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `68889e4d824345398702399522b9069a` at `26.201127831009217s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `85c63a0b50e342348e500a3862e1b791` at `26.401173751975875s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `75fd62f17bc74a07bf9ddac4df0141af` at `26.600980393995997s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `170a9a5f151f415d97403576a63511c8` at `26.80096914799651s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `15a4aa1dfefb4d75ac7a9c5aea351e33` at `27.001158658997156s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `41a168a400974ba194049b2a1789b33c` at `27.20035902102245s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `6ff4c6e977a44657abef0aa77bf41207` at `27.40080984396627s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `db96d7aeacac4ca9b28c15a17abcd91d` at `27.601220040000044s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `933d23e5c98648e18c2a0b9e39d0ca84` at `27.800411905976944s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `bb9023172dd144ed830a8dfba63c8f8e` at `28.00103800802026s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `338ad7bd543c4adfa4c8c52074ff2c77` at `28.20088061701972s`.
Evidence: `episodes/V889R03-20261205T013242Z_r01_asteroid_capitalist/trace.jsonl` event `0a03424e80b8494a98967137e7fe740e` at `28.400435864983592s`.

### V82-01 — Indicator discovery and objective association: NOT_APPLICABLE
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Objective reward capability is disabled for this run.

### V82-02 — Indicator measurement integrity: NOT_APPLICABLE
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Objective reward capability is disabled for this run.

### V82-03 — Indicator temporal consistency: NOT_APPLICABLE
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Objective reward capability is disabled for this run.

### V82-04 — Objective reward semantics: NOT_APPLICABLE
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Objective reward capability is disabled for this run.

### V82-05 — Reward attribution: NOT_APPLICABLE
Expected: Attributed outcomes reference eligible physical executions.
Observed: Objective reward capability is disabled for this run.

### V82-06 — Objective reward learning influence: NOT_APPLICABLE
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: Objective reward capability is disabled for this run.

### V82-07 — Objective reward duplicate prevention: NOT_APPLICABLE
Expected: Each reward event produces at most one learning update.
Observed: Objective reward capability is disabled for this run.

### V82-08 — Evaluator isolation: NOT_APPLICABLE
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Objective reward capability is disabled for this run.

### V82-09 — Objective extraction runtime budget: NOT_APPLICABLE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Objective reward capability is disabled for this run.

### V82-10 — Offline reward/progress alignment: NOT_APPLICABLE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Objective reward capability is disabled for this run.

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 4613, "malformed": 0, "scene_transitions": 4, "trial_events": 4609}`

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


