# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E08", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: FAIL
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 0/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": false, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 0, "expected": 4, "missing": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "run_id": "V889E08-20261204T234159Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.01953003029781961, "errors": [], "expected_aggregate": 0.01953003029781961, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_reference", "compatible": false, "reference": "V8.8.9-E07"}, {"classification": "incomplete_current_run", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6424, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 2380275, "dropped": 0, "dropped_essential": 0, "events": 1135, "flush_complete": true, "flush_duration_s": 9.478902211412787e-05, "instrumentation_overhead_s": 0.05145297048147768, "producer_overhead_s": 0.003741258231457323, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 12, "saturation": 0, "serialization_s": 0.03516549873165786, "total_instrumentation_overhead_s": 0.055194228712935, "trace_bytes": 2380275, "write_errors": 0, "writer_busy_s": 0.08609717292711139, "writer_terminated": true, "written": 1135}, {"bytes_written": 4551103, "dropped": 0, "dropped_essential": 0, "events": 2404, "flush_complete": true, "flush_duration_s": 5.962199065834284e-05, "instrumentation_overhead_s": 0.10065097565529868, "producer_overhead_s": 0.007326718128751963, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 21, "saturation": 0, "serialization_s": 0.0704319883370772, "total_instrumentation_overhead_s": 0.10797769378405064, "trace_bytes": 4551103, "write_errors": 0, "writer_busy_s": 0.17801547760609537, "writer_terminated": true, "written": 2404}, {"bytes_written": 2896571, "dropped": 0, "dropped_essential": 0, "events": 1425, "flush_complete": true, "flush_duration_s": 6.334896897897124e-05, "instrumentation_overhead_s": 0.06850301538361236, "producer_overhead_s": 0.004798376350663602, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 12, "saturation": 0, "serialization_s": 0.048117034952156246, "total_instrumentation_overhead_s": 0.07330139173427597, "trace_bytes": 2896571, "write_errors": 0, "writer_busy_s": 0.12856821733294055, "writer_terminated": true, "written": 1425}, {"bytes_written": 2836549, "dropped": 0, "dropped_essential": 0, "events": 1456, "flush_complete": true, "flush_duration_s": 7.544097024947405e-05, "instrumentation_overhead_s": 0.06619348528329283, "producer_overhead_s": 0.0039595061098225415, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 16, "saturation": 0, "serialization_s": 0.03732624679105356, "total_instrumentation_overhead_s": 0.07015299139311537, "trace_bytes": 2836549, "write_errors": 0, "writer_busy_s": 0.10037981776986271, "writer_terminated": true, "written": 1456}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 930, "mean_s": 0.05762306666666667, "p95_s": 0.100554, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 930, "mean_s": 0.006772752682743787, "p95_s": 0.013902, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 682, "mean_s": 0.26722275382324323, "p95_s": 0.3095067717367783, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 4, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure or response parsing failure occurred during gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 1, "parse_failures": 1, "post_episode_parse_failures": 0}`
Evidence: `episodes/V889E08-20261204T234159Z_r01_off_line/trace.jsonl` event `13c2b6196b3e48fa9e6414ccbda3e69b` at `49.57533160998719s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "62b93e27c74b43d6bba11154fb70aa90"}, {"episode_id": "V889E08-20261204T234159Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "8eaf0dbb829041e19ec907da58af3e1c"}, {"episode_id": "V889E08-20261204T234159Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "cd301da16e744120b1c1294027fac7f0"}, {"episode_id": "V889E08-20261204T234159Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "3da2afbeb42d463f85944d6f765e7346"}, {"episode_id": "V889E08-20261204T234159Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "dbfd6780b6564e579eb7cdea47df97c1"}, {"episode_id": "V889E08-20261204T234159Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b9af750e66134f8e94e6955aa6a226a6"}, {"episode_id": "V889E08-20261204T234159Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "c8518952617f4054bdb5c07eaadea56f"}], "proposals": 11, "requests": 12, "responses": 12, "unmatched": 7}`
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `3f596f998ec94c868b70206490edccf2` at `31.70032480894588s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_blarglike/trace.jsonl` event `b6494f2d4fa944cb9caabacfe9119ff0` at `65.93787558696931s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_blarglike/trace.jsonl` event `dfe241b054ac4c8ea16c2e01197122d9` at `65.9379222249845s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_cavebots/trace.jsonl` event `bee2b0c8c19147b39c65ce750cea8ffd` at `41.991770581982564s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_off_line/trace.jsonl` event `a4897f0f1a0e4803b2587228690faf24` at `49.57557507697493s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_off_line/trace.jsonl` event `e0c6aa2bc5a5473485439afd68e24b04` at `49.57563450897578s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_off_line/trace.jsonl` event `46caa5c520184949afc33e1d1aa76fae` at `49.57565860397881s`.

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

