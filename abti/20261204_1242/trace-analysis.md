# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.8-B", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: FAIL
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": false, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 1, "expected": 4, "missing": ["blarglike", "cavebots", "off_line"], "run_id": "20261204_1242_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.008002560819462228, "errors": [], "expected_aggregate": 0.008002560819462228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_current_run", "compatible": false, "reference": "V8.8.8-A"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 29536, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 31634540, "dropped": 0, "dropped_essential": 0, "events": 17659, "flush_complete": true, "flush_duration_s": 5.601596785709262e-05, "instrumentation_overhead_s": 1.0095559256151319, "producer_overhead_s": 0.030017694109119475, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 217, "saturation": 0, "serialization_s": 0.5647567468695343, "total_instrumentation_overhead_s": 1.0395736197242513, "trace_bytes": 31634540, "write_errors": 0, "writer_busy_s": 3.0148156181676313, "writer_terminated": true, "written": 17659}, {"bytes_written": 5217685, "dropped": 0, "dropped_essential": 0, "events": 3290, "flush_complete": true, "flush_duration_s": 7.22960103303194e-05, "instrumentation_overhead_s": 0.16747542028315365, "producer_overhead_s": 0.006222298659849912, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 21, "saturation": 0, "serialization_s": 0.0959610483259894, "total_instrumentation_overhead_s": 0.17369771894300357, "trace_bytes": 5217685, "write_errors": 0, "writer_busy_s": 0.26925989508163184, "writer_terminated": true, "written": 3290}, {"bytes_written": 9729849, "dropped": 0, "dropped_essential": 0, "events": 5481, "flush_complete": true, "flush_duration_s": 5.677598528563976e-05, "instrumentation_overhead_s": 0.3113328801118769, "producer_overhead_s": 0.009114805841818452, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 56, "saturation": 0, "serialization_s": 0.16917865397408605, "total_instrumentation_overhead_s": 0.3204476859536953, "trace_bytes": 9729849, "write_errors": 0, "writer_busy_s": 0.7140647872583941, "writer_terminated": true, "written": 5481}, {"bytes_written": 5553116, "dropped": 0, "dropped_essential": 0, "events": 3102, "flush_complete": true, "flush_duration_s": 7.071299478411674e-05, "instrumentation_overhead_s": 0.1384610090753995, "producer_overhead_s": 0.004980809811968356, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 38, "saturation": 0, "serialization_s": 0.07343985774787143, "total_instrumentation_overhead_s": 0.14344181888736784, "trace_bytes": 5553116, "write_errors": 0, "writer_busy_s": 0.19188814412336797, "writer_terminated": true, "written": 3102}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2588, "mean_s": 0.05926453670788254, "p95_s": 0.112389, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2588, "mean_s": 0.011281817596607041, "p95_s": 0.017082, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2561, "mean_s": 0.27070032204619976, "p95_s": 0.3263631564914249, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 3, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0}`

