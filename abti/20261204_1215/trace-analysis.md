# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.8-A", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "20261204_1215_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.053835894152795556, "errors": [], "expected_aggregate": 0.053835894152795556, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.7"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 48890, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 18740268, "dropped": 0, "dropped_essential": 0, "events": 12596, "flush_complete": true, "flush_duration_s": 8.643302135169506e-05, "instrumentation_overhead_s": 0.48925503238569945, "producer_overhead_s": 0.02864207187667489, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 160, "saturation": 0, "serialization_s": 0.33603138878243044, "total_instrumentation_overhead_s": 0.5178971042623743, "trace_bytes": 18740268, "write_errors": 0, "writer_busy_s": 1.2010106855886988, "writer_terminated": true, "written": 12596}, {"bytes_written": 17052493, "dropped": 0, "dropped_essential": 0, "events": 11632, "flush_complete": true, "flush_duration_s": 5.750800482928753e-05, "instrumentation_overhead_s": 0.4560061812517233, "producer_overhead_s": 0.027607282274402678, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 83, "saturation": 0, "serialization_s": 0.2992772086872719, "total_instrumentation_overhead_s": 0.483613463526126, "trace_bytes": 17052493, "write_errors": 0, "writer_busy_s": 0.8383167686406523, "writer_terminated": true, "written": 11632}, {"bytes_written": 18188698, "dropped": 0, "dropped_essential": 0, "events": 12545, "flush_complete": true, "flush_duration_s": 5.28590171597898e-05, "instrumentation_overhead_s": 0.4816227697301656, "producer_overhead_s": 0.027788404433522373, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 203, "saturation": 0, "serialization_s": 0.3225537512334995, "total_instrumentation_overhead_s": 0.509411174163688, "trace_bytes": 18188698, "write_errors": 0, "writer_busy_s": 1.12603220064193, "writer_terminated": true, "written": 12545}, {"bytes_written": 17531919, "dropped": 0, "dropped_essential": 0, "events": 12113, "flush_complete": true, "flush_duration_s": 9.073101682588458e-05, "instrumentation_overhead_s": 0.3989456287235953, "producer_overhead_s": 0.024070535378996283, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 237, "saturation": 0, "serialization_s": 0.2691818209714256, "total_instrumentation_overhead_s": 0.4230161641025916, "trace_bytes": 17531919, "write_errors": 0, "writer_busy_s": 0.714359563193284, "writer_terminated": true, "written": 12113}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.056489120246831226, "p95_s": 0.103256, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.008178928619079385, "p95_s": 0.014436, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5971, "mean_s": 0.26467237684771927, "p95_s": 0.3139988011098467, "threshold_s": 2.0}`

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
Observed: 3 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 3, "post_episode_parse_failures": 3}`
Evidence: `episodes/20261204_1215_r01_blarglike/trace.jsonl` event `01ce48c7c2574929b967531764af6368` at `300.4987312989542s`.
Evidence: `episodes/20261204_1215_r01_blarglike/trace.jsonl` event `0e7db257a870413d9d7e7c7cdb068af7` at `300.49889682995854s`.
Evidence: `episodes/20261204_1215_r01_off_line/trace.jsonl` event `c78038b8e7504a69bc0943d30315e8b6` at `300.3641638580011s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "20261204_1215_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "98e92703129c4a488fd2b7b47c200ccd"}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "6ef3fae7cb4c4b0bb73a3d3ba3db97db"}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "bddee0c389ab45e2b8dbffdfc67ce428"}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "c7f1f042c6a34a01a022c653949f907f"}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "0956b285059949ebb1c6eeb4ce539d36"}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "ed3bf05e76d14c629e4cd8fef93762ae"}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "57c52c0510d44ef3a583adf6969030d0"}, {"episode_id": "20261204_1215_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "c8ae37da839744dda4e25b7dc9c5e326"}, {"episode_id": "20261204_1215_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "5298da4c8bf548a59adfc4f56b0391ec"}, {"episode_id": "20261204_1215_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "bd9e4676752a4ac9ad33202002eb7ade"}, {"episode_id": "20261204_1215_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "f044b009062a42859af26ca0ca50aae5"}, {"episode_id": "20261204_1215_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "931368c3c97d4f53bf3a99b653bdf408"}, {"episode_id": "20261204_1215_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "ec20a563cb1d4910916e294b222ad10d"}, {"episode_id": "20261204_1215_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "64b31825571f4ddfb987354505f31c3f"}, {"episode_id": "20261204_1215_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "fc086268a1fc41ad9f3bfc2e783e74bb"}, {"episode_id": "20261204_1215_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "1ef30db6b1d44955835a619cd854bc6c"}, {"episode_id": "20261204_1215_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "c8f2e7ea9efd4e6e8c9187ce00b75dfe"}, {"episode_id": "20261204_1215_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "f2a5127ca4b049c7994cbe37e58e0034"}, {"episode_id": "20261204_1215_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "4fae878e009d406e898eb135673a33f5"}, {"episode_id": "20261204_1215_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "3abd91267c864397b902a3a66b845ae6"}, {"episode_id": "20261204_1215_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "c6cee60701554493ab1dd58a1afeceb8"}, {"episode_id": "20261204_1215_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "3346d711c8d3431f905340c7ccea7fcb"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "dd884b5bab4248329ef8ac9af1d7cc1f"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "d094351628e34c628760602d048ff1f8"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "9f37a9a4f887449fb7fec7ddba964343"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "d87afa213b854ffb958870117240a96c"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "d59ed7ff83954868a67cb89d1ad30a2b"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "83097cfc3f984bd19c9e1f201006b6a5"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "f7915e16fc1f4b1c910dedb45a922416"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b00ccb48ad8348c0a3a609328c71d2ac"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "9d9813256d034d3a82952c572d90cc51"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "84c9acd5ce30440eace4f2db7eec9822"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "c60d0c36d9a74ec0a546e1205068964b"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "dd519af7caa144489663d0e3dd61279c"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "29813c271a1d43ac9abe4b75ab5a3c8c"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "63b03adc57c54de69bdeac02375a35b7"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "db6921989c0742dc8d0fb49ae5fceada"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "3f0b5aaabe9c417da5c97526a7956fd5"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "8d6d7b4a47bd499988548e92f248886f"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "e1cc26917b404579861ced3339b39839"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "c7bd429c8dc3427abe30daa9a0529e89"}, {"episode_id": "20261204_1215_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "eedaed54d30b4d8c8f675f37f9b6e409"}], "proposals": 94, "requests": 100, "responses": 100, "unmatched": 42}`
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `b0e6a04eeb2c43048792123193d77137` at `300.67020765901543s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `59877952be484de583a79f9ae790d014` at `300.6702777710161s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `64331417fec24e2a981c951129d0467c` at `300.67033361498034s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `bdbcba93122143e1a0f421ae31e026a7` at `300.6703989679809s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `91ab9516a32e4ca2bfeb16e966a576b5` at `300.6704651120235s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `5ba39c1cf1ad418dbc80f1a706a70099` at `300.6705211380031s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `0401720a0968418d9f25ec52105489f4` at `300.67064854700584s`.
Evidence: `episodes/20261204_1215_r01_blarglike/trace.jsonl` event `a32bfef340c0413aadceb62c51c24d27` at `300.4992008609697s`.
Evidence: `episodes/20261204_1215_r01_blarglike/trace.jsonl` event `ca81e5605195442c9b865775865ced62` at `300.499239112949s`.
Evidence: `episodes/20261204_1215_r01_blarglike/trace.jsonl` event `7843d0936b144e319435484761e933a8` at `300.49924783897586s`.
Evidence: `episodes/20261204_1215_r01_blarglike/trace.jsonl` event `43d64540a7da42eea10b5ba03bf38a67` at `300.49925626500044s`.
Evidence: `episodes/20261204_1215_r01_blarglike/trace.jsonl` event `aa8dd9a8862e4488934f1fa22d2f512b` at `300.49929330399027s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 3, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 4, "effective_actions": 3, "physical_inputs": 13, "selected_decisions": 1499}, "blarglike": {"completed_actions": 3, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 3, "effective_actions": 3, "physical_inputs": 6, "selected_decisions": 1492}, "cavebots": {"completed_actions": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1, "effective_actions": 0, "physical_inputs": 3, "selected_decisions": 1498}, "off_line": {"completed_actions": 10, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 10, "effective_actions": 10, "physical_inputs": 48, "selected_decisions": 1474}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 61 of 61 eligible samples. 0 violated the rule.
Value: `{"eligible": 61, "verified": 61}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 9 of 9 eligible samples. 0 violated the rule.
Value: `{"eligible": 9, "verified": 9}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 8 of 8 eligible samples. 0 violated the rule.
Value: `{"eligible": 8, "verified": 8}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 41}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 97, "games": {"asteroid_capitalist": {"count": 24, "median_s": 9.954038, "p95_s": 18.489256}, "blarglike": {"count": 18, "median_s": 9.48404, "p95_s": 32.979558}, "cavebots": {"count": 26, "median_s": 6.693281, "p95_s": 18.080194}, "off_line": {"count": 29, "median_s": 5.618752, "p95_s": 14.172583}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5596, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"20261204_1215_r01_asteroid_capitalist": 19.457533281005453, "20261204_1215_r01_blarglike": 32.09685138898203, "20261204_1215_r01_cavebots": 19.960793570964597, "20261204_1215_r01_off_line": 36.361703421978746}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.601, "observed_s": 299.601}, "blarglike": {"fraction": 0.9953284332394191, "lifecycle_s": 299.59970000000004, "observed_s": 298.2001}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.5994, "observed_s": 299.5994}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.5995, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.400/299.599s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.601, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.59970000000004, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5994, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859836214679931, "lifecycle_s": 299.5995, "observed_s": 295.4002, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"20261204_1215_r01_asteroid_capitalist": 19.457533281005453, "20261204_1215_r01_blarglike": 32.09685138898203, "20261204_1215_r01_cavebots": 19.960793570964597, "20261204_1215_r01_off_line": 36.361703421978746}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"20261204_1215_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 18.600839480990544, "first_observation_id": "20261204_1215_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.01739421801175922, "provisional_before_first_decision": true, "validated_objective_delay_s": 18.600610200024676}, "20261204_1215_r01_blarglike": {"actionable_guidance_delay_s": 31.40036275103921, "first_observation_id": "20261204_1215_r01_blarglike:0", "objective_request_delay_s": 10.208470563986339, "provisional_before_first_decision": true, "validated_objective_delay_s": 31.400118200981524}, "20261204_1215_r01_cavebots": {"actionable_guidance_delay_s": 18.20201507600723, "first_observation_id": "20261204_1215_r01_cavebots:0", "objective_request_delay_s": 0.00868134998017922, "provisional_before_first_decision": true, "validated_objective_delay_s": 18.201734550995752}, "20261204_1215_r01_off_line": {"actionable_guidance_delay_s": 35.80010782199679, "first_observation_id": "20261204_1215_r01_off_line:0", "objective_request_delay_s": 14.204137174005155, "provisional_before_first_decision": true, "validated_objective_delay_s": 35.7998844429967}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `736eb3390d9748059cf566fe8f9c017a` at `Nones`.
Evidence: `episodes/20261204_1215_r01_blarglike/trace.jsonl` event `0bf52290b3474c01bfe347cc4567b845` at `Nones`.
Evidence: `episodes/20261204_1215_r01_cavebots/trace.jsonl` event `4fcd483ab83a43b29eae60507b90b650` at `Nones`.
Evidence: `episodes/20261204_1215_r01_off_line/trace.jsonl` event `7baafb53982841d988753b8f23bed485` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 3776, "association_rate": 0.0, "associations": [{"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "01250d34546448d9a9e83c9feda4df2c", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "427ba606242d4da8ab156d27b3e3ec8f", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "3153f2709074420ba9ac8e0c20c0913a", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "9e4a461fc310470bb2b548135ff08742", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "dbe49c65502a4a918d36e2baa639666e", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "a756640c4cde4fe391f40bc9f86a15a2", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "cb082339426b4ee9abaec9d2a27d5be0", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "bbba0577df3245d18f3dd5945a967379", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "0ff5a80adfdf420781fd1d4f5a0cf345", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "731eaa4ac9b549b3a81109bb3af643d2", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "5b8ec0df54ae40769a9a10d3814b2010", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "d42e313282744ad086c4b2d65562e40a", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "1a8b928a207b40bc9eca9ed3e553da8c", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "933eaed811ab4360b40c37a46a300409", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "c5cad9d0c9614cfc9ee69aa395f8c54b", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "cd2debd5759147bfa259cb78bc2eab81", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "c42596e4ef6248d090e74f373e6cb20f", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "0510dc35aa9f43d4a1da292ab13dc288", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "1925d8da56964d91be636eddb9e7fdfa", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "c969f16d3b4b429ca10c6d407e1105bf", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "7dadb3ebfb3348b79d53c3c9618cb26b", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "6a0d46bde8b04b50a74132d9c58b902c", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "7d60157eb61042138ff9726c8f37d2f2", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "e447f5eff2d540d18ece5b15b2f7c5c7", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "89767ecab78a4ff9b1b770b7f7692f56", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "f38215f3a51a4bc3b66bd3990e6e1913", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "d80f352629334efbbd233ff62a38fbe6", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "afd3ac9c37cf4108853cd632c14c3b9f", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "106c7f34c04045e7a68c2677238c4c3e", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "a0c87d54659c4ab3a53886bc1a4fd454", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "d2b7301aab6644aea4c11c07ca2d889f", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}, {"episode_id": "20261204_1215_r01_asteroid_capitalist", "guidance_event_id": "36d4506b01574502bff5ee3ffc8090c5", "guidance_request_id": "766ef1ad49054509a523e90ddbaa559b", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `01250d34546448d9a9e83c9feda4df2c` at `18.800970520998817s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `427ba606242d4da8ab156d27b3e3ec8f` at `19.00049995299196s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `3153f2709074420ba9ac8e0c20c0913a` at `19.20047209598124s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `9e4a461fc310470bb2b548135ff08742` at `19.401226296962705s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `dbe49c65502a4a918d36e2baa639666e` at `19.60059425595682s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `a756640c4cde4fe391f40bc9f86a15a2` at `19.800846275000367s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `cb082339426b4ee9abaec9d2a27d5be0` at `20.00198158097919s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `bbba0577df3245d18f3dd5945a967379` at `20.201202573953196s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `0ff5a80adfdf420781fd1d4f5a0cf345` at `20.40043976897141s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `731eaa4ac9b549b3a81109bb3af643d2` at `20.600511949975044s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `5b8ec0df54ae40769a9a10d3814b2010` at `20.800570364983287s`.
Evidence: `episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl` event `d42e313282744ad086c4b2d65562e40a` at `21.000578816980124s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 15/15.
Value: `{"discovery_events": 15, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 15}`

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
Value: `{"context_reuses": 194, "events": 12286, "malformed": 0, "scene_transitions": 1, "trial_events": 12091}`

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



## Post-run runtime finding

A completed all games; raw publication backfilled after its ABTI report had already been generated.

Follow-up code correction after this run: selected tactical recommendation provenance is now retained by CPU action trial ID so the authoritative executor can reconcile dispatches after a recommendation is consumed. This is covered by deterministic tests; the saved run metrics are unchanged and live validation remains open.
