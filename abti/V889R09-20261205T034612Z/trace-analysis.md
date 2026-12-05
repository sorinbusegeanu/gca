# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E09", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889R09-20261205T034612Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.06780163276616503, "errors": [], "expected_aggregate": 0.06780163276616503, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E08"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 46711, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 22440380, "dropped": 0, "dropped_essential": 0, "events": 11719, "flush_complete": true, "flush_duration_s": 5.617598071694374e-05, "instrumentation_overhead_s": 0.53655393718509, "producer_overhead_s": 0.035870575171429664, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 102, "saturation": 0, "serialization_s": 0.3571393813472241, "total_instrumentation_overhead_s": 0.5724245123565197, "trace_bytes": 22440380, "write_errors": 0, "writer_busy_s": 1.0671722617698833, "writer_terminated": true, "written": 11719}, {"bytes_written": 21368055, "dropped": 0, "dropped_essential": 0, "events": 11718, "flush_complete": true, "flush_duration_s": 5.864101694896817e-05, "instrumentation_overhead_s": 0.47948708466719836, "producer_overhead_s": 0.03298812051070854, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 81, "saturation": 0, "serialization_s": 0.3328998251236044, "total_instrumentation_overhead_s": 0.5124752051779069, "trace_bytes": 21368055, "write_errors": 0, "writer_busy_s": 0.8521835011779331, "writer_terminated": true, "written": 11718}, {"bytes_written": 21613374, "dropped": 0, "dropped_essential": 0, "events": 11102, "flush_complete": true, "flush_duration_s": 4.754896508529782e-05, "instrumentation_overhead_s": 0.521435656293761, "producer_overhead_s": 0.03258650138741359, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 162, "saturation": 0, "serialization_s": 0.35690566670382395, "total_instrumentation_overhead_s": 0.5540221576811746, "trace_bytes": 21613374, "write_errors": 0, "writer_busy_s": 1.0029541428666562, "writer_terminated": true, "written": 11102}, {"bytes_written": 25549278, "dropped": 0, "dropped_essential": 0, "events": 12168, "flush_complete": true, "flush_duration_s": 4.810001701116562e-05, "instrumentation_overhead_s": 0.4849444132996723, "producer_overhead_s": 0.024662536045070738, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 190, "saturation": 0, "serialization_s": 0.27067695575533435, "total_instrumentation_overhead_s": 0.509606949344743, "trace_bytes": 25549278, "write_errors": 0, "writer_busy_s": 0.5601054831058718, "writer_terminated": true, "written": 12168}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.05653873248832555, "p95_s": 0.105677, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.007567837391594397, "p95_s": 0.016596, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3898, "mean_s": 0.2699479189607571, "p95_s": 0.31838020303985104, "threshold_s": 2.0}`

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
Observed: 4 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 4, "post_episode_parse_failures": 4}`
Evidence: `episodes/V889R09-20261205T034612Z_r01_off_line/trace.jsonl` event `608c9ba60f174a859b700542626438d2` at `300.376863204001s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_off_line/trace.jsonl` event `6f60f818b3a845dbbfbec84589818f04` at `300.3769237870001s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_off_line/trace.jsonl` event `3d499b01ace84d39a6922d0a75c85441` at `300.3777761000092s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_off_line/trace.jsonl` event `eae7b4cbacc041429aa5960c7f1f4b0a` at `300.3778530849959s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "5b7ece6b23634de19f5930fa65f4a107"}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "f9925e7c2bc9453e9f4c9cff9968b6d2"}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "ce7979ba974c44859164693c41f3d479"}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "2d77f0e1c2544ffb8614e8b61b02803b"}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "f07959c13aa440d8aa50eb48af012d24"}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "5eca1d6927b64187a8005ba42c12f7bd"}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "1fcc64f2f9864a61a7d5305c9245688b"}, {"episode_id": "V889R09-20261205T034612Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "2a46d9bc502140cca299aed7f1826b48"}, {"episode_id": "V889R09-20261205T034612Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "d40e93d1aa87433d97777df5242e6479"}, {"episode_id": "V889R09-20261205T034612Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "7f99073c7ac54e06b66ea385fd2be8c9"}, {"episode_id": "V889R09-20261205T034612Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "8cda702373b34a59a18aa09dbd95c71f"}, {"episode_id": "V889R09-20261205T034612Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "04fdce5ddc9e4f90b6177fca9b77f2f8"}, {"episode_id": "V889R09-20261205T034612Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "7f7dae736e4c4866a56b112b2632f9e7"}, {"episode_id": "V889R09-20261205T034612Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "e39fb15e189b4fefa42632408d57c5c1"}, {"episode_id": "V889R09-20261205T034612Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "f3d00f3363804d53baab8d382fee08bf"}, {"episode_id": "V889R09-20261205T034612Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "a3c9e234bd0e4160b107c3ccc0d09084"}, {"episode_id": "V889R09-20261205T034612Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "43da4977fd064924952c628132105e76"}, {"episode_id": "V889R09-20261205T034612Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "35a5f9b1325641d9a4675b2b35aa56ad"}, {"episode_id": "V889R09-20261205T034612Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "1ddd8cfd958e4111bda0335e7e54de0b"}, {"episode_id": "V889R09-20261205T034612Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "d95ce5d39b5d474ab3f070a58ff5190f"}, {"episode_id": "V889R09-20261205T034612Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "8743ac186159478583610eb830c45270"}, {"episode_id": "V889R09-20261205T034612Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "c23c2b6699c64908ad3d731a0ee6df4d"}, {"episode_id": "V889R09-20261205T034612Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "fe382a7142364f11903078cdaf407cb7"}, {"episode_id": "V889R09-20261205T034612Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ac9a2ad38e614dad9327c149be57aabd"}, {"episode_id": "V889R09-20261205T034612Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "6a1b97b7d1b54ff9813a2d5e11322002"}, {"episode_id": "V889R09-20261205T034612Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "3dba2bc8640e4c51a5980b1a12e0b723"}, {"episode_id": "V889R09-20261205T034612Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "150c4cd24a9941178205c7614357c165"}, {"episode_id": "V889R09-20261205T034612Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "e16f6e025ac24ef3a726bb66d4170e3a"}, {"episode_id": "V889R09-20261205T034612Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b2e9ba0c766747dfa6db52c842dca8f3"}, {"episode_id": "V889R09-20261205T034612Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "d9bfd0491082436cbd75b37dfa9792c9"}, {"episode_id": "V889R09-20261205T034612Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "3c0496fb39e54f10a481cc1826444241"}, {"episode_id": "V889R09-20261205T034612Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "d1035fcee8cc48efb5daa5b7ba86233a"}, {"episode_id": "V889R09-20261205T034612Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "51e6c5ba37e74ab0a38c227a01aa1ce7"}, {"episode_id": "V889R09-20261205T034612Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "c7906021754c4b5e931618ae0e0caff2"}], "proposals": 75, "requests": 83, "responses": 83, "unmatched": 34}`
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `2d05fdfce28d4033b47fdf8c8a7c1460` at `300.7536680569756s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `925ce03303a241bca6a1c507307f0da9` at `300.75374910997925s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `ee2ee090f5fb4f32a5278ad318d8ddb0` at `300.7538010770222s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `aa4d99b1a1bf4ca7bf29fdd5155f80fa` at `300.75386827398324s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `31bc47bc9d094a6a8b1d2e55ca6b6487` at `300.7539298199699s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `178e1dca2c5342bb95c54d7154aa7b77` at `300.7539905339945s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `074a6afffe22497c8b0577ec6c292f7a` at `300.7540592930163s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_blarglike/trace.jsonl` event `299d4b632e394fcc8d01a6d6f71b81e8` at `300.5166295209783s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_blarglike/trace.jsonl` event `9cac1fe688074cce9f4fb287f58a2771` at `300.5166695759981s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_blarglike/trace.jsonl` event `a98fd5d7f1a64a50ac320e5b1dfa1b43` at `300.5167162839789s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_blarglike/trace.jsonl` event `a34f0366cd6649498399d7ec9b7cc674` at `300.5167274149717s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_blarglike/trace.jsonl` event `2384de7e870a4188aa20c79885b12f7a` at `300.5167746639927s`.

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 20.4, "end_s": 100.4005, "first_observation_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist:399", "game_id": "asteroid_capitalist", "last_observation_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist:500", "lifecycle_owned": false, "preceding_execution_id": "e0263c3acfa0411da65eb5ff552de277:bb35d4bc", "start_s": 80.0009}, {"duration_s": 23.8, "end_s": 196.4008, "first_observation_id": "V889R09-20261205T034612Z_r01_blarglike:862", "game_id": "blarglike", "last_observation_id": "V889R09-20261205T034612Z_r01_blarglike:980", "lifecycle_owned": false, "preceding_execution_id": "5cad976d20ee4472a7295496620f8e08:21c606d1", "start_s": 172.6004}]`
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `a9ba15a67cff483daca61dcb9789266b` at `80.0009s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_blarglike/trace.jsonl` event `a2a8168ac6c84c9aaa269b75746ef0d0` at `172.6004s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 551, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 599, "effective_actions": 551, "physical_inputs": 1157, "selected_decisions": 1495}, "blarglike": {"completed_actions": 596, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1493, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 597, "effective_actions": 596, "physical_inputs": 1195, "selected_decisions": 1493}, "cavebots": {"completed_actions": 374, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1493, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 493, "effective_actions": 374, "physical_inputs": 1311, "selected_decisions": 1493}, "off_line": {"completed_actions": 310, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1474, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 310, "effective_actions": 310, "physical_inputs": 1448, "selected_decisions": 1474}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5305128205128206, "execution_states": {"cancelled": 2069, "completed": 1831}, "terminal_executions": 3900}`
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `eca65f3251c94527a02f2c5a9eb467cc` at `2.1438010510173626s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `ef0793a5e0db4e979c85a9524f6c5608` at `2.1536241020075977s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `065baf81e49843799e11e6dbbbbe7501` at `2.5326126720174216s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `f632f39d6830410ab6fa476f0d1a0fb1` at `2.5415099620004185s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `470f30e961f04387a4bbeb82d3b3ef71` at `2.9338156770099886s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `9f68952ce2804ebe9dec231c0dc64d8d` at `2.9443998800124973s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `e9ed0b591e9742ebab6b3751bb4cdbe0` at `3.345437854004558s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `f7e9ffee88494d0e9a6ae7c9852bece4` at `3.3578358099912293s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `beca23f9e4c04996966c75235deefaf7` at `3.733105501974933s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `353dbe4d4e2542699e9bff3155b14673` at `3.746688256971538s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `c7cf49e309624bc2a61b2a5c4d2a9d25` at `4.1323938929708675s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `e69d8e1f45db4ebca0c07c07447088e2` at `4.145871490007266s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 50 of 50 eligible samples. 0 violated the rule.
Value: `{"eligible": 50, "verified": 50}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 12 of 12 eligible samples. 0 violated the rule.
Value: `{"eligible": 12, "verified": 12}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1318 of 1318 eligible samples. 0 violated the rule.
Value: `{"eligible": 1318, "verified": 1318}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 30}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 79, "games": {"asteroid_capitalist": {"count": 23, "median_s": 8.569111, "p95_s": 21.633258}, "blarglike": {"count": 11, "median_s": 34.744778, "p95_s": 42.706311}, "cavebots": {"count": 21, "median_s": 10.701053, "p95_s": 20.612072}, "off_line": {"count": 24, "median_s": 5.709825, "p95_s": 24.892626}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 4393, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889R09-20261205T034612Z_r01_asteroid_capitalist": 22.732318649010267, "V889R09-20261205T034612Z_r01_blarglike": 53.5079652100103, "V889R09-20261205T034612Z_r01_cavebots": 18.599033361009788, "V889R09-20261205T034612Z_r01_off_line": 27.17347606102703}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.801/299.601s=0.997 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.5999, "observed_s": 299.5999}, "blarglike": {"fraction": 0.997329778378281, "lifecycle_s": 299.60060000000004, "observed_s": 298.80060000000003}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.6008, "observed_s": 299.6008}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.60040000000004, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.401/299.600s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5999, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60060000000004, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6008, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859816609056596, "lifecycle_s": 299.60040000000004, "observed_s": 295.4005, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889R09-20261205T034612Z_r01_asteroid_capitalist": 22.732318649010267, "V889R09-20261205T034612Z_r01_blarglike": 53.5079652100103, "V889R09-20261205T034612Z_r01_cavebots": 18.599033361009788, "V889R09-20261205T034612Z_r01_off_line": 27.17347606102703}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889R09-20261205T034612Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 21.80120700102998, "first_observation_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.015197533997707069, "provisional_before_first_decision": true, "validated_objective_delay_s": 21.80095251201419}, "V889R09-20261205T034612Z_r01_blarglike": {"actionable_guidance_delay_s": 52.800660388951655, "first_observation_id": "V889R09-20261205T034612Z_r01_blarglike:0", "objective_request_delay_s": 10.010876183980145, "provisional_before_first_decision": true, "validated_objective_delay_s": 52.800431228999514}, "V889R09-20261205T034612Z_r01_cavebots": {"actionable_guidance_delay_s": 16.80074053700082, "first_observation_id": "V889R09-20261205T034612Z_r01_cavebots:0", "objective_request_delay_s": 0.010576498985756189, "provisional_before_first_decision": true, "validated_objective_delay_s": 16.800545209960546}, "V889R09-20261205T034612Z_r01_off_line": {"actionable_guidance_delay_s": 26.60048981400905, "first_observation_id": "V889R09-20261205T034612Z_r01_off_line:0", "objective_request_delay_s": 4.639320864982437, "provisional_before_first_decision": true, "validated_objective_delay_s": 26.60027766402345}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `37cc70944e504182ad87e8ceb4045a10` at `Nones`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_blarglike/trace.jsonl` event `cea0532a04974f28b46cd6afe30a968b` at `Nones`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_cavebots/trace.jsonl` event `1cebf5392513401ba6ff41c1cfe7784e` at `Nones`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_off_line/trace.jsonl` event `a1ef5e439e9d4cefa7fa550c409eebfd` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 2983, "association_rate": 0.0, "associations": [{"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "8c338807bc1841e8822b1730f1534941", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "f4a7af0167ef4faea3b3485e40953a39", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "729a2c3b458043ea958d10ec6802f3fe", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "a83c59f78f5e4aec93c3ec96d79c2738", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "f21fb660c609432f9188c097f8601e8d", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "00e720cdf8ca4e84a4edee4e9fd1bd7a", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "19667632af5d4d7dbd257c7568b8c437", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "0caa832acb98419f9cc6896260f5a7d2", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "2f724e9891db4480abc1a31e0f75ec18", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "87e18a5c4c3443bea81223d50e78f61c", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "2ebc5f5a8d1649159b39b45de00f92c7", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "a0fd092be08c42c3b72a7c677a22372e", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "bf11604b523648ad91d06306683e0170", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "3750392efec648afb3ba0304f4527ed2", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "1aac07d9288f44bfa5529bbb486adafa", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "be2ba5a2ba1d4cbf928f291192fcddb1", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "cf75c0abd22a4aafab49ec21d5739373", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "f420b43840134063baa4b8d53f0c7757", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "e106901bad9040a29ac652a35c19664f", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "d8b14e2151344300b3e1fdd6abc11c28", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "75f42df4d0be467c9b1ac0b6631f22ee", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "4ae26261a2c347a7852e979db4a7fc6b", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "58b7b91df07b4999a7607c4bfd029be1", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "ea511464586f4f6caddba54476e052fe", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "693396b7579e46a289332c96d0752cf0", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "6ddf6c89af0943d78e2569ecc549effc", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "a63399e97f344f70915afd87456d6fd6", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "b41abb0b1512449bb141392fa4dabd8c", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "667746da526249c788ab52f65b0d6d93", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "03d45e06702242638e1eb4987616ede5", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "3526ce92692642e6aa260c0dd8512a14", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}, {"episode_id": "V889R09-20261205T034612Z_r01_asteroid_capitalist", "guidance_event_id": "2b3217f8d13446b5a7fe751fc8800903", "guidance_request_id": "f2c70dd5794d417789dde41e0bd258f1", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `8c338807bc1841e8822b1730f1534941` at `42.801255360012874s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `f4a7af0167ef4faea3b3485e40953a39` at `43.001171520969365s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `729a2c3b458043ea958d10ec6802f3fe` at `43.202409418998286s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `a83c59f78f5e4aec93c3ec96d79c2738` at `43.40107604902005s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `f21fb660c609432f9188c097f8601e8d` at `43.61056918796385s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `00e720cdf8ca4e84a4edee4e9fd1bd7a` at `43.800679820997175s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `19667632af5d4d7dbd257c7568b8c437` at `44.00189913297072s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `0caa832acb98419f9cc6896260f5a7d2` at `44.20080157701159s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `2f724e9891db4480abc1a31e0f75ec18` at `44.412728032970335s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `87e18a5c4c3443bea81223d50e78f61c` at `44.60075264098123s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `2ebc5f5a8d1649159b39b45de00f92c7` at `44.80213338701287s`.
Evidence: `episodes/V889R09-20261205T034612Z_r01_asteroid_capitalist/trace.jsonl` event `a0fd092be08c42c3b72a7c677a22372e` at `45.001047060999554s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 24/24.
Value: `{"discovery_events": 24, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 1736}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 1736}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 1736, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 3496}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 1736, "score_samples": 1193}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 696, "events": 5615, "malformed": 0, "scene_transitions": 2, "trial_events": 4917}`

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