### T-04 — Tactical recommendation age and processing stages: FAIL
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.317442 s; successful requests 2585/2585; stage samples 12924.
Value: `{"recommendation_age_s": {"count": 2584, "max": 0.356402, "mean": 0.263455, "median": 0.262372, "p95": 0.317442, "p99": 0.331006}, "stage_latency_s": {"arbitration_to_dispatch_s": {"count": 0, "max": null, "mean": null, "median": null, "p95": null, "p99": null}, "capture_to_arbitration_s": {"count": 2584, "max": 0.356402, "mean": 0.263455, "median": 0.262372, "p95": 0.317442, "p99": 0.331006}, "capture_to_completion_s": {"count": 2585, "max": 0.236299, "mean": 0.130348, "median": 0.131, "p95": 0.191462, "p99": 0.20519}, "inference_s": {"count": 2585, "max": 0.06125, "mean": 0.046259, "median": 0.048151, "p95": 0.055955, "p99": 0.059352}, "preprocessing_s": {"count": 2585, "max": 0.047956, "mean": 0.013306, "median": 0.014348, "p95": 0.018621, "p99": 0.020141}, "queue_wait_s": {"count": 2585, "max": 0.012146, "mean": 0.002028, "median": 0.001814, "p95": 0.004127, "p99": 0.005888}}, "submitted": 2585, "successful": 2585}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {"no_useful_intervention": 1790}, "changed_cpu_decision": 0, "cpu_agreement": 277, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 256, "selected": 421, "visual_view_counts": {"overview": 2585}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "20261204_1242_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "caaa5ab52043487a8dc750332fc79170"}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "57ea5e75ebea4c7ab5ea5aa8ac2b7749"}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "65e7f1300d004547a7a48db3edbe9b72"}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "db2e9f035dd64a12a3958da0c584c878"}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "b821a585c5634feeb2ab17adef1d5f30"}, {"episode_id": "20261204_1242_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "8a5351d1959a4fbdabe70dd6b952231a"}, {"episode_id": "20261204_1242_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "3fbd5d8764364743ae563fee4ccff10c"}, {"episode_id": "20261204_1242_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "f3588b9b75cc40328da0b485f5ae23bc"}, {"episode_id": "20261204_1242_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "b59ed22aae584d02a7493a024d64f30b"}, {"episode_id": "20261204_1242_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "255687ec38374d918df90f8812082241"}, {"episode_id": "20261204_1242_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "93bc69cf48464e11a7de1fd4a46b1556"}, {"episode_id": "20261204_1242_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "a4fa8c5b931e450e89ef417c9d013592"}, {"episode_id": "20261204_1242_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "928085c8d415422b9b09e67ed780e9df"}, {"episode_id": "20261204_1242_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b9af2ef8ff46403d9aa097d949992499"}], "proposals": 44, "requests": 45, "responses": 45, "unmatched": 14}`
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `5739296c9215493bacecb3f3cb8b46c7` at `300.7542808650178s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `9dd47d20f25143c79cd945e07b3d800e` at `300.7543490729877s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `b8c12cc8e5e84ac49cc4ff6037baab34` at `300.75440343498485s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `8772d67d8f584e679d21aa54f08a80d7` at `300.7544577579829s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `76ecb2df9b1546ec8926e1b7821092b3` at `300.75451373297255s`.
Evidence: `episodes/20261204_1242_r01_blarglike/trace.jsonl` event `91761b62ad6945608d01ca2ab3f1a2ef` at `64.55209268198814s`.
Evidence: `episodes/20261204_1242_r01_blarglike/trace.jsonl` event `653936b8f5d549818aebfed034242808` at `64.55215713294456s`.
Evidence: `episodes/20261204_1242_r01_cavebots/trace.jsonl` event `3d1a253a6dd2429dbb0188a603489fd1` at `95.62082583503798s`.
Evidence: `episodes/20261204_1242_r01_cavebots/trace.jsonl` event `ccdeaf51f0b842f29f9a8804d2bb3ccf` at `95.62089849199401s`.
Evidence: `episodes/20261204_1242_r01_cavebots/trace.jsonl` event `e64bb7842c5a4f5292e9d970300e0603` at `95.62095746299019s`.
Evidence: `episodes/20261204_1242_r01_off_line/trace.jsonl` event `eeaf3517910c4cc2afc53f77fc942f35` at `60.17222229199251s`.
Evidence: `episodes/20261204_1242_r01_off_line/trace.jsonl` event `7bd9ed69d57249d2adce067f36fb11c3` at `60.172233993944246s`.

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

