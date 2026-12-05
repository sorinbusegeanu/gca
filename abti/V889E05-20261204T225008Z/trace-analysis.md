# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E05", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889E05-20261204T225008Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.06935457124057476, "errors": [], "expected_aggregate": 0.06935457124057476, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E04"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 48197, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 23843298, "dropped": 0, "dropped_essential": 0, "events": 12509, "flush_complete": true, "flush_duration_s": 7.312698289752007e-05, "instrumentation_overhead_s": 0.5590721955522895, "producer_overhead_s": 0.0366549463942647, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 190, "saturation": 0, "serialization_s": 0.3690066962153651, "total_instrumentation_overhead_s": 0.5957271419465542, "trace_bytes": 23843298, "write_errors": 0, "writer_busy_s": 1.2996271748561412, "writer_terminated": true, "written": 12509}, {"bytes_written": 23000682, "dropped": 0, "dropped_essential": 0, "events": 12981, "flush_complete": true, "flush_duration_s": 6.71859597787261e-05, "instrumentation_overhead_s": 0.52393234038027, "producer_overhead_s": 0.03404517110902816, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 318, "saturation": 0, "serialization_s": 0.36001680593471974, "total_instrumentation_overhead_s": 0.5579775114892982, "trace_bytes": 23000682, "write_errors": 0, "writer_busy_s": 1.148619370884262, "writer_terminated": true, "written": 12981}, {"bytes_written": 21887899, "dropped": 0, "dropped_essential": 0, "events": 11801, "flush_complete": true, "flush_duration_s": 7.32269836589694e-05, "instrumentation_overhead_s": 0.5368551766732708, "producer_overhead_s": 0.032790777913760394, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 247, "saturation": 0, "serialization_s": 0.3716382287093438, "total_instrumentation_overhead_s": 0.5696459545870312, "trace_bytes": 21887899, "write_errors": 0, "writer_busy_s": 1.104489125078544, "writer_terminated": true, "written": 11801}, {"bytes_written": 19885253, "dropped": 0, "dropped_essential": 0, "events": 10902, "flush_complete": true, "flush_duration_s": 5.682598566636443e-05, "instrumentation_overhead_s": 0.41446550033288077, "producer_overhead_s": 0.02461162774125114, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 205, "saturation": 0, "serialization_s": 0.2439990610582754, "total_instrumentation_overhead_s": 0.4390771280741319, "trace_bytes": 19885253, "write_errors": 0, "writer_busy_s": 0.5500403320183977, "writer_terminated": true, "written": 10902}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5995, "mean_s": 0.0575658245204337, "p95_s": 0.104592, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5995, "mean_s": 0.007526396163469558, "p95_s": 0.016843, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4131, "mean_s": 0.2706705539357135, "p95_s": 0.31871657219016925, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 1 decision boundaries were missed.
Value: `{"attributed_boundaries": 1, "attribution": [{"clock": "recorded", "event_id": "9b0e52ffe0684b3096d3ce440e805d5c", "game": "cavebots", "missed": 1, "observation_id": "V889E05-20261204T225008Z_r01_cavebots:822", "phase_overlap": {"cpu": 1}, "previous_observation_id": "V889E05-20261204T225008Z_r01_cavebots:821"}], "count": 1, "phase_boundary_overlaps": {"cpu": 1}}`
Evidence: `episodes/V889E05-20261204T225008Z_r01_cavebots/trace.jsonl` event `9b0e52ffe0684b3096d3ce440e805d5c` at `164.80115210503573s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: 12 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 12, "post_episode_parse_failures": 12}`
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `406b512aad8e48ed901899728a1c42a6` at `300.76766029396094s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `ae1d9674f22840c9bd150b99a74127fa` at `300.76792939094594s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_blarglike/trace.jsonl` event `ce9ec41cf928496ebe060230e62591ad` at `300.5228804409853s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_cavebots/trace.jsonl` event `bf35163d14964f5aba6182f74f6aa6c4` at `301.66130850702757s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `32dad3dde7f046f9a17c0d356f3e478e` at `300.36030567699345s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `0312c2ec8aac4e22a7afee8416406a9a` at `300.3606224779505s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `3d2868aff7354208bd7dd7a06dedbcb6` at `300.36072575097205s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `b2ed3d1a41764368b0bb9f7cb213626e` at `300.36079542100197s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `94b4bc63e4954bc2ab3b2368357ecc79` at `300.3608656319557s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `e9769f0ac2b74d8290ef6c58cc255c3a` at `300.3609354219516s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `49937239f7fa40609d59bcfe3bc4b57a` at `300.36100167495897s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `7526a26c7b244f6c917f11192fd7cd2b` at `300.3612058459548s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "b7390a114cda4d18838b31cd2af5e0bd"}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "696db3d09ca349219e46399c60824a88"}, {"episode_id": "V889E05-20261204T225008Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "1fec744fe7744029b50b6774638d7acc"}, {"episode_id": "V889E05-20261204T225008Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "ebf4c3885a8d4872aa0e49306d401375"}, {"episode_id": "V889E05-20261204T225008Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "a52355b5a88e4e03bc620b6f9d1bcb4c"}, {"episode_id": "V889E05-20261204T225008Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "83f78d1d1e4f4ac69c0f5855bf72d94b"}, {"episode_id": "V889E05-20261204T225008Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "c827f77b54ff4db5a3ffb2156a20ede8"}, {"episode_id": "V889E05-20261204T225008Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "cf4cd7b3ef5a4fb4afb4f620dfef422c"}, {"episode_id": "V889E05-20261204T225008Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ef74eb56086d4114b795dc5655e2d555"}, {"episode_id": "V889E05-20261204T225008Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "5e01371e3dce4c49834ed82271b67854"}, {"episode_id": "V889E05-20261204T225008Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "06e6527a17e844f4a221aaa9c9adbfac"}, {"episode_id": "V889E05-20261204T225008Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "8355618460ca49b2a40358a131b4832a"}], "proposals": 101, "requests": 117, "responses": 117, "unmatched": 12}`
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `91ae8ebc608a4e78994cb1fb42068fcc` at `300.7681847909698s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `5e2351caf8fb44b98313d062b2cc74e1` at `300.768197575002s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_blarglike/trace.jsonl` event `7f2403f61eba480699138da56257e8d9` at `300.52395827899454s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_cavebots/trace.jsonl` event `dc912fd360ef4182a9b9a75d96f32861` at `301.6620164689957s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_cavebots/trace.jsonl` event `c0b2606bdce544fb8ad571879beee9dd` at `301.66202811099356s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `a0f864dc765b481cb28cea4e1b07e370` at `300.3613532210002s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `d34f14d7ec22441a85951d0713bb72c5` at `300.36182095395634s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `835b9b211a3c40b798d53a9f81de5d34` at `300.3618507999927s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `b6697d97144a44e1b155c3038fa48ca4` at `300.36190176499076s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `78eca0ad08ab49d0bf962a69dde9b98a` at `300.36204201699s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `13e58797732f4f70b29453aa091d49ea` at `300.3620707200025s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `ca0e5665940f462695b2eee5b5ec0544` at `300.3621289290022s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 614, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 684, "effective_actions": 614, "physical_inputs": 1460, "selected_decisions": 1495}, "blarglike": {"completed_actions": 698, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1468, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 700, "effective_actions": 698, "physical_inputs": 1402, "selected_decisions": 1468}, "cavebots": {"completed_actions": 428, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1493, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 548, "effective_actions": 428, "physical_inputs": 1223, "selected_decisions": 1493}, "off_line": {"completed_actions": 323, "completed_without_physical_dispatch": 4, "cpu_opportunities": 1465, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 319, "effective_actions": 323, "physical_inputs": 1448, "selected_decisions": 1465}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5018111567254286, "execution_states": {"cancelled": 2078, "completed": 2063}, "terminal_executions": 4141}`
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `3ccfdd1d7a624d6f86e0cfc3ccc03789` at `2.163387637003325s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `8e689fdba9c0484ea3ec4970e3c8aae5` at `2.1738556499476545s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `42b6750992e742fea14a736ce561b5b5` at `2.5597016949905083s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `25f403bf97e14b40af779fdc0967ca8e` at `2.5681810509995557s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `7de5bf646cf54d8fb93dd7877fe15919` at `2.961138984945137s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `dccfdc7d3078433593b5fcb00cbb3b3c` at `2.9707943469984457s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `f519e37e1d4a49fa86f74ec3faad206f` at `3.350262872991152s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `8bb1e2c1c5a54f20b160b9ece67fc6ef` at `3.3626605619792826s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `56f7e09504d24ad6bdf73eb24e87018c` at `3.7423094589612447s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `a0c596f98ceb432c9b5648e2cc473d13` at `3.754918234946672s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `3b38728b49c44108bd58ea6c00dc2b20` at `4.142236989981029s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `d98b5597a67f43e3aaa0e0986091dc9c` at `4.152385260968003s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5995 of 5995 eligible samples. 0 violated the rule.
Value: `{"eligible": 5995, "verified": 5995}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 133 of 133 eligible samples. 0 violated the rule.
Value: `{"eligible": 133, "verified": 133}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 44 of 44 eligible samples. 0 violated the rule.
Value: `{"eligible": 44, "verified": 44}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1595 of 1595 eligible samples. 0 violated the rule.
Value: `{"eligible": 1595, "verified": 1595}`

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
Value: `{"deadline_comparisons": 113, "games": {"asteroid_capitalist": {"count": 28, "median_s": 7.545089, "p95_s": 13.37634}, "blarglike": {"count": 28, "median_s": 7.602906, "p95_s": 12.882049}, "cavebots": {"count": 27, "median_s": 8.734842, "p95_s": 13.371653}, "off_line": {"count": 30, "median_s": 6.0479715, "p95_s": 9.70435}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5595, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.5992, "observed_s": 299.5992}, "blarglike": {"fraction": 0.9953274381417095, "lifecycle_s": 299.6001, "observed_s": 298.2002}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.5986, "observed_s": 299.5986}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.59939999999995, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.400/299.599s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5992, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6001, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5986, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859829492315405, "lifecycle_s": 299.59939999999995, "observed_s": 295.39989999999995, "program_success_warning": false}}`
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
Value: `{"episodes": {"V889E05-20261204T225008Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 29.807851543009747, "first_observation_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E05-20261204T225008Z_r01_blarglike": {"actionable_guidance_delay_s": 29.405552294978406, "first_observation_id": "V889E05-20261204T225008Z_r01_blarglike:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E05-20261204T225008Z_r01_cavebots": {"actionable_guidance_delay_s": 24.40272749698488, "first_observation_id": "V889E05-20261204T225008Z_r01_cavebots:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889E05-20261204T225008Z_r01_off_line": {"actionable_guidance_delay_s": 9.201276120031253, "first_observation_id": "V889E05-20261204T225008Z_r01_off_line:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `baaf30d76dcf4fd99eb696451b3e75d2` at `Nones`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_blarglike/trace.jsonl` event `e70afb4348b74592a29b27b5dcdbac4f` at `Nones`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_cavebots/trace.jsonl` event `cf37664c450e4e65af89cb406745cbbd` at `Nones`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_off_line/trace.jsonl` event `ec7305f9e1ac423b9a5c1b1bf2fbf892` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 5451, "association_rate": 0.0, "associations": [{"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "ee3b3190986c4b2b93abeea11344543a", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "e0752b1240ce4ec38a84bb49b30e8dab", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "dd8dc026386e4433ae8f4599364b5407", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "3b9cbea6fa1d487191fcd1ccab51e057", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "a3933b8dce17448883901db6fd6dcb64", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "d6e526d288f94897882c013eedef126c", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "9726251ddb634df8a4dda6c2221b69fd", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "b2d379102ec34ca7b3262afbfa28492b", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "101d0b74efe442e3ae5aeb1386cde02c", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "73a97d903e9447c1914ed5b2482d97f3", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "59f9e9ff90fd4f2bb1829c2f97c93bf4", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "d7b54ef6b18d4e7ba9d73e66270072f4", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "7758fc88b165405f8516a0b13411a9fe", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "81de2d7e84b246109ba4ff1ecc1a1f56", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "7565a6a97ac8473092e1d115c91ccdd5", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "7cc3bed93d6d472397a987e68e0cd20a", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "3581f1644c92467ab2c8b0fa1def7039", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "b5484d89820d4c8b9c16cdd7adf1b0b3", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "d5a7db4caf984979a262769a1cddfff3", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "918184f3f0ec41389ce524927904c7db", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "ba483b3e271c4dc2a16bb299d73b3a6d", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "b179872d5bcb49b5965b4b9bbef748d5", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "18309417235f4a7cb287ad202b5774c0", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "da84190f57d6425b95d1ed44d72ef4f1", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "534d569b56204d7298e14601ba96e2d2", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "402be6ca5cff478faaf575f2594b8991", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "518fdbfa3ccd465087ce1ff2d2dc6fe1", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "89832d08591e4c7cb5384baedc2702d8", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "fac7d6c7f14b4d61b078dea3895f8111", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "4da4cd6fc8b94d29922c48994ca38437", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "e32c6c64c1c14ecf9684edfe46fce0f6", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}, {"episode_id": "V889E05-20261204T225008Z_r01_asteroid_capitalist", "guidance_event_id": "8c28cf03a79246de98e320813d168759", "guidance_request_id": "535d18fdc91848ee8ea50f553322490e", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `ee3b3190986c4b2b93abeea11344543a` at `30.000773080973886s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `e0752b1240ce4ec38a84bb49b30e8dab` at `30.2012042630231s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `dd8dc026386e4433ae8f4599364b5407` at `30.40055708301952s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `3b9cbea6fa1d487191fcd1ccab51e057` at `30.60119408299215s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `a3933b8dce17448883901db6fd6dcb64` at `30.801358741999138s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `d6e526d288f94897882c013eedef126c` at `31.0006640930078s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `9726251ddb634df8a4dda6c2221b69fd` at `31.201210931991227s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `b2d379102ec34ca7b3262afbfa28492b` at `31.422397444024682s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `101d0b74efe442e3ae5aeb1386cde02c` at `31.601227550010663s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `73a97d903e9447c1914ed5b2482d97f3` at `31.818731113977265s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `59f9e9ff90fd4f2bb1829c2f97c93bf4` at `32.00042061600834s`.
Evidence: `episodes/V889E05-20261204T225008Z_r01_asteroid_capitalist/trace.jsonl` event `d7b54ef6b18d4e7ba9d73e66270072f4` at `32.21744513697922s`.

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
Value: `{"context_reuses": 608, "events": 5437, "malformed": 0, "scene_transitions": 1, "trial_events": 4828}`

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


