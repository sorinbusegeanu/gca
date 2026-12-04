# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.8-C", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: FAIL
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 0/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": false, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 0, "expected": 4, "missing": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "run_id": "20261204_1301_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.008002560819462228, "errors": [], "expected_aggregate": 0.008002560819462228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_current_run", "compatible": false, "reference": "V8.8.8-A"}, {"classification": "incomplete_reference", "compatible": false, "reference": "V8.8.8-B"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 17471, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 12786603, "dropped": 0, "dropped_essential": 0, "events": 7732, "flush_complete": true, "flush_duration_s": 0.0001034039887599647, "instrumentation_overhead_s": 0.35488010005792603, "producer_overhead_s": 0.015032874944154173, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 101, "saturation": 0, "serialization_s": 0.21912889828672633, "total_instrumentation_overhead_s": 0.3699129750020802, "trace_bytes": 12786603, "write_errors": 0, "writer_busy_s": 0.7855777856311761, "writer_terminated": true, "written": 7732}, {"bytes_written": 4076440, "dropped": 0, "dropped_essential": 0, "events": 2688, "flush_complete": true, "flush_duration_s": 6.868899799883366e-05, "instrumentation_overhead_s": 0.11508033878635615, "producer_overhead_s": 0.005517312791198492, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 21, "saturation": 0, "serialization_s": 0.07323005137732252, "total_instrumentation_overhead_s": 0.12059765157755464, "trace_bytes": 4076440, "write_errors": 0, "writer_busy_s": 0.2158190495101735, "writer_terminated": true, "written": 2688}, {"bytes_written": 6849917, "dropped": 0, "dropped_essential": 0, "events": 4199, "flush_complete": true, "flush_duration_s": 7.156498031690717e-05, "instrumentation_overhead_s": 0.19931018573697656, "producer_overhead_s": 0.008146232401486486, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 55, "saturation": 0, "serialization_s": 0.11880127264885232, "total_instrumentation_overhead_s": 0.20745641813846305, "trace_bytes": 6849917, "write_errors": 0, "writer_busy_s": 0.40297841076971963, "writer_terminated": true, "written": 4199}, {"bytes_written": 4767770, "dropped": 0, "dropped_essential": 0, "events": 2848, "flush_complete": true, "flush_duration_s": 6.099400343373418e-05, "instrumentation_overhead_s": 0.11821577150840312, "producer_overhead_s": 0.004834574298001826, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 36, "saturation": 0, "serialization_s": 0.06699820474023, "total_instrumentation_overhead_s": 0.12305034580640495, "trace_bytes": 4767770, "write_errors": 0, "writer_busy_s": 0.17120560014154762, "writer_terminated": true, "written": 2848}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1813, "mean_s": 0.060500439602868175, "p95_s": 0.115801, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1813, "mean_s": 0.009778244201319073, "p95_s": 0.015551, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1674, "mean_s": 0.27042422532111604, "p95_s": 0.3250564076588489, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 115, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0}`

