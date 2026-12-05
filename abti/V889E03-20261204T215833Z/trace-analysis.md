# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E03", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889E03-20261204T215833Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.07024009905391948, "errors": [], "expected_aggregate": 0.07024009905391948, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E02"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 46627, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 23205591, "dropped": 0, "dropped_essential": 0, "events": 12117, "flush_complete": true, "flush_duration_s": 0.0001313459943048656, "instrumentation_overhead_s": 0.5394503605202772, "producer_overhead_s": 0.035035430279094726, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 233, "saturation": 0, "serialization_s": 0.353444624284748, "total_instrumentation_overhead_s": 0.5744857907993719, "trace_bytes": 23205591, "write_errors": 0, "writer_busy_s": 1.2414745521964505, "writer_terminated": true, "written": 12117}, {"bytes_written": 22389512, "dropped": 0, "dropped_essential": 0, "events": 12615, "flush_complete": true, "flush_duration_s": 7.405894575640559e-05, "instrumentation_overhead_s": 0.50304697570391, "producer_overhead_s": 0.033329536439850926, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 223, "saturation": 0, "serialization_s": 0.3436412066803314, "total_instrumentation_overhead_s": 0.5363765121437609, "trace_bytes": 22389512, "write_errors": 0, "writer_busy_s": 1.0882312091998756, "writer_terminated": true, "written": 12615}, {"bytes_written": 21229123, "dropped": 0, "dropped_essential": 0, "events": 11331, "flush_complete": true, "flush_duration_s": 0.0001881830394268036, "instrumentation_overhead_s": 0.5142761879833415, "producer_overhead_s": 0.03204702021321282, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 186, "saturation": 0, "serialization_s": 0.3504541927250102, "total_instrumentation_overhead_s": 0.5463232081965543, "trace_bytes": 21229123, "write_errors": 0, "writer_busy_s": 1.0671655072364956, "writer_terminated": true, "written": 11331}, {"bytes_written": 18948917, "dropped": 0, "dropped_essential": 0, "events": 10560, "flush_complete": true, "flush_duration_s": 0.00012250000145286322, "instrumentation_overhead_s": 0.40103841020027176, "producer_overhead_s": 0.02401128562632948, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 269, "saturation": 0, "serialization_s": 0.22441914514638484, "total_instrumentation_overhead_s": 0.42504969582660124, "trace_bytes": 18948917, "write_errors": 0, "writer_busy_s": 0.5304498595069163, "writer_terminated": true, "written": 10560}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.05360568962641761, "p95_s": 0.104267, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.007899924282855237, "p95_s": 0.018243, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3830, "mean_s": 0.27022388926536994, "p95_s": 0.31809578475076705, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 1 decision boundaries were missed.
Value: `{"attributed_boundaries": 0, "attribution": [{"clock": "recorded", "event_id": "2842ea7370884645b1f9fd8294f0bb68", "game": "cavebots", "missed": 1, "observation_id": "V889E03-20261204T215833Z_r01_cavebots:863", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "V889E03-20261204T215833Z_r01_cavebots:862"}], "count": 1, "phase_boundary_overlaps": {"unresolved": 1}}`
Evidence: `episodes/V889E03-20261204T215833Z_r01_cavebots/trace.jsonl` event `2842ea7370884645b1f9fd8294f0bb68` at `172.90320938295918s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: 7 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 7, "post_episode_parse_failures": 7}`
Evidence: `episodes/V889E03-20261204T215833Z_r01_blarglike/trace.jsonl` event `fdec2ab335eb469a9d3897d6c94ce808` at `300.5110614830046s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_blarglike/trace.jsonl` event `17eeaca84a30421e8116c3dbf49eacb4` at `300.5111072490108s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_off_line/trace.jsonl` event `692bbb819a61484284c38369ebfd950a` at `300.37210805900395s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_off_line/trace.jsonl` event `5d58ee3862e04151aa097d3fb7e3c036` at `300.3721786609967s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_off_line/trace.jsonl` event `fc6b2e8729154699a393456bbf09b2fc` at `300.37224784097634s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_off_line/trace.jsonl` event `1a3b323c8b9248ccb991c0edd4643020` at `300.3723512350116s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_off_line/trace.jsonl` event `2fd52ba6e8a746f0aa664aec2463c0c2` at `300.3724891140009s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "8b9b28c272a245499072d2d8f1d4915a"}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "bfccd1fab66c4c9b89035fe47caa5169"}, {"episode_id": "V889E03-20261204T215833Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "e31b661a7ab24d688c474b1681fe3d2c"}, {"episode_id": "V889E03-20261204T215833Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "e1dc4fd5b6744143b2947772c59fcaef"}, {"episode_id": "V889E03-20261204T215833Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "288a31f6ce95428287260dc982543b6f"}, {"episode_id": "V889E03-20261204T215833Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "5c712b7cf7a74a8cba02ea2d8e47ad89"}, {"episode_id": "V889E03-20261204T215833Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "1d057a1dd111425aacb99669574cad20"}, {"episode_id": "V889E03-20261204T215833Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "a1c8de08858b4cffa2ede1cb28277469"}, {"episode_id": "V889E03-20261204T215833Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "7c6b179d076445c994b4c40c483c66f6"}, {"episode_id": "V889E03-20261204T215833Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "cbae5914ff61410c977e9e872188cc11"}, {"episode_id": "V889E03-20261204T215833Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "0abdc50de0d74bc384f2d2fada204a65"}, {"episode_id": "V889E03-20261204T215833Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "e94723a9f9414013b3165b03f617d6a9"}, {"episode_id": "V889E03-20261204T215833Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "1b8bd6db245d4955ae7436825d9b64b8"}, {"episode_id": "V889E03-20261204T215833Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "103cbac50da74d5fbadecdf01458667c"}, {"episode_id": "V889E03-20261204T215833Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "d8d771a82c884efb934419163cc39bc6"}, {"episode_id": "V889E03-20261204T215833Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "719819ff567641138f0a4d5cb9f94d6f"}, {"episode_id": "V889E03-20261204T215833Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "0144d704187049fe8e783552e08f43bc"}, {"episode_id": "V889E03-20261204T215833Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ab7f165823574954bdf2efa96725c17d"}], "proposals": 106, "requests": 116, "responses": 116, "unmatched": 18}`
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `e09d2010d365464b8705ffe78d085274` at `300.7099441839964s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `dd548dee2da6410d9fc795e51eac7a9a` at `300.7099563970114s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_blarglike/trace.jsonl` event `b5f7f3a738644816b32466c170d8dd8a` at `300.51209284801735s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_blarglike/trace.jsonl` event `70946b67080e41a2af09b98d43f6e565` at `300.51211271603825s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_blarglike/trace.jsonl` event `e0bd65e9923c45c98e38ba48e50cf5cd` at `300.51215639704606s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_cavebots/trace.jsonl` event `77a0794a048e4d81abff63eef6dec105` at `301.6996308079688s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_cavebots/trace.jsonl` event `ea73b01e36da4245b1f07f94aba8ac60` at `301.6996414780151s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_off_line/trace.jsonl` event `97b5e947bc404aa69c51ee941fcafaca` at `300.37263658095617s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_off_line/trace.jsonl` event `7fd6c8c5b85644238deb42f9a07074d0` at `300.3726473819697s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_off_line/trace.jsonl` event `7f7a33626f1a42628e3d9d1123b839a4` at `300.3726571800071s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_off_line/trace.jsonl` event `4d31c028c16144169afc1a4e01f36605` at `300.3726892200066s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_off_line/trace.jsonl` event `44c670ec4ab24bb4ad7039547227663f` at `300.372721310996s`.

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
Value: `{"asteroid_capitalist": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "cavebots": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 567, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1496, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 611, "effective_actions": 567, "physical_inputs": 1510, "selected_decisions": 1496}, "blarglike": {"completed_actions": 676, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1482, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 676, "effective_actions": 676, "physical_inputs": 1352, "selected_decisions": 1482}, "cavebots": {"completed_actions": 432, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1492, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 503, "effective_actions": 432, "physical_inputs": 1279, "selected_decisions": 1492}, "off_line": {"completed_actions": 312, "completed_without_physical_dispatch": 2, "cpu_opportunities": 1468, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 310, "effective_actions": 312, "physical_inputs": 1425, "selected_decisions": 1468}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.48174230568596765, "execution_states": {"cancelled": 1847, "completed": 1987}, "terminal_executions": 3834}`
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `44f726996f6a49b688aa9677ca5abd0b` at `1.724837482033763s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `05f1eace3aee4d2ca0bab94e9faa393f` at `1.734137487015687s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `ecc6425fe5b14ae7834749a8e62cc656` at `2.122020438022446s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `cf51c0ced67a48faa3b5e9761cf8822a` at `2.1308039919822477s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `ba9f652ef3a0481f8d201460f50ec820` at `2.5071468660025857s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `5c5fffd31f2642da90b085637e68d13b` at `2.519757875998039s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `42c5cb1d6a4e4a9cb70fff14dad4c072` at `2.920097886992153s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `b62e58db008c40ac85dba16b88e2f9a7` at `2.9340828800341114s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `a883d71af261481ba642a01f29342280` at `3.318954718997702s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `e65d405a1e5e420c995cbc2b1d56c9a6` at `3.3302903110161424s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `fa23b86cc36540358e9f4ba4ad913539` at `3.707972083007917s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `583adc13704e42fb952ad75a3bfec937` at `3.71831457701046s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 113 of 113 eligible samples. 0 violated the rule.
Value: `{"eligible": 113, "verified": 113}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 26 of 26 eligible samples. 0 violated the rule.
Value: `{"eligible": 26, "verified": 26}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1459 of 1459 eligible samples. 0 violated the rule.
Value: `{"eligible": 1459, "verified": 1459}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 61}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 113, "games": {"asteroid_capitalist": {"count": 26, "median_s": 10.1340075, "p95_s": 13.850246}, "blarglike": {"count": 29, "median_s": 8.056245, "p95_s": 11.621524}, "cavebots": {"count": 28, "median_s": 7.44411, "p95_s": 11.826417}, "off_line": {"count": 30, "median_s": 5.7858555, "p95_s": 11.555056}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5595, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.201/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.5994, "observed_s": 299.5994}, "blarglike": {"fraction": 0.995328774813902, "lifecycle_s": 299.60020000000003, "observed_s": 298.20070000000004}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.6004, "observed_s": 299.6004}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.6004, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.401/299.600s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5994, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60020000000003, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6004, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859819946835853, "lifecycle_s": 299.6004, "observed_s": 295.4006, "program_success_warning": false}}`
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
Value: `{"episodes": {"V889E03-20261204T215833Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 26.006738403986674, "first_observation_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E03-20261204T215833Z_r01_blarglike": {"actionable_guidance_delay_s": 55.005418906977866, "first_observation_id": "V889E03-20261204T215833Z_r01_blarglike:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E03-20261204T215833Z_r01_cavebots": {"actionable_guidance_delay_s": 24.405291601025965, "first_observation_id": "V889E03-20261204T215833Z_r01_cavebots:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E03-20261204T215833Z_r01_off_line": {"actionable_guidance_delay_s": 28.801516653969884, "first_observation_id": "V889E03-20261204T215833Z_r01_off_line:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `21fc12a50e4a4f1faf4f29070b82c806` at `Nones`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_blarglike/trace.jsonl` event `fb96691345d04e76934fe8c574e599af` at `Nones`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_cavebots/trace.jsonl` event `254f253039f54483b8abea33d7bb7177` at `Nones`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_off_line/trace.jsonl` event `0a4b18a79e4d4a9fa12de8fa9718792f` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 5068, "association_rate": 0.0, "associations": [{"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "b4722498cbce454bb59ea5bd5cb7d4ef", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "57313a69320c45d4ad7561abbb20cb6a", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "814b8d30dd64423aa0d51b68706d51e1", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "e7bef309da104ff388cc44ce919dcb0d", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "0029a1f9435d4ce18eb54fec3ada3870", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "efda50e7f135498aa01a6f9ec4642162", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "e3ea73acc95a4cc8a12999a3a061eab3", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "fe8e21f2a301497eba2ca7a186d2cd8b", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "5be2d4b6893148e5a5d860c80b198cc7", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "c4c3e12f5cf546c0ac47b08ba559159b", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "5e86faf6fdab431aa34e018ef1936da3", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "0c94421959a54cf19630e12288c5889a", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "bdaa5721af334efab71838809f41fa85", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "939017d638fd49e980a8b110ed0fb326", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "2da74df86eb141048f4026d698c5e02e", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "d23c22a5a41e40e18e017f2a4d8b314f", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "9c1e2ff8d6704c9ba118f5349954ca7d", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "cd092ce735264650a639f6a0e7a584f4", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "40611642f6d54a8e9782f3c7d8727f23", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "4e54c3edb4f14ffdadf31a3700cd7ca7", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "300c840bb3d54917b13e6cb3a1128e96", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "4e244e0d00514c3a9a053e4b83b77527", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "bfc228ee220346d39fc8a384c9f7757f", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "83efa2b8110c413588eb94881b71ecab", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "ce5cd74447294ee3b3155fedc02dbbc1", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "83768622111541bda2d5516ac4d293c2", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "c7a2b6c102fd44ad911197c5f585dfb6", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "43d9a17641984153b741c8ed4f3401c4", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "209244e6452e43c8810c15c0f645ce6e", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "719b0c6d91ab4e3babb652a1ec726f6a", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "6465c34ab03d4b6691a0ad6eacf9b0ab", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}, {"episode_id": "V889E03-20261204T215833Z_r01_asteroid_capitalist", "guidance_event_id": "4d8d8467837f491e82e3421b4c50afd6", "guidance_request_id": "84c2300c433a4821b20ec711c4a8bac9", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `b4722498cbce454bb59ea5bd5cb7d4ef` at `26.201355108991265s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `57313a69320c45d4ad7561abbb20cb6a` at `26.401268720976077s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `814b8d30dd64423aa0d51b68706d51e1` at `26.60075668297941s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `e7bef309da104ff388cc44ce919dcb0d` at `26.800731930998154s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `0029a1f9435d4ce18eb54fec3ada3870` at `27.00084049999714s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `efda50e7f135498aa01a6f9ec4642162` at `27.200992700993083s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `e3ea73acc95a4cc8a12999a3a061eab3` at `27.40098016097909s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `fe8e21f2a301497eba2ca7a186d2cd8b` at `27.60056261101272s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `5be2d4b6893148e5a5d860c80b198cc7` at `27.800971404009033s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `c4c3e12f5cf546c0ac47b08ba559159b` at `28.001182214997243s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `5e86faf6fdab431aa34e018ef1936da3` at `28.200314798974432s`.
Evidence: `episodes/V889E03-20261204T215833Z_r01_asteroid_capitalist/trace.jsonl` event `0c94421959a54cf19630e12288c5889a` at `28.40045547799673s`.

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
Value: `{"context_reuses": 0, "events": 4626, "malformed": 0, "scene_transitions": 2, "trial_events": 4624}`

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


