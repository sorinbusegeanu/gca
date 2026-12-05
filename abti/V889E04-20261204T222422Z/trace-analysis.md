# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E04", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889E04-20261204T222422Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.06690881081946223, "errors": [], "expected_aggregate": 0.06690881081946223, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E03"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 46637, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 22829469, "dropped": 0, "dropped_essential": 0, "events": 12027, "flush_complete": true, "flush_duration_s": 5.883100675418973e-05, "instrumentation_overhead_s": 0.5414195110788569, "producer_overhead_s": 0.035397841420490295, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 175, "saturation": 0, "serialization_s": 0.36165821633767337, "total_instrumentation_overhead_s": 0.5768173524993472, "trace_bytes": 22829469, "write_errors": 0, "writer_busy_s": 1.228397102211602, "writer_terminated": true, "written": 12027}, {"bytes_written": 22489956, "dropped": 0, "dropped_essential": 0, "events": 12745, "flush_complete": true, "flush_duration_s": 7.112300954759121e-05, "instrumentation_overhead_s": 0.5090037462650798, "producer_overhead_s": 0.033765750704333186, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 208, "saturation": 0, "serialization_s": 0.3545992273138836, "total_instrumentation_overhead_s": 0.542769496969413, "trace_bytes": 22489956, "write_errors": 0, "writer_busy_s": 1.063424589985516, "writer_terminated": true, "written": 12745}, {"bytes_written": 21482323, "dropped": 0, "dropped_essential": 0, "events": 11286, "flush_complete": true, "flush_duration_s": 6.341998232528567e-05, "instrumentation_overhead_s": 0.5161409646389075, "producer_overhead_s": 0.031574133899994195, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 227, "saturation": 0, "serialization_s": 0.5483528312761337, "total_instrumentation_overhead_s": 0.5477150985389017, "trace_bytes": 21482323, "write_errors": 0, "writer_busy_s": 1.2833692618878558, "writer_terminated": true, "written": 11286}, {"bytes_written": 19221004, "dropped": 0, "dropped_essential": 0, "events": 10575, "flush_complete": true, "flush_duration_s": 5.616602720692754e-05, "instrumentation_overhead_s": 0.38671613286715, "producer_overhead_s": 0.02440030121942982, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 227, "saturation": 0, "serialization_s": 0.2298829490900971, "total_instrumentation_overhead_s": 0.41111643408657983, "trace_bytes": 19221004, "write_errors": 0, "writer_busy_s": 0.49380551354261115, "writer_terminated": true, "written": 10575}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5995, "mean_s": 0.05681004987489575, "p95_s": 0.106581, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5995, "mean_s": 0.007950144286905755, "p95_s": 0.018025, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3892, "mean_s": 0.27012373541313334, "p95_s": 0.31894918356556445, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 1 decision boundaries were missed.
Value: `{"attributed_boundaries": 1, "attribution": [{"clock": "recorded", "event_id": "8c0f5deba76c4bd88d7868cf99b8c2dd", "game": "cavebots", "missed": 1, "observation_id": "V889E04-20261204T222422Z_r01_cavebots:1468", "phase_overlap": {"cpu": 1}, "previous_observation_id": "V889E04-20261204T222422Z_r01_cavebots:1467"}], "count": 1, "phase_boundary_overlaps": {"cpu": 1}}`
Evidence: `episodes/V889E04-20261204T222422Z_r01_cavebots/trace.jsonl` event `8c0f5deba76c4bd88d7868cf99b8c2dd` at `294.000810893951s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: 16 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 16, "post_episode_parse_failures": 16}`
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `e736e0071a014ea2a0cf25bd20f4ca7d` at `300.692691793025s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_blarglike/trace.jsonl` event `3db61c69232b429b97b5068395a1320c` at `300.5144508850062s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_blarglike/trace.jsonl` event `78128f239fde4e63a1d5d02ce6622f7d` at `300.5145958480425s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_blarglike/trace.jsonl` event `4270b908b8fc4fa1accec0111c79a6d9` at `300.5148031670251s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_cavebots/trace.jsonl` event `78f3186794fb4af883e08ce16e951da6` at `301.6711857240298s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_cavebots/trace.jsonl` event `f7b6e3abb2a740f992a42cc1d683296e` at `301.6712183760246s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_cavebots/trace.jsonl` event `d66127069254483da358c32bb68a0f35` at `301.6713768260088s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_off_line/trace.jsonl` event `3a4302b6aaa14408b41d329f64853a08` at `300.3756497319555s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_off_line/trace.jsonl` event `14741dbabe6442c3ba0f95080982bd60` at `300.3757507230039s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_off_line/trace.jsonl` event `f654862b0b814b51a50603f09e08bd4a` at `300.3758475049981s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_off_line/trace.jsonl` event `52afa1b583cd448fb427e635d54a6bd4` at `300.3759931299719s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_off_line/trace.jsonl` event `3c55fd7c10f9445e9982ec404205476f` at `300.3761378029594s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "0ec96c9b7b7a4e6a9d666fa5f840407f"}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "12804cf4e5014118b3f5e923a573d032"}, {"episode_id": "V889E04-20261204T222422Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "15ef8b9eb0f0416480fe0d8437e728ba"}, {"episode_id": "V889E04-20261204T222422Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "9be17f6a71514ba8afa06337feb3ee15"}, {"episode_id": "V889E04-20261204T222422Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "7882e88f53a74fbdbe049211e58b31fb"}, {"episode_id": "V889E04-20261204T222422Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "1063966c9578418798fea2816c9ae1f4"}, {"episode_id": "V889E04-20261204T222422Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "c423f128847547a6be2d9aaf6b2c918b"}, {"episode_id": "V889E04-20261204T222422Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b41fc888212044efb0e5d4b48a12ee51"}, {"episode_id": "V889E04-20261204T222422Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "74345fca3e4f403783a499d1286f60c1"}, {"episode_id": "V889E04-20261204T222422Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "4c0dd6f728ff4094b946dbd91d66dc9c"}, {"episode_id": "V889E04-20261204T222422Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "2fcac9ae41104512aaebf9581d4c0156"}], "proposals": 95, "requests": 114, "responses": 114, "unmatched": 11}`
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `80410861bedc4a5ea83c982f93ff348e` at `300.69315383100184s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `914df8861c12472a8dac4b06840b5774` at `300.6931649619946s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_blarglike/trace.jsonl` event `4c02b55e63534914937345f0e9ff98e1` at `300.5153821550193s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_cavebots/trace.jsonl` event `18bb50dbdf3445d18f8d5a22135ffdde` at `301.6719713800121s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_cavebots/trace.jsonl` event `0da3c6a91b494f06bda77e3b3a2bb060` at `301.6719811290386s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_off_line/trace.jsonl` event `beac78ee42ad419d9341c4498f974fdf` at `300.3770516869845s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_off_line/trace.jsonl` event `775f6675ac384f71b9c138826fe50898` at `300.37717974896077s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_off_line/trace.jsonl` event `8c4cbf52d5ac49668bb4f0be8f4fe341` at `300.37726477900287s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_off_line/trace.jsonl` event `031a8c1bdf04423bab26ba8a6ca41938` at `300.3773758189636s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_off_line/trace.jsonl` event `33035eb231524791ac0c7c69674c06b8` at `300.3774317649659s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_off_line/trace.jsonl` event `6d075f9c23d44ad6acd64261845b21eb` at `300.3775463909842s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 595, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1497, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 651, "effective_actions": 595, "physical_inputs": 1362, "selected_decisions": 1497}, "blarglike": {"completed_actions": 673, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1484, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 674, "effective_actions": 673, "physical_inputs": 1349, "selected_decisions": 1484}, "cavebots": {"completed_actions": 404, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1494, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 496, "effective_actions": 404, "physical_inputs": 1392, "selected_decisions": 1494}, "off_line": {"completed_actions": 322, "completed_without_physical_dispatch": 7, "cpu_opportunities": 1465, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 315, "effective_actions": 322, "physical_inputs": 1418, "selected_decisions": 1465}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.4885868171325981, "execution_states": {"cancelled": 1905, "completed": 1994}, "terminal_executions": 3899}`
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `1ac7f8449c5e460a819ccc61e4d1d7b7` at `1.673847159021534s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `d564db93d6594676bd1dc8d3c28835df` at `1.6840318919857964s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `b385241d873540bbaf06ff5910b5a83a` at `2.073956452019047s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `a8e68c41f3bf4d52b8211f98502d5182` at `2.082449447014369s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `aaaaf97a3ced42df8ea417853410cbbf` at `2.4857995280181058s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `78570a32e94f47c6b3692f6168318d66` at `2.4969094290281646s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `7fb1e5ff816249deab733007f49dfeeb` at `2.878268417029176s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `d974504182094abf8d5f3bbc762ef216` at `2.8965302139986306s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `011b920092f94631a686e52a9191492b` at `3.283084453025367s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `81411d6047194574bb636fb408fe4d0c` at `3.293733508035075s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `aed10108a2ee495ab3d3f2b17c4926a8` at `3.672853631025646s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `b9a3b85d29d944f3aa4d526f4a32e2d2` at `3.6852482160320505s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5995 of 5995 eligible samples. 0 violated the rule.
Value: `{"eligible": 5995, "verified": 5995}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 109 of 109 eligible samples. 0 violated the rule.
Value: `{"eligible": 109, "verified": 109}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 25 of 25 eligible samples. 0 violated the rule.
Value: `{"eligible": 25, "verified": 25}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1458 of 1458 eligible samples. 0 violated the rule.
Value: `{"eligible": 1458, "verified": 1458}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 40}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 111, "games": {"asteroid_capitalist": {"count": 25, "median_s": 11.115799, "p95_s": 14.279753}, "blarglike": {"count": 29, "median_s": 7.933318, "p95_s": 11.692798}, "cavebots": {"count": 27, "median_s": 9.296952, "p95_s": 12.612957}, "off_line": {"count": 30, "median_s": 6.153592, "p95_s": 9.981246}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5595, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.199/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.5998, "observed_s": 299.5998}, "blarglike": {"fraction": 0.995325763009776, "lifecycle_s": 299.5997, "observed_s": 298.1993}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.6005, "observed_s": 299.6005}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.60009999999994, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.400/299.600s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5998, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5997, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6005, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859826482033885, "lifecycle_s": 299.60009999999994, "observed_s": 295.40049999999997, "program_success_warning": false}}`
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
Value: `{"episodes": {"V889E04-20261204T222422Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 25.204509581963066, "first_observation_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E04-20261204T222422Z_r01_blarglike": {"actionable_guidance_delay_s": 24.805066214990802, "first_observation_id": "V889E04-20261204T222422Z_r01_blarglike:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E04-20261204T222422Z_r01_cavebots": {"actionable_guidance_delay_s": 46.00580669299234, "first_observation_id": "V889E04-20261204T222422Z_r01_cavebots:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E04-20261204T222422Z_r01_off_line": {"actionable_guidance_delay_s": 21.00192520400742, "first_observation_id": "V889E04-20261204T222422Z_r01_off_line:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `ad777e5f60c141a2a821bbc10cd55407` at `Nones`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_blarglike/trace.jsonl` event `15d2e268f95e41809aa98d2249791927` at `Nones`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_cavebots/trace.jsonl` event `09439ff5a1124da2ac747affcf58cb2b` at `Nones`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_off_line/trace.jsonl` event `d67fdb0061564bd29c4a4fdab489219d` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 5175, "association_rate": 0.0, "associations": [{"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "a8fe9274e5f64f01af92fb1322121319", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "9311f314322949fcb3987b061eb36423", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "4799199b5b864f189cdccd844af97e63", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "e57d76180f02426ea5e40a92b04c9554", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "d697833b58f24b4ab78f4377db8e07f4", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "cf3f022550c041738dc9cc23c0b91e7c", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "7259c07ba9404915b88d43406714386d", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "674da72ff0214cfb92d27e9524ceb827", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "3a0095cf7aec4eec953e2a3859ff3295", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "1eacde555c614dc9bad5b69ad2ec0479", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "28cd436829e24742ba4b3b27b1ffc6ae", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "bdacf9d14fbe4b0e820a573bd6fec27e", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "1789aa57a1924c8e8c2709c5ecdafce9", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "c5b390bf673f41f5b065ed070bff7f6b", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "e72a82ce7c8a490888321ca28d1b4391", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "cc063bfa829d49bd8a558e52ecc21d87", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "04c551d3e4ce4913934d22beb2633e95", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "f19555a900d9452fb04239a3642bf7e7", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "39b38c230cfb426aafbfe9e31a85744b", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "b7c7ee455650470987f7ec342ce48af4", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "3b975c8b21bd41e987b7087595c57a10", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "8ffebf7454f54a35a4fc033b71990df5", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "b9e08846d91040969bc0482dd8b94fa5", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "bb770d98ebf342e5b7e7fb04e0ee5d6c", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "6e162720bf834800b4cda1027852c7ba", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "15680f326e304924924d2a585f058246", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "cfaa525256c6480a8bdb24e9a2dfd90e", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "2aa45c4cb93c4c6184be1f027ae9ee3d", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "4fe29544ceb74ae9b6daab5f690e0643", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "59d74b8ead2449df98b65d0209143d4b", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "180c2bc9af084c2894ccaf91a438f426", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}, {"episode_id": "V889E04-20261204T222422Z_r01_asteroid_capitalist", "guidance_event_id": "5326776c7e864c16a6cf26e03f2dc9e7", "guidance_request_id": "95b98ccaf5294374952e91277ba1a483", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `a8fe9274e5f64f01af92fb1322121319` at `25.400692433991935s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `9311f314322949fcb3987b061eb36423` at `25.60055909201037s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `4799199b5b864f189cdccd844af97e63` at `25.80221844703192s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `e57d76180f02426ea5e40a92b04c9554` at `26.001207645982504s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `d697833b58f24b4ab78f4377db8e07f4` at `26.217863544006832s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `cf3f022550c041738dc9cc23c0b91e7c` at `26.400944147026166s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `7259c07ba9404915b88d43406714386d` at `26.612019932013936s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `674da72ff0214cfb92d27e9524ceb827` at `26.800628429977223s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `3a0095cf7aec4eec953e2a3859ff3295` at `27.00120161502855s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `1eacde555c614dc9bad5b69ad2ec0479` at `27.200798955978826s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `28cd436829e24742ba4b3b27b1ffc6ae` at `27.40091706602834s`.
Evidence: `episodes/V889E04-20261204T222422Z_r01_asteroid_capitalist/trace.jsonl` event `bdacf9d14fbe4b0e820a573bd6fec27e` at `27.601188924978487s`.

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
Value: `{"context_reuses": 0, "events": 4650, "malformed": 0, "scene_transitions": 1, "trial_events": 4649}`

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