### R-11 — Lifecycle telemetry completeness: WARNING
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 155, "lifecycle_samples": 154, "recovery": null}, "blarglike": {"decision_count": 327, "lifecycle_samples": 326, "recovery": null}, "cavebots": {"decision_count": 202, "lifecycle_samples": 201, "recovery": null}, "off_line": {"decision_count": 246, "lifecycle_samples": 245, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 62, "completed_without_physical_dispatch": 0, "cpu_opportunities": 152, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 71, "effective_actions": 62, "physical_inputs": 170, "selected_decisions": 152}, "blarglike": {"completed_actions": 135, "completed_without_physical_dispatch": 0, "cpu_opportunities": 320, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 136, "effective_actions": 135, "physical_inputs": 273, "selected_decisions": 320}, "cavebots": {"completed_actions": 60, "completed_without_physical_dispatch": 0, "cpu_opportunities": 199, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 90, "effective_actions": 60, "physical_inputs": 182, "selected_decisions": 199}, "off_line": {"completed_actions": 47, "completed_without_physical_dispatch": 0, "cpu_opportunities": 227, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 47, "effective_actions": 47, "physical_inputs": 213, "selected_decisions": 227}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5542521994134897, "execution_states": {"cancelled": 378, "completed": 304}, "terminal_executions": 682}`
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `adc7ad27afd24788b907492e5c6ca106` at `1.692733761970885s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `556360add54c4ce48076ec4c5f5cb17e` at `1.7034842819557525s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `063790a445e84780b9594aa186187f10` at `2.0911569909658283s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `403fbca289724d04b5a9e5f1fe798e2b` at `2.1014080029563047s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `01ac067fb0c742d9846add150e5e2273` at `2.4917794229695573s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `e8278a47af2548a98a001320c09f9f11` at `2.5047932459856384s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `adc072e4f487433babe258a5c43f52e8` at `2.904836979985703s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `c82270c45b6c4baa9622c733486039cd` at `2.915080827951897s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `de071d1803844fceab2b71d34d2e24ac` at `3.2985139819793403s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `347d81d37c3644ab8bfe19bc9f7f5fe1` at `3.3094250439899042s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `127afdf1d57e4de8a69714bb608431dd` at `3.6910065679694526s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `776219fd0d4a4502a1ce9215c4e0895f` at `3.7054591850028373s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 926 of 926 eligible samples. 0 violated the rule.
Value: `{"eligible": 926, "verified": 926}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 4 of 4 eligible samples. 0 violated the rule.
Value: `{"eligible": 4, "verified": 4}`

