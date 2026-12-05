# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E05", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889R05-20261205T021539Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.08798202091335894, "errors": [], "expected_aggregate": 0.08798202091335894, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E04"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 48220, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 24096869, "dropped": 0, "dropped_essential": 0, "events": 12420, "flush_complete": true, "flush_duration_s": 7.830699905753136e-05, "instrumentation_overhead_s": 0.5524905665079132, "producer_overhead_s": 0.03607872105203569, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 150, "saturation": 0, "serialization_s": 0.35827132913982496, "total_instrumentation_overhead_s": 0.5885692875599489, "trace_bytes": 24096869, "write_errors": 0, "writer_busy_s": 1.143354447267484, "writer_terminated": true, "written": 12420}, {"bytes_written": 22926671, "dropped": 0, "dropped_essential": 0, "events": 12932, "flush_complete": true, "flush_duration_s": 6.001302972435951e-05, "instrumentation_overhead_s": 0.515909370558802, "producer_overhead_s": 0.03440030803903937, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 201, "saturation": 0, "serialization_s": 0.35547418432543054, "total_instrumentation_overhead_s": 0.5503096785978414, "trace_bytes": 22926671, "write_errors": 0, "writer_busy_s": 1.043559450423345, "writer_terminated": true, "written": 12932}, {"bytes_written": 22251347, "dropped": 0, "dropped_essential": 0, "events": 11763, "flush_complete": true, "flush_duration_s": 8.028099546208978e-05, "instrumentation_overhead_s": 0.542946157627739, "producer_overhead_s": 0.03316699044080451, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 258, "saturation": 0, "serialization_s": 0.3679815868381411, "total_instrumentation_overhead_s": 0.5761131480685435, "trace_bytes": 22251347, "write_errors": 0, "writer_busy_s": 1.0865218106773682, "writer_terminated": true, "written": 11763}, {"bytes_written": 20053597, "dropped": 0, "dropped_essential": 0, "events": 11101, "flush_complete": true, "flush_duration_s": 5.604600301012397e-05, "instrumentation_overhead_s": 0.4014404278132133, "producer_overhead_s": 0.025064884684979916, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 275, "saturation": 0, "serialization_s": 0.2419021283276379, "total_instrumentation_overhead_s": 0.42650531249819323, "trace_bytes": 20053597, "write_errors": 0, "writer_busy_s": 0.5129658195073716, "writer_terminated": true, "written": 11101}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.05271312208138759, "p95_s": 0.105704, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.007324339893262174, "p95_s": 0.016809, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3820, "mean_s": 0.26758051479198114, "p95_s": 0.31742482481058687, "threshold_s": 2.0}`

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
Observed: 12 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 12, "post_episode_parse_failures": 12}`
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `1fa2d31aeca64b67b799c974af9be55d` at `300.7240228370065s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_blarglike/trace.jsonl` event `3d00c9e9ff444c43ab5b71bbf1c9f9b5` at `300.52769312099554s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_blarglike/trace.jsonl` event `1dc84da211e5433c9a0b0b0ab3074cc8` at `300.52817771199625s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_blarglike/trace.jsonl` event `5c2fff4931034e91b808fb26201ddb9c` at `300.528596929973s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_off_line/trace.jsonl` event `5903331ffceb4774b9366c4cb06c097d` at `300.3634835440316s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_off_line/trace.jsonl` event `5772519c14a845ebadeded474e59ed18` at `300.36361860798206s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_off_line/trace.jsonl` event `ab05437af81a44da938412e39f081c1c` at `300.36375065601896s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_off_line/trace.jsonl` event `5c03652edd084fd58db80cf4a490bce0` at `300.3637907219818s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_off_line/trace.jsonl` event `c9f28e51905e43c487dfd17f4ca41f10` at `300.363934331981s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_off_line/trace.jsonl` event `7e58e6295cf34fa8a3276f66e242ef41` at `300.36400490399683s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_off_line/trace.jsonl` event `dde44f66a6fc42319c124d4b7c571548` at `300.36407605803106s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_off_line/trace.jsonl` event `b480b7f3034d480bbb25c8155f6f5302` at `300.36435797798913s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "e209ab445dd94c3babe78a98e335aa92"}, {"episode_id": "V889R05-20261205T021539Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "fec88f64009e4dd69d49d55d6046cb6d"}, {"episode_id": "V889R05-20261205T021539Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "98cbf04a60aa409c92a5732d938ca615"}, {"episode_id": "V889R05-20261205T021539Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "f96cf61155514e9d833b1033de26263a"}, {"episode_id": "V889R05-20261205T021539Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "1313de91ccc9470e9266558424cab1bb"}, {"episode_id": "V889R05-20261205T021539Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "28096e269f6f4701a505915b9c293f1a"}, {"episode_id": "V889R05-20261205T021539Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "90237cd2969942bda90e3bea4aaf9947"}, {"episode_id": "V889R05-20261205T021539Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ee63d35dc2f44f498914e0b9f22717b3"}, {"episode_id": "V889R05-20261205T021539Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "49f98676632844e3bff32c73170a63f9"}, {"episode_id": "V889R05-20261205T021539Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "4e46cad137c44e149bc48bd180895030"}], "proposals": 102, "requests": 117, "responses": 117, "unmatched": 10}`
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `59d742141cd040bdb5811cf57668b2cc` at `300.72573807201115s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_blarglike/trace.jsonl` event `3d53e36cb34f4c75934f555651f18459` at `300.52959408494644s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_blarglike/trace.jsonl` event `313925fefb804918a8eea4ce16f0c7ff` at `300.5304038169561s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_cavebots/trace.jsonl` event `f0495bb7ede04c2d8bdde0586737d6f6` at `301.5829296919983s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_cavebots/trace.jsonl` event `4d497b539fde4fbfb8f4358a3f64cfa6` at `301.5829410130391s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_off_line/trace.jsonl` event `04fd73235aab4b74a4edbdae19073151` at `300.3646546159871s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_off_line/trace.jsonl` event `4b69fc9248054a0392c46e9abff54384` at `300.3647606950253s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_off_line/trace.jsonl` event `eb21e6af5d3f4f8f86af985194b2b139` at `300.3648517560214s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_off_line/trace.jsonl` event `4c6235c9ed354ee890ef64ef4e74ca26` at `300.3648817029898s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_off_line/trace.jsonl` event `f9a292cdfb3c4a43acbe2604565812f4` at `300.36491018603556s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 567, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1497, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 609, "effective_actions": 567, "physical_inputs": 1645, "selected_decisions": 1497}, "blarglike": {"completed_actions": 690, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1475, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 691, "effective_actions": 690, "physical_inputs": 1383, "selected_decisions": 1475}, "cavebots": {"completed_actions": 361, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 499, "effective_actions": 361, "physical_inputs": 1392, "selected_decisions": 1495}, "off_line": {"completed_actions": 321, "completed_without_physical_dispatch": 1, "cpu_opportunities": 1461, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 322, "effective_actions": 321, "physical_inputs": 1499, "selected_decisions": 1461}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.492806696311797, "execution_states": {"cancelled": 1884, "completed": 1939}, "terminal_executions": 3823}`
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `1a6a7c4559364324967da9bb67d3b5a5` at `1.7227726730052382s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `b21e93a68219446c8c0eb58e74b1ee9d` at `1.7342882770462893s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `7eb6cb1f619640daa146e0145ffb5b0f` at `2.1368704269989394s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `58dd4f129f394a55b179e57bfdbea25a` at `2.1455302300164476s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `02a10eb241b54f90bbb22f642b2cab11` at `2.524199976003729s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `4af69d067c1f46e38604ef1ede29c0b1` at `2.538318444043398s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `86c34b9bd16548a0baeea429c10d3350` at `2.9284959090291522s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `da49306511c4476a98bca54db487fb39` at `2.9385049190022983s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `83d3fb0f89004494af7836e7e968a48a` at `3.3218631710042246s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `aca802f5b449410cb854ea95458080e5` at `3.3346709540346637s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `62d579806ecc4f3b9f4608f1a0f8e6b5` at `3.7218947050278075s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `e0d513abc6d245ee96c777ae71ce1497` at `3.7345654800301418s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 131 of 131 eligible samples. 0 violated the rule.
Value: `{"eligible": 131, "verified": 131}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 39 of 39 eligible samples. 0 violated the rule.
Value: `{"eligible": 39, "verified": 39}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1396 of 1396 eligible samples. 0 violated the rule.
Value: `{"eligible": 1396, "verified": 1396}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 50}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 114, "games": {"asteroid_capitalist": {"count": 28, "median_s": 8.108322, "p95_s": 13.681121}, "blarglike": {"count": 28, "median_s": 8.1444035, "p95_s": 12.953141}, "cavebots": {"count": 28, "median_s": 7.6209425, "p95_s": 11.620544}, "off_line": {"count": 30, "median_s": 7.8532335, "p95_s": 11.277985}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5595, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.601, "observed_s": 299.601}, "blarglike": {"fraction": 0.995325435472151, "lifecycle_s": 299.6001, "observed_s": 298.1996}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.6, "observed_s": 299.6}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.59950000000003, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 208.400/299.600s=0.696 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.601, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6001, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.6955952863739758, "lifecycle_s": 299.59950000000003, "observed_s": 208.4, "program_success_warning": false}}`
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
Value: `{"episodes": {"V889R05-20261205T021539Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 25.606412392982747, "first_observation_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R05-20261205T021539Z_r01_blarglike": {"actionable_guidance_delay_s": 24.604723631986417, "first_observation_id": "V889R05-20261205T021539Z_r01_blarglike:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R05-20261205T021539Z_r01_cavebots": {"actionable_guidance_delay_s": 25.204686523007695, "first_observation_id": "V889R05-20261205T021539Z_r01_cavebots:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R05-20261205T021539Z_r01_off_line": {"actionable_guidance_delay_s": 8.400933227036148, "first_observation_id": "V889R05-20261205T021539Z_r01_off_line:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `a1cc7a93696a4de8aaa94ea7c3fb77be` at `Nones`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_blarglike/trace.jsonl` event `62ebfed1ac754181a68ded65bcd5f2d2` at `Nones`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_cavebots/trace.jsonl` event `5cc3fe10924a4b5b8e6904561ef72bf9` at `Nones`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_off_line/trace.jsonl` event `0bd83366b5434e318f0f3dacf13541ec` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 5522, "association_rate": 0.0, "associations": [{"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "395d75107777429c9e9f70ee94bc10e4", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "115e899457ea47a3abc7ce17cd5bbf2f", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "213c9ff9b9ae4123a9b08fa19b2fc41a", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "73e8632257d849cea4c37d192e6d95d3", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "ba52950c89314ab99707c6249bf14870", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "894ec818ae8648b491eaa4433e5b28e3", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "5a2d8c3e26f749a88b10ef8090015775", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "9c0cabfa74464af49843812139d033e1", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "cb3bad2f8ef14c4685801b621b10bc9b", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "0dee8081ae51497da0039a9d2aa91461", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "1b2cd43bfa934365b84155dbefd2fec6", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "f08b5260fc8e48cb8da780be9ba53c86", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "a5e9abd44f2442bebeefd15f3f3d5222", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "4ef1b0aec0184079bc53148809fe6274", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "33d91465e83647fa95706a5a2927b374", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "c5a7ed62927d4304990fea7b3b57eac3", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "018f843a5d774496a32ceb1f2183cb42", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "417899818f5d4c189eea5be64b7e104b", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "68a6ede06ece4df989a566a9dc19e79b", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "2258fc2d66b44af4936e2c365e7c0e17", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "ffd725888f954f43bd4983683498e20f", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "2f438f7d6966466dba6bc409aeadb439", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "4140cffd7e95441e810c010c5b9b6447", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "740d9bebe8e2474fb41a1a06539db023", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "436b69d28e4b40ba955bedc51185cc24", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "daec80a9220144eab3b55141fb1cd86f", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "ec9998b548404c8e8cf06880ae8a5b6b", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "d586acb4ae084af4b23218457df24792", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "f1ce6a9d6be84b8ea208012a6f02de4c", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "f28aa62e8166448ab2a3fd08e5957c97", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "88dbb3dc0cc041f19c21bbb3e600cf8a", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}, {"episode_id": "V889R05-20261205T021539Z_r01_asteroid_capitalist", "guidance_event_id": "a267b6661a374105bd9a24436d183e4c", "guidance_request_id": "86786db53e1a4db9ae8cb1000554d28b", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `395d75107777429c9e9f70ee94bc10e4` at `25.80088206101209s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `115e899457ea47a3abc7ce17cd5bbf2f` at `26.000509694975335s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `213c9ff9b9ae4123a9b08fa19b2fc41a` at `26.2018839729717s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `73e8632257d849cea4c37d192e6d95d3` at `26.402721902995836s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `ba52950c89314ab99707c6249bf14870` at `26.600390082981903s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `894ec818ae8648b491eaa4433e5b28e3` at `26.800748610985465s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `5a2d8c3e26f749a88b10ef8090015775` at `27.000888288021088s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `9c0cabfa74464af49843812139d033e1` at `27.201312840974424s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `cb3bad2f8ef14c4685801b621b10bc9b` at `27.400709971028846s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `0dee8081ae51497da0039a9d2aa91461` at `27.600750932993833s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `1b2cd43bfa934365b84155dbefd2fec6` at `27.800888094992843s`.
Evidence: `episodes/V889R05-20261205T021539Z_r01_asteroid_capitalist/trace.jsonl` event `f08b5260fc8e48cb8da780be9ba53c86` at `28.00035615899833s`.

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
Value: `{"context_reuses": 751, "events": 5343, "malformed": 0, "scene_transitions": 0, "trial_events": 4592}`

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