### T-04 — Tactical recommendation age and processing stages: FAIL
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.717722 s; successful requests 318/617; stage samples 1888.
Value: `{"recommendation_age_s": {"count": 316, "max": 0.904225, "mean": 0.636887, "median": 0.63491, "p95": 0.717722, "p99": 0.882979}, "stage_latency_s": {"arbitration_to_dispatch_s": {"count": 1, "max": 0.200983, "mean": 0.200983, "median": 0.200983, "p95": 0.200983, "p99": 0.200983}, "capture_to_arbitration_s": {"count": 316, "max": 0.904225, "mean": 0.636887, "median": 0.63491, "p95": 0.717722, "p99": 0.882979}, "capture_to_completion_s": {"count": 318, "max": 0.742384, "mean": 0.533981, "median": 0.530758, "p95": 0.666283, "p99": 0.703348}, "inference_s": {"count": 318, "max": 0.44001, "mean": 0.375975, "median": 0.374283, "p95": 0.422461, "p99": 0.426049}, "preprocessing_s": {"count": 617, "max": 0.032908, "mean": 0.013662, "median": 0.010519, "p95": 0.025729, "p99": 0.028083}, "queue_wait_s": {"count": 318, "max": 0.196196, "mean": 0.09129, "median": 0.093504, "p95": 0.187567, "p99": 0.193906}}, "submitted": 617, "successful": 318}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 1, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 147, "selected": 111, "visual_view_counts": {"overview": 617}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "20261204_1301_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "761dfb1b142346d9b12fa6266cff4f82"}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "f783fbcdb1c44f19a8778fda0dd9f475"}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "a79ea67c4f7a4b8381dbb68a1521766a"}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "238feaafea2347948e15bb17d3fcc1b4"}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "59161e492d15488d996c67d6991b8f63"}, {"episode_id": "20261204_1301_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "56dcbfa6af1740c0acf88bbe1973d8dd"}, {"episode_id": "20261204_1301_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "5c94e3d1b173419981dfd2122ee19057"}, {"episode_id": "20261204_1301_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "fa84e23a73094f48ad36167bc6fe615c"}, {"episode_id": "20261204_1301_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "da1b053541124b4f823073040bcc6b89"}, {"episode_id": "20261204_1301_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "6bbcae27518e414a8da7bb27e453f27b"}, {"episode_id": "20261204_1301_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ae474d43c4d7487b94c3dd5ae8f6c9b4"}, {"episode_id": "20261204_1301_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "55c1111339e14ccdae26adf934c6382b"}, {"episode_id": "20261204_1301_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "a688a8b170024e0a84ce7aedb54ca42e"}, {"episode_id": "20261204_1301_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "e28ce31bef804f8ca1b470feae84c00b"}], "proposals": 30, "requests": 30, "responses": 30, "unmatched": 14}`
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `8dc102428fde4094b00bd6a373032497` at `157.53628137300257s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `a9c9a7f8980448418a69c3fde8dc9387` at `157.53636819601525s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `01c41f8ae1494617a1f7fa216331e9ec` at `157.5364381580148s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `d00a3ce55e974522811bee9fed09de42` at `157.5365092610009s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `fd84b7a2bf354e2095bf8d31f2f5f100` at `157.53657949302578s`.
Evidence: `episodes/20261204_1301_r01_blarglike/trace.jsonl` event `eb82b86bf3944c579894009f55bf9f47` at `59.516970589000266s`.
Evidence: `episodes/20261204_1301_r01_blarglike/trace.jsonl` event `c9048263c50c4cc193bda64eafd05b79` at `59.51701523299562s`.
Evidence: `episodes/20261204_1301_r01_cavebots/trace.jsonl` event `471e5de95319442d8b6d6c88c05cd268` at `89.63297671300825s`.
Evidence: `episodes/20261204_1301_r01_cavebots/trace.jsonl` event `428b80de07104086befdce213ee54b70` at `89.63304526201682s`.
Evidence: `episodes/20261204_1301_r01_cavebots/trace.jsonl` event `a783600d5b7043ffa98454028bff7cd4` at `89.6331179580302s`.
Evidence: `episodes/20261204_1301_r01_off_line/trace.jsonl` event `4bcaac8a9ac54f509f7dd9db81911171` at `59.304026018013246s`.
Evidence: `episodes/20261204_1301_r01_off_line/trace.jsonl` event `4f7ddd51e1104a9a84cc100215fe8953` at `59.304037028050516s`.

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
Value: `{"asteroid_capitalist": {"decision_count": 784, "lifecycle_samples": 783, "recovery": null}, "blarglike": {"decision_count": 295, "lifecycle_samples": 294, "recovery": null}, "cavebots": {"decision_count": 440, "lifecycle_samples": 439, "recovery": null}, "off_line": {"decision_count": 294, "lifecycle_samples": 293, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 1, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 3, "effective_actions": 1, "physical_inputs": 9, "selected_decisions": 783}, "blarglike": {"completed_actions": 3, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 4, "effective_actions": 3, "physical_inputs": 9, "selected_decisions": 288}, "cavebots": {"completed_actions": 0, "completed_without_physical_dispatch": null, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": null, "effective_actions": 0, "physical_inputs": null, "selected_decisions": 439}, "off_line": {"completed_actions": 3, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 4, "effective_actions": 3, "physical_inputs": 9, "selected_decisions": 275}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 1809 of 1809 eligible samples. 0 violated the rule.
Value: `{"eligible": 1809, "verified": 1809}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 16 of 16 eligible samples. 0 violated the rule.
Value: `{"eligible": 16, "verified": 16}`