### F6-03 — Macro horizon: NOT_APPLICABLE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 251 of 251 eligible samples. 0 violated the rule.
Value: `{"eligible": 251, "verified": 251}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 3}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 12, "games": {"asteroid_capitalist": {"count": 2, "median_s": 15.3500105, "p95_s": 16.53474}, "blarglike": {"count": 3, "median_s": 20.664705, "p95_s": 34.283007}, "cavebots": {"count": 2, "median_s": 19.938033, "p95_s": 23.211334}, "off_line": {"count": 5, "median_s": 5.150873, "p95_s": 19.507525}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 530, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889E08-20261204T234159Z_r01_asteroid_capitalist": 17.490620425960515, "V889E08-20261204T234159Z_r01_blarglike": 31.531607482989784, "V889E08-20261204T234159Z_r01_cavebots": 18.57799568399787, "V889E08-20261204T234159Z_r01_off_line": 24.77109738101717}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 30.800/30.800s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 63.800/65.199s=0.979 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 40.200/40.200s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 30.8005, "observed_s": 30.8005}, "blarglike": {"fraction": 0.9785289435178851, "lifecycle_s": 65.19940000000001, "observed_s": 63.79950000000001}, "cavebots": {"fraction": 1.0, "lifecycle_s": 40.1998, "observed_s": 40.1998}, "off_line": {"fraction": 0.0, "lifecycle_s": 48.9993, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 44.800/48.999s=0.914 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 30.8005, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 65.19940000000001, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 40.1998, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9142967348513142, "lifecycle_s": 48.9993, "observed_s": 44.7999, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889E08-20261204T234159Z_r01_asteroid_capitalist": 17.490620425960515, "V889E08-20261204T234159Z_r01_blarglike": 31.531607482989784, "V889E08-20261204T234159Z_r01_cavebots": 18.57799568399787, "V889E08-20261204T234159Z_r01_off_line": 24.77109738101717}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889E08-20261204T234159Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 16.60064079298172, "first_observation_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.015654874965548515, "provisional_before_first_decision": true, "validated_objective_delay_s": 16.600412364001386}, "V889E08-20261204T234159Z_r01_blarglike": {"actionable_guidance_delay_s": 30.800623484014068, "first_observation_id": "V889E08-20261204T234159Z_r01_blarglike:0", "objective_request_delay_s": 10.008724946004804, "provisional_before_first_decision": true, "validated_objective_delay_s": 30.800384294998366}, "V889E08-20261204T234159Z_r01_cavebots": {"actionable_guidance_delay_s": 16.800090732984245, "first_observation_id": "V889E08-20261204T234159Z_r01_cavebots:0", "objective_request_delay_s": 0.00996111601125449, "provisional_before_first_decision": true, "validated_objective_delay_s": 16.79980981600238}, "V889E08-20261204T234159Z_r01_off_line": {"actionable_guidance_delay_s": 24.2005427700351, "first_observation_id": "V889E08-20261204T234159Z_r01_off_line:0", "objective_request_delay_s": 4.602869042020757, "provisional_before_first_decision": true, "validated_objective_delay_s": 24.200331784028094}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `d0376669f4524facb2b8eb283bfc0843` at `Nones`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_blarglike/trace.jsonl` event `e8a3db6b48024ff2bb3993e88986c665` at `Nones`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_cavebots/trace.jsonl` event `4afd4ae16f2c49679a2d72c74959fd21` at `Nones`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_off_line/trace.jsonl` event `72b1c90b4fdf40deaf504278aeb0b4d6` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 231, "association_rate": 0.0, "associations": [{"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "6439c0110f474d43bb22bb1851e9f9e9", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "21fd43ac27dd4aae929671f5650e0841", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "78d5e9c0fce043c79f2adc216e854097", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "15fe4fef813a438f9a66c03340470c97", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "60229c9c3e6f438a9adffb6b28ae99f2", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "abfcf52e3a63448ea50e01d689e54d88", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "c481491b6dfd4d6aae9e3714a59db59d", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "78789f8c0f61461ea8f4d69bcdcabd43", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "1fc9251d67b94ca9ac5e86440c57c4a6", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "f8cfaec79d24418b8dadd5b5cc9062b1", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "9b979043006a4d6b8ad8eadeb8868c29", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "eb8ea7fc88c64e05b90162244199b29f", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "d7feaa37606c4997b994c801408d650b", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "53d0488715d24a30a7db8adbe2f55251", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "c726932be6f24b2cb763bf743a6a1aa9", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "8b8abbca836540f081f458be7b97715e", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "6fe26208f96f4b668f2ad023a0081621", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "4df98e73231f41c6a9c9347542f2ce9b", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "928ed9885b054cd0b8dae28c12af4eb4", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "993cca04532c47e593cec7f5eb74c31c", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "a219127aea54499981389ddef6c947d0", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "125da2e602744961b66fb819c519f24a", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "41f2b2da680d49a4bbc9687e016522bf", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "fb31718664864d26810c08bb702e7a4f", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "a294f7728c504b18838fa0c4f63fe97b", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "8028719cdd434da2bb09bde320a4b7cb", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "3179778984764cf08d4a10c71c159913", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "5ae275eae0a547548f77493003e48f4b", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "7a99ac380d8e4a63b6915674188ef47c", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "2fd822f7a8d444c2b020308a82b5eff3", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "34a10c28c3244f36ab339b856a15a610", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}, {"episode_id": "V889E08-20261204T234159Z_r01_asteroid_capitalist", "guidance_event_id": "002573fc69d545d99c4c12e49c95c619", "guidance_request_id": "18181e8b9f1441848011353109b4456f", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `6439c0110f474d43bb22bb1851e9f9e9` at `16.80070144199999s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `21fd43ac27dd4aae929671f5650e0841` at `17.000551818986423s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `78d5e9c0fce043c79f2adc216e854097` at `17.20063579501584s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `15fe4fef813a438f9a66c03340470c97` at `17.40102502400987s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `60229c9c3e6f438a9adffb6b28ae99f2` at `17.601586707984097s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `abfcf52e3a63448ea50e01d689e54d88` at `17.801876450015698s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `c481491b6dfd4d6aae9e3714a59db59d` at `18.00104874302633s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `78789f8c0f61461ea8f4d69bcdcabd43` at `18.200966407021042s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `1fc9251d67b94ca9ac5e86440c57c4a6` at `18.40085271099815s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `f8cfaec79d24418b8dadd5b5cc9062b1` at `18.601315279025584s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `9b979043006a4d6b8ad8eadeb8868c29` at `18.801895507029258s`.
Evidence: `episodes/V889E08-20261204T234159Z_r01_asteroid_capitalist/trace.jsonl` event `eb8ea7fc88c64e05b90162244199b29f` at `19.00058833899675s`.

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
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 185}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 33, "events": 839, "malformed": 0, "scene_transitions": 0, "trial_events": 806}`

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
| B-02 | Game and episode coverage | Covered | B-02 | FAIL |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | PASS |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


