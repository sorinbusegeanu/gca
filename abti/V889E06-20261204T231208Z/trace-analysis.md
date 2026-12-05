# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E06", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889E06-20261204T231208Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.07016952091335894, "errors": [], "expected_aggregate": 0.07016952091335894, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E05"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 47508, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 23258212, "dropped": 0, "dropped_essential": 0, "events": 12131, "flush_complete": true, "flush_duration_s": 6.144499639049172e-05, "instrumentation_overhead_s": 0.5535797688644379, "producer_overhead_s": 0.03495501721045002, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 225, "saturation": 0, "serialization_s": 0.3604822625638917, "total_instrumentation_overhead_s": 0.588534786074888, "trace_bytes": 23258212, "write_errors": 0, "writer_busy_s": 1.1689457474276423, "writer_terminated": true, "written": 12131}, {"bytes_written": 22707310, "dropped": 0, "dropped_essential": 0, "events": 12818, "flush_complete": true, "flush_duration_s": 5.6325981859117746e-05, "instrumentation_overhead_s": 0.5187318895477802, "producer_overhead_s": 0.03329112729988992, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 240, "saturation": 0, "serialization_s": 0.3538136999704875, "total_instrumentation_overhead_s": 0.5520230168476701, "trace_bytes": 22707310, "write_errors": 0, "writer_busy_s": 1.0659968385007232, "writer_terminated": true, "written": 12818}, {"bytes_written": 21736522, "dropped": 0, "dropped_essential": 0, "events": 11542, "flush_complete": true, "flush_duration_s": 6.440101424232125e-05, "instrumentation_overhead_s": 0.5254363338463008, "producer_overhead_s": 0.03182393970200792, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 178, "saturation": 0, "serialization_s": 0.3376555609283969, "total_instrumentation_overhead_s": 0.5572602735483088, "trace_bytes": 21736522, "write_errors": 0, "writer_busy_s": 1.0609621731564403, "writer_terminated": true, "written": 11542}, {"bytes_written": 19939068, "dropped": 0, "dropped_essential": 0, "events": 11013, "flush_complete": true, "flush_duration_s": 0.00014147598994895816, "instrumentation_overhead_s": 0.4047297614743002, "producer_overhead_s": 0.024199941952247173, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 289, "saturation": 0, "serialization_s": 0.2462052369955927, "total_instrumentation_overhead_s": 0.42892970342654735, "trace_bytes": 19939068, "write_errors": 0, "writer_busy_s": 0.5329862778889947, "writer_terminated": true, "written": 11013}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.05302498348899266, "p95_s": 0.106679, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.007488837558372248, "p95_s": 0.016913, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3879, "mean_s": 0.2688425472264002, "p95_s": 0.3186407811008394, "threshold_s": 2.0}`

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
Observed: 8 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 8, "post_episode_parse_failures": 8}`
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `bdaa572972fc4b8a80c0a153aca7f538` at `300.69531546800863s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_blarglike/trace.jsonl` event `e59cef0cb86544d580163e53624226a1` at `300.52859288902255s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_cavebots/trace.jsonl` event `55bac583b4884344a8a3efa1f599923a` at `301.63065530598396s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_off_line/trace.jsonl` event `27db58c0844e4db898684f2ca6772f19` at `300.36952104297234s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_off_line/trace.jsonl` event `4d7e1a5e55384e668a00b3595364aed7` at `300.36955997598125s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_off_line/trace.jsonl` event `1145ba42ead54793b7a49271832fd4f7` at `300.36985874699894s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_off_line/trace.jsonl` event `db18877f307a492b8fc86237e5fd15f5` at `300.3699999929522s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_off_line/trace.jsonl` event `3b0c24594e4448bc91089b68cbce8ec0` at `300.37010425899643s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "97e20301fae742a89ee3a56cf1c2cd9a"}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "1230ddf42b554510a4c5f9966ced8894"}, {"episode_id": "V889E06-20261204T231208Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "e0cbcb14934a4434930ff9a86245dc6e"}, {"episode_id": "V889E06-20261204T231208Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "74a6a7a2829844d09a3b20a2e9937f7c"}, {"episode_id": "V889E06-20261204T231208Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "0be533bcf9e84b379c5c28c2e9cb045e"}, {"episode_id": "V889E06-20261204T231208Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "960892e663634ad3afd6244b7bb86b6e"}, {"episode_id": "V889E06-20261204T231208Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "e3bf7c5cbbd741e19605949d19c7f8a9"}, {"episode_id": "V889E06-20261204T231208Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "8ba4a2a05ab44e94b1caa5a8d6b9cd80"}, {"episode_id": "V889E06-20261204T231208Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ba60fa3972804ea9b626a6cee0ac06c7"}, {"episode_id": "V889E06-20261204T231208Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "fba53a26f64647c4b4ca5ea2eb31ddae"}, {"episode_id": "V889E06-20261204T231208Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "8c2651d3b21b4bd7bf5aedc11c45cef5"}, {"episode_id": "V889E06-20261204T231208Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "4432e2d7d1294c5ea773f31250ceae98"}, {"episode_id": "V889E06-20261204T231208Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b0262d3ca9e6440585d7754c37631310"}, {"episode_id": "V889E06-20261204T231208Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "91d34444c928473b812d8907ce1d291f"}], "proposals": 106, "requests": 118, "responses": 118, "unmatched": 14}`
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `0834c552bca048318a976556d3b40d78` at `300.6961919500027s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `98a1919a88a64b268cdfd0cb762d948b` at `300.69620505400235s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_blarglike/trace.jsonl` event `9ebe076ecc5c42da9ad8bad73c78f383` at `300.529747314984s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_cavebots/trace.jsonl` event `b40885d5019a48fa820c8ac351444cc5` at `301.6313835529727s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_cavebots/trace.jsonl` event `dc3721a860194641838ceab7d1400504` at `301.63139472401235s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_off_line/trace.jsonl` event `bf1a3ecc11e04074950653c31ac03320` at `300.3702889760025s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_off_line/trace.jsonl` event `59475142d7c24b78b0cc76fc38a853e3` at `300.37030051695183s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_off_line/trace.jsonl` event `6754be2e30aa4203833d38fea495ad42` at `300.3703509619809s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_off_line/trace.jsonl` event `d05a0c144a3a46f0a3027c985fe5f04a` at `300.3704006850021s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_off_line/trace.jsonl` event `7d0fd9a16492414fb2541ff3d4279df4` at `300.37046154995915s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_off_line/trace.jsonl` event `21ea901106884089a679d01ac5dab589` at `300.3704899830045s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_off_line/trace.jsonl` event `27fe505f31264ba78f88300efd821b57` at `300.37051921797683s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 556, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1494, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 600, "effective_actions": 556, "physical_inputs": 1404, "selected_decisions": 1494}, "blarglike": {"completed_actions": 670, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1479, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 671, "effective_actions": 670, "physical_inputs": 1343, "selected_decisions": 1479}, "cavebots": {"completed_actions": 413, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1492, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 532, "effective_actions": 413, "physical_inputs": 1275, "selected_decisions": 1492}, "off_line": {"completed_actions": 327, "completed_without_physical_dispatch": 8, "cpu_opportunities": 1464, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 319, "effective_actions": 327, "physical_inputs": 1479, "selected_decisions": 1464}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.4942114741445845, "execution_states": {"cancelled": 1921, "completed": 1966}, "terminal_executions": 3887}`
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `e2882fe91ae742cdb5bcf6ed6aedfc47` at `2.0932960599893704s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `d67d36526dc24514bfaf5c144a0fbaa0` at `2.102839072991628s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `afa06041671543aeaece3ea4d017ac9f` at `2.480701925000176s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `37ed93ecb4514758919b14add7c1da2e` at `2.490584631974343s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `e288ad3f93b440d596da6b256e2e93b5` at `2.898246011987794s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `f9903750e5c14b5c99b4508ed76d0b61` at `2.9107822779915296s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `b0c1fa6c7f0a4d2092553af3c1f9f9ab` at `3.292618663981557s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `dc32c0225e9d4327a2f5423e2615e248` at `3.3068624999723397s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `2c702e17a9324b1087d7dbbb19cfeb76` at `3.6898068379960023s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `f3818a55604544539e244422a743aea0` at `3.700161045999266s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `a8fed9d0c666470b8e20c3e7a56b8025` at `4.094739580003079s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `3ac531ad790049f8b23e9a5ad52483fe` at `4.106017444981262s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 123 of 123 eligible samples. 0 violated the rule.
Value: `{"eligible": 123, "verified": 123}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 33 of 33 eligible samples. 0 violated the rule.
Value: `{"eligible": 33, "verified": 33}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1439 of 1439 eligible samples. 0 violated the rule.
Value: `{"eligible": 1439, "verified": 1439}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 52}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 114, "games": {"asteroid_capitalist": {"count": 28, "median_s": 7.7664325000000005, "p95_s": 12.34641}, "blarglike": {"count": 29, "median_s": 6.490907, "p95_s": 11.914278}, "cavebots": {"count": 27, "median_s": 7.778247, "p95_s": 12.969921}, "off_line": {"count": 30, "median_s": 5.387824, "p95_s": 11.030328}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5596, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.602/299.602s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.201/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6017, "observed_s": 299.6017}, "blarglike": {"fraction": 0.9953284394764887, "lifecycle_s": 299.60010000000005, "observed_s": 298.20050000000003}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.60010000000005, "observed_s": 299.60010000000005}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.601, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.400/299.601s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6017, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60010000000005, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60010000000005, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859793525388767, "lifecycle_s": 299.601, "observed_s": 295.4004, "program_success_warning": false}}`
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
Value: `{"episodes": {"V889E06-20261204T231208Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 24.804711383010726, "first_observation_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E06-20261204T231208Z_r01_blarglike": {"actionable_guidance_delay_s": 32.60504306002986, "first_observation_id": "V889E06-20261204T231208Z_r01_blarglike:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E06-20261204T231208Z_r01_cavebots": {"actionable_guidance_delay_s": 25.006407890003175, "first_observation_id": "V889E06-20261204T231208Z_r01_cavebots:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E06-20261204T231208Z_r01_off_line": {"actionable_guidance_delay_s": 18.40231233095983, "first_observation_id": "V889E06-20261204T231208Z_r01_off_line:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `ca3f0e533e3548469f433b5d3857e47e` at `Nones`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_blarglike/trace.jsonl` event `8ad18a5a660a432cad2fc4658f2adcf7` at `Nones`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_cavebots/trace.jsonl` event `4e7235c4d42948828d624f0f1a4156dc` at `Nones`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_off_line/trace.jsonl` event `4f88b844327d49f0bc59907c6e61c255` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 5264, "association_rate": 0.0, "associations": [{"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "a3a51bb3403b4a5093ea948008372ace", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "4090bce6195c4a9fa2f0189713bed9d2", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "424ade5d9f7343abbe1dc785110db315", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "e4e4bda5d6484c1181664ac7ea4ef238", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "99f291b8d6e748d8aef2fdf3968488e0", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "316df5b079fc4ccdacec9abda8731390", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "9de05556c42e4ee7a0d1095bbe991a02", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "14773446799843d4995317712e71f2a0", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "4f31697cbf404004b5521a1f4549f7d9", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "67151afcd965409fba019a68bc2794a3", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "17f60808120c467bba3aa58c252cd5b1", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "482b4ff25c074f3fbbaee92c1b0bb0a8", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "a6f789d6ec754090941dc53886406242", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "0540c22fcfb94081a9e78df2a42a7367", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "34bbaaad2fcf441db4a79bab437dc48b", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "db4f8b29602a4c71b0fcc301aa7a1bba", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "b7bc87e99c6a437d992f029cebbc8eb0", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "dc1df857b8fb48e1aaa29f73eb91ddcc", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "e6f876fb519347e2828b71f5d65804cc", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "49b18d17a51342ad8d1f36d3274f7f5c", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "f0f638262b99452d9eddbb7a3c418697", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "6a0d0bf729f54212bfd4859773fd3efb", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "b998bb2a3e034e8393fcd81eaee8a7b9", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "d50bbad91a124af6be4670c1d9630448", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "15f2eb88eba848c8b3a6ddd4950bc2e9", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "867b85d0ec4a435cb81338dd21caacba", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "f330bcae69b74f599c3535fccb952435", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "11f8047600e3437b8f376304950b96a1", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "62e7942d56c0451d8e53bfd6a55b4f8c", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "be9dcbec57b5453fbff8617ab2753018", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "78bce8b42b5b42228c8d1927995255b5", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}, {"episode_id": "V889E06-20261204T231208Z_r01_asteroid_capitalist", "guidance_event_id": "10d616d4cfc74e9eae3fbad1718c97b7", "guidance_request_id": "c252cb8a3618433fa14d13c15fe9d505", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `a3a51bb3403b4a5093ea948008372ace` at `25.00090701202862s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `4090bce6195c4a9fa2f0189713bed9d2` at `25.202231089002453s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `424ade5d9f7343abbe1dc785110db315` at `25.4113754730206s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `e4e4bda5d6484c1181664ac7ea4ef238` at `25.601133871998172s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `99f291b8d6e748d8aef2fdf3968488e0` at `25.812355098023545s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `316df5b079fc4ccdacec9abda8731390` at `26.00106457801303s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `9de05556c42e4ee7a0d1095bbe991a02` at `26.202383138996083s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `14773446799843d4995317712e71f2a0` at `26.40129261603579s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `4f31697cbf404004b5521a1f4549f7d9` at `26.601228382030968s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `67151afcd965409fba019a68bc2794a3` at `26.80070550099481s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `17f60808120c467bba3aa58c252cd5b1` at `27.00103005504934s`.
Evidence: `episodes/V889E06-20261204T231208Z_r01_asteroid_capitalist/trace.jsonl` event `482b4ff25c074f3fbbaee92c1b0bb0a8` at `27.201063538028393s`.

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
Value: `{"context_reuses": 610, "events": 5279, "malformed": 0, "scene_transitions": 3, "trial_events": 4666}`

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