### F6-03 — Macro horizon: NOT_APPLICABLE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 7 of 7 eligible samples. 0 violated the rule.
Value: `{"eligible": 7, "verified": 7}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 16}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 30, "games": {"asteroid_capitalist": {"count": 14, "median_s": 5.863099, "p95_s": 21.162875}, "blarglike": {"count": 3, "median_s": 22.177844, "p95_s": 26.577023}, "cavebots": {"count": 8, "median_s": 6.6362645, "p95_s": 18.526619}, "off_line": {"count": 5, "median_s": 7.523543, "p95_s": 20.476852}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 1413, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"20261204_1301_r01_asteroid_capitalist": 22.08315046597272, "20261204_1301_r01_blarglike": 32.909927394008264, "20261204_1301_r01_cavebots": 20.415845237032045, "20261204_1301_r01_off_line": 35.573765261040535}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 156.599/156.599s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 57.400/58.801s=0.976 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 87.799/87.799s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 156.5991, "observed_s": 156.5991}, "blarglike": {"fraction": 0.9761856981537665, "lifecycle_s": 58.800799999999995, "observed_s": 57.400499999999994}, "cavebots": {"fraction": 1.0, "lifecycle_s": 87.7987, "observed_s": 87.7987}, "off_line": {"fraction": 0.0, "lifecycle_s": 58.60060000000001, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 54.400/58.601s=0.928 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 156.5991, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 58.800799999999995, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 87.7987, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9283147271529643, "lifecycle_s": 58.60060000000001, "observed_s": 54.399800000000006, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"20261204_1301_r01_asteroid_capitalist": 22.08315046597272, "20261204_1301_r01_blarglike": 32.909927394008264, "20261204_1301_r01_cavebots": 20.415845237032045, "20261204_1301_r01_off_line": 35.573765261040535}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"20261204_1301_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 21.20049514900893, "first_observation_id": "20261204_1301_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.020866807957645506, "provisional_before_first_decision": true, "validated_objective_delay_s": 21.200164616981056}, "20261204_1301_r01_blarglike": {"actionable_guidance_delay_s": 32.20038284204202, "first_observation_id": "20261204_1301_r01_blarglike:0", "objective_request_delay_s": 10.009886101994198, "provisional_before_first_decision": true, "validated_objective_delay_s": 32.200121269968804}, "20261204_1301_r01_cavebots": {"actionable_guidance_delay_s": 18.599239000992384, "first_observation_id": "20261204_1301_r01_cavebots:0", "objective_request_delay_s": 0.00916339800460264, "provisional_before_first_decision": true, "validated_objective_delay_s": 18.599004762014374}, "20261204_1301_r01_off_line": {"actionable_guidance_delay_s": 35.00118718401063, "first_observation_id": "20261204_1301_r01_off_line:0", "objective_request_delay_s": 14.405883622996043, "provisional_before_first_decision": true, "validated_objective_delay_s": 35.000997367023956}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `104e905e2deb4c6fa6d3883823f3d1d4` at `Nones`.
Evidence: `episodes/20261204_1301_r01_blarglike/trace.jsonl` event `3376abbc301c457a8d110292692201d2` at `Nones`.
Evidence: `episodes/20261204_1301_r01_cavebots/trace.jsonl` event `fa6dbaa32d3e46719048feb5d746d0ba` at `Nones`.
Evidence: `episodes/20261204_1301_r01_off_line/trace.jsonl` event `4617d1af5c5b4a6ab1c6cd87a9ad1dc8` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 1062, "association_rate": 0.0, "associations": [{"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "d2c66d8d5e204cea836774ce7748cb2e", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "ef021b1f7c984ee8a755433435d39917", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "997ce662504f4a6ca3285891e9d28633", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "30627e661f8e4eb4ad4b5d5cec51039f", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "927ad3f4574b4b6b8a58ca50da574e60", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "142de83a3e71432b94a0dab1191dfd76", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "fe966ef9d200422396a3ddf3f7772643", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "5f5cef0d760c4debbe7ad82cef2285c7", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "cd59ccf21a5d48a78dbe9f72a92c4868", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "214d43abfdcf4eaea9c2a52bf47706a8", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "36c66bad94b24719b16f5e5c7e7175a9", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "088733529d1144af8da5410665cc9e92", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "5135629f74b845658088279da75be7bd", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "11f2cf5014b645b19afdf31036ad18e4", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "2d4c1f0a0ecb428aac277825f6ae26d5", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "8e72447121e240b7b222339372131efa", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "c7280f59961b4dd6be658a3b8756d7ba", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "45cfe5687a76448a9f4838e020e48975", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "c94f4ce414624e74a8e7bedcc604bc39", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "ce5ca4b61ec24b8fb2928b4182f8d23b", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "ff0e4f5a22284fd9beb3a4dadd7c0ae5", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "ad13f2823e4f45f0a35e8010db7b9145", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "94185bddc96649eb9c43727bb2888f06", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "25ec675816ca4e5394bddd219bdcd022", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "2edafeb6a33d44d8a5ed1dd023cbcf14", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "bff1ebdf54654939b6f397ce91def4fd", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "a007ff9d07174ad19e1a24a353e5234a", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "7eafb1cfc9ce4dc0bbdff3bb65787883", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "fd24258187b04a77acae20b044591da8", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "94b5a743acb8440a93df7715475cbd2a", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "9f75e93bd56f491389e72b22c7913994", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}, {"episode_id": "20261204_1301_r01_asteroid_capitalist", "guidance_event_id": "9068d0cc8018441ba812944b24315a87", "guidance_request_id": "11316138832a45f2b16a880a08f76375", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `d2c66d8d5e204cea836774ce7748cb2e` at `21.40118440700462s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `ef021b1f7c984ee8a755433435d39917` at `21.600843861000612s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `997ce662504f4a6ca3285891e9d28633` at `21.802218869968783s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `30627e661f8e4eb4ad4b5d5cec51039f` at `22.000555487989914s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `927ad3f4574b4b6b8a58ca50da574e60` at `22.200739346968476s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `142de83a3e71432b94a0dab1191dfd76` at `22.400451659981627s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `fe966ef9d200422396a3ddf3f7772643` at `22.60103868698934s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `5f5cef0d760c4debbe7ad82cef2285c7` at `22.801067775988486s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `cd59ccf21a5d48a78dbe9f72a92c4868` at `23.002273996011354s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `214d43abfdcf4eaea9c2a52bf47706a8` at `23.20114634098718s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `36c66bad94b24719b16f5e5c7e7175a9` at `23.40115089196479s`.
Evidence: `episodes/20261204_1301_r01_asteroid_capitalist/trace.jsonl` event `088733529d1144af8da5410665cc9e92` at `23.600625427963678s`.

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
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 361}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 40, "events": 3661, "malformed": 0, "scene_transitions": 0, "trial_events": 3621}`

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

C ended early in all four games after a tuple-form objective-indicator region caused tactical prompt construction to raise AttributeError. This was a harness bug, not a model/server failure. The fix accepts list/tuple/mapping region representations and is unit-tested after the run; no gameplay rerun was performed.

Follow-up code correction after this run: selected tactical recommendation provenance is now retained by CPU action trial ID so the authoritative executor can reconcile dispatches after a recommendation is consumed. This is covered by deterministic tests; the saved run metrics are unchanged and live validation remains open.