### R-11 — Lifecycle telemetry completeness: WARNING
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "blarglike": {"decision_count": 320, "lifecycle_samples": 319, "recovery": null}, "cavebots": {"decision_count": 470, "lifecycle_samples": 469, "recovery": null}, "off_line": {"decision_count": 299, "lifecycle_samples": 298, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 1, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 2, "effective_actions": 1, "physical_inputs": 6, "selected_decisions": 1499}, "blarglike": {"completed_actions": 4, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 5, "effective_actions": 4, "physical_inputs": 11, "selected_decisions": 313}, "cavebots": {"completed_actions": 0, "completed_without_physical_dispatch": null, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": null, "effective_actions": 0, "physical_inputs": null, "selected_decisions": 469}, "off_line": {"completed_actions": 3, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 4, "effective_actions": 3, "physical_inputs": 7, "selected_decisions": 280}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 2585 of 2585 eligible samples. 0 violated the rule.
Value: `{"eligible": 2585, "verified": 2585}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 30 of 30 eligible samples. 0 violated the rule.
Value: `{"eligible": 30, "verified": 30}`

### F6-03 — Macro horizon: NOT_APPLICABLE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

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
Value: `{"missing_specific_reason": 0, "records": 27}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 44, "games": {"asteroid_capitalist": {"count": 28, "median_s": 6.0306675, "p95_s": 12.070712}, "blarglike": {"count": 3, "median_s": 21.234964, "p95_s": 32.306197}, "cavebots": {"count": 8, "median_s": 5.6312075, "p95_s": 20.518005}, "off_line": {"count": 5, "median_s": 5.865155, "p95_s": 20.261219}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 2188, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"20261204_1242_r01_asteroid_capitalist": 19.15154099802021, "20261204_1242_r01_blarglike": 32.13030519295717, "20261204_1242_r01_cavebots": 22.392788847035263, "20261204_1242_r01_off_line": 35.36799160396913}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 62.400/63.800s=0.978 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 93.800/93.800s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6004, "observed_s": 299.6004}, "blarglike": {"fraction": 0.9780471251702578, "lifecycle_s": 63.8003, "observed_s": 62.3997}, "cavebots": {"fraction": 1.0, "lifecycle_s": 93.7998, "observed_s": 93.7998}, "off_line": {"fraction": 0.0, "lifecycle_s": 59.5998, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 55.400/59.600s=0.930 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6004, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 63.8003, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 93.7998, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9295316427236333, "lifecycle_s": 59.5998, "observed_s": 55.3999, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"20261204_1242_r01_asteroid_capitalist": 19.15154099802021, "20261204_1242_r01_blarglike": 32.13030519295717, "20261204_1242_r01_cavebots": 22.392788847035263, "20261204_1242_r01_off_line": 35.36799160396913}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"20261204_1242_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 18.200312822009437, "first_observation_id": "20261204_1242_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.01822828099830076, "provisional_before_first_decision": true, "validated_objective_delay_s": 18.20003986998927}, "20261204_1242_r01_blarglike": {"actionable_guidance_delay_s": 31.40059002500493, "first_observation_id": "20261204_1242_r01_blarglike:0", "objective_request_delay_s": 10.014640730048995, "provisional_before_first_decision": true, "validated_objective_delay_s": 31.40036103397142}, "20261204_1242_r01_cavebots": {"actionable_guidance_delay_s": 20.6011414360255, "first_observation_id": "20261204_1242_r01_cavebots:0", "objective_request_delay_s": 0.008888674026820809, "provisional_before_first_decision": true, "validated_objective_delay_s": 20.600734609994106}, "20261204_1242_r01_off_line": {"actionable_guidance_delay_s": 34.80052639701171, "first_observation_id": "20261204_1242_r01_off_line:0", "objective_request_delay_s": 14.405176553002093, "provisional_before_first_decision": true, "validated_objective_delay_s": 34.80020259798039}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `56ea8c4dfff94bdab63348fb270aae56` at `Nones`.
Evidence: `episodes/20261204_1242_r01_blarglike/trace.jsonl` event `6b1d5d8fb1e14d6298dbc4ad0d2507ee` at `Nones`.
Evidence: `episodes/20261204_1242_r01_cavebots/trace.jsonl` event `03b2d98ed0d4469a9e798e754946d1c4` at `Nones`.
Evidence: `episodes/20261204_1242_r01_off_line/trace.jsonl` event `531eaf8ddc714ef68b91674221c14d2b` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 1814, "association_rate": 0.0, "associations": [{"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "040c3f440f564ed09260e05222343007", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "1926a1d386334c94b5cfc3b5e29a01e2", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "c99393636be14d80a6fb24a99d5c88f4", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "36a2e932c5cb4a798b16ab26ca3ea304", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "77b524d4ed53417790da877d66043bd3", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "a9469a16b2e44002b08e80a4fd6fbfb9", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "eeb645a4caf546ef9cde082b312a321e", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "34bd98d9588b40e8ae96b846b5a2357a", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "20e2f09b1b364d80a2b58f18c6e8529a", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "58f60de2eca8433da05cefba0307f550", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "5871c990cd65469292e5fbd80c8895ad", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "ed4b797958cd44dba52419685a1ab726", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "a528620d8cef46729a35b1c774f31650", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "f3a93f281ebb4b56bebfa4a1dd029f1c", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "1a9e9fb695ba45cda2ad77dfcd56de42", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "2cb1f1abe9bf4361840b9dd7ff743985", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "11ac76c46d3a40baaed7e8ff1164d41f", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "d8e998844186486fb10eaf6c9e7be92f", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "e4d1e7cff77c4a6ba6b498d488d20c28", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "ec556915275b4f2a94b50700c7d98db0", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "d712c4a351624f62a8a0e2a4c7a76e24", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "4f988ad279d54ccb8d283933888726cd", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "262fd814595e4d7f915e884e3a9f4965", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "dc00addc4c7841c09c592c0a0532515b", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "79bc1d371bfe457f8a5305c0bd590669", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "2f4958ee618e4059926c2fa2be79a862", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "ac10c32ce42941658fd40ea9309ad56e", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "d1db0e4006b64d8da4591c5e6f961e91", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "4a3c7705b9e24fe4ac16c0baa1c5b043", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "aa171f4c06f24fa2ba481eadd7b18d76", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "880f93b7bbe648af8c51d76bf2f1c2bb", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}, {"episode_id": "20261204_1242_r01_asteroid_capitalist", "guidance_event_id": "b2af4338dea84a4ba47785146d221dd4", "guidance_request_id": "e7eac3f2e95e45f5a22de06cd19eabb6", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `040c3f440f564ed09260e05222343007` at `18.400852726015728s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `1926a1d386334c94b5cfc3b5e29a01e2` at `18.601777482021134s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `c99393636be14d80a6fb24a99d5c88f4` at `18.800560535979457s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `36a2e932c5cb4a798b16ab26ca3ea304` at `19.00092390802456s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `77b524d4ed53417790da877d66043bd3` at `19.201099446974695s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `a9469a16b2e44002b08e80a4fd6fbfb9` at `19.40064261900261s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `eeb645a4caf546ef9cde082b312a321e` at `19.601281478011515s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `34bd98d9588b40e8ae96b846b5a2357a` at `19.800596039975062s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `20e2f09b1b364d80a2b58f18c6e8529a` at `20.001259795972146s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `58f60de2eca8433da05cefba0307f550` at `20.20052204001695s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `5871c990cd65469292e5fbd80c8895ad` at `20.401424233976286s`.
Evidence: `episodes/20261204_1242_r01_asteroid_capitalist/trace.jsonl` event `ed4b797958cd44dba52419685a1ab726` at `20.600499838008545s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 3/3.
Value: `{"discovery_events": 3, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 3}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 514}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 2, "events": 5199, "malformed": 0, "scene_transitions": 0, "trial_events": 5197}`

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



## Post-run runtime finding

B ended early in three games after a tuple-form objective-indicator region caused tactical prompt construction to raise AttributeError. This was a harness bug, not a model/server failure. The fix accepts list/tuple/mapping region representations and is unit-tested after the run; no gameplay rerun was performed.

Follow-up code correction after this run: selected tactical recommendation provenance is now retained by CPU action trial ID so the authoritative executor can reconcile dispatches after a recommendation is consumed. This is covered by deterministic tests; the saved run metrics are unchanged and live validation remains open.
