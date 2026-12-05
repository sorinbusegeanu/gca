# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E13", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: FAIL
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": false, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 1, "expected": 4, "missing": ["asteroid_capitalist", "blarglike", "off_line"], "run_id": "V889E13-20261205T002515Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.036387977486128896, "errors": [], "expected_aggregate": 0.036387977486128896, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_reference", "compatible": false, "reference": "V8.8.9-E12"}, {"classification": "incomplete_current_run", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 23130, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 3815732, "dropped": 0, "dropped_essential": 0, "events": 1700, "flush_complete": true, "flush_duration_s": 9.277404751628637e-05, "instrumentation_overhead_s": 0.09138763719238341, "producer_overhead_s": 0.004524107265751809, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.05813045444665477, "total_instrumentation_overhead_s": 0.09591174445813522, "trace_bytes": 3815732, "write_errors": 0, "writer_busy_s": 0.1777448084903881, "writer_terminated": true, "written": 1700}, {"bytes_written": 6319090, "dropped": 0, "dropped_essential": 0, "events": 3345, "flush_complete": true, "flush_duration_s": 6.569299148395658e-05, "instrumentation_overhead_s": 0.1508192999754101, "producer_overhead_s": 0.008041983121074736, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 21, "saturation": 0, "serialization_s": 0.09953706437954679, "total_instrumentation_overhead_s": 0.15886128309648484, "trace_bytes": 6319090, "write_errors": 0, "writer_busy_s": 0.28971638897201046, "writer_terminated": true, "written": 3345}, {"bytes_written": 32053952, "dropped": 0, "dropped_essential": 0, "events": 15403, "flush_complete": true, "flush_duration_s": 4.861201159656048e-05, "instrumentation_overhead_s": 0.8349794553942047, "producer_overhead_s": 0.034797942207660526, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 218, "saturation": 0, "serialization_s": 0.510776741837617, "total_instrumentation_overhead_s": 0.8697773976018652, "trace_bytes": 32053952, "write_errors": 0, "writer_busy_s": 1.8265399116207846, "writer_terminated": true, "written": 15403}, {"bytes_written": 5810065, "dropped": 0, "dropped_essential": 0, "events": 2678, "flush_complete": true, "flush_duration_s": 5.575496470555663e-05, "instrumentation_overhead_s": 0.12754684255924076, "producer_overhead_s": 0.005318343290127814, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 45, "saturation": 0, "serialization_s": 0.07031152956187725, "total_instrumentation_overhead_s": 0.13286518584936857, "trace_bytes": 5810065, "write_errors": 0, "writer_busy_s": 0.18379563849885017, "writer_terminated": true, "written": 2678}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2371, "mean_s": 0.05584458203289751, "p95_s": 0.096324, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2371, "mean_s": 0.009259510895405517, "p95_s": 0.019911, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1784, "mean_s": 0.26813467949374464, "p95_s": 0.3087314016302116, "threshold_s": 2.0}`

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

### T-04 — Tactical recommendation age and processing stages: WARNING
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is unavailable s; successful requests 0/1185; stage samples 1185.
Value: `{"recommendation_age_s": {"count": 0, "max": null, "mean": null, "median": null, "p95": null, "p99": null}, "stage_latency_s": {"arbitration_to_dispatch_s": {"count": 0, "max": null, "mean": null, "median": null, "p95": null, "p99": null}, "capture_to_arbitration_s": {"count": 0, "max": null, "mean": null, "median": null, "p95": null, "p99": null}, "capture_to_completion_s": {"count": 0, "max": null, "mean": null, "median": null, "p95": null, "p99": null}, "inference_s": {"count": 0, "max": null, "mean": null, "median": null, "p95": null, "p99": null}, "preprocessing_s": {"count": 1185, "max": 0.019549, "mean": 0.012296, "median": 0.013283, "p95": 0.017438, "p99": 0.018659}, "queue_wait_s": {"count": 0, "max": null, "mean": null, "median": null, "p95": null, "p99": null}}, "submitted": 1185, "successful": 0}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 0, "selected": 0, "visual_view_counts": {"overview": 1185}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "527f46cc65e64effa00837d8aeb392ec"}, {"episode_id": "V889E13-20261205T002515Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "f19314cc3cd34a488e4634dc7f496c9c"}, {"episode_id": "V889E13-20261205T002515Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "742fcb6201a341268da60b84028fb625"}, {"episode_id": "V889E13-20261205T002515Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "d6e4123551ed4753919385167a7f2c8e"}, {"episode_id": "V889E13-20261205T002515Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "8b0cc6e8201547c29e5f5138c121114d"}, {"episode_id": "V889E13-20261205T002515Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "541c738d34ec43bcab59d9f80efd113d"}, {"episode_id": "V889E13-20261205T002515Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "9615a26319b74b40baf2fb0ca20789e0"}, {"episode_id": "V889E13-20261205T002515Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "299ff2feae5e4c679aaa7fc168a6219e"}, {"episode_id": "V889E13-20261205T002515Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "74a6e89e8bc94b7392ad9d0923e695bb"}, {"episode_id": "V889E13-20261205T002515Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "4166a038702141ac9dbe07cbe2ba37c3"}, {"episode_id": "V889E13-20261205T002515Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "13e55c120ddf4a9eabf65a6b4bca494a"}, {"episode_id": "V889E13-20261205T002515Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "6dc4b206420b4a748f21dd079fa37b26"}, {"episode_id": "V889E13-20261205T002515Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "be6ae366466042c69fa0e21a74394ccd"}, {"episode_id": "V889E13-20261205T002515Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "720a47916b3947599189dfe789e33740"}], "proposals": 39, "requests": 39, "responses": 39, "unmatched": 14}`
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `7b19511a2854436a81b9f63713326000` at `36.889055115985684s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_blarglike/trace.jsonl` event `a852a87c5c604b32abcb61c70b615c19` at `72.72117788600735s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_blarglike/trace.jsonl` event `f3edbbab5f214302a0cf1c4e26bd4acf` at `72.72123082599137s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_cavebots/trace.jsonl` event `c9425dca270a499bbfeee4e59b97cb75` at `301.6692122420063s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_cavebots/trace.jsonl` event `17bee63368364df0a5d89b6504fcdf17` at `301.6692804999766s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_cavebots/trace.jsonl` event `2a58b4328a374459a1b171cf10ff252c` at `301.66933592403075s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_cavebots/trace.jsonl` event `99249c6a7e0f4ea9ac38c33e42490beb` at `301.66939198900945s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_cavebots/trace.jsonl` event `5f31428392444ee9b7ae6197ae1765b6` at `301.6694475740078s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_cavebots/trace.jsonl` event `e7c5f05bb01f40af8026fc2141b9f8d9` at `301.66974451200804s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_off_line/trace.jsonl` event `d1a8d59ed8184463bb89a05cda90366b` at `66.37499738601036s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_off_line/trace.jsonl` event `a0b167cd36044059a500a14ddd308535` at `66.37500886799535s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_off_line/trace.jsonl` event `09f7980e50dd4cc0a6bf94435268df4c` at `66.37504190002801s`.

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
Value: `{"asteroid_capitalist": {"decision_count": 181, "lifecycle_samples": 180, "recovery": null}, "blarglike": {"decision_count": 361, "lifecycle_samples": 360, "recovery": null}, "cavebots": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "off_line": {"decision_count": 330, "lifecycle_samples": 329, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 73, "completed_without_physical_dispatch": 0, "cpu_opportunities": 178, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 89, "effective_actions": 73, "physical_inputs": 204, "selected_decisions": 178}, "blarglike": {"completed_actions": 151, "completed_without_physical_dispatch": 0, "cpu_opportunities": 354, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 152, "effective_actions": 151, "physical_inputs": 305, "selected_decisions": 354}, "cavebots": {"completed_actions": 452, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1497, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 623, "effective_actions": 452, "physical_inputs": 1416, "selected_decisions": 1497}, "off_line": {"completed_actions": 66, "completed_without_physical_dispatch": 0, "cpu_opportunities": 311, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 66, "effective_actions": 66, "physical_inputs": 318, "selected_decisions": 311}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5840807174887892, "execution_states": {"cancelled": 1042, "completed": 742}, "terminal_executions": 1784}`
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `75f132fb2d3c4c969c44525a169e0665` at `1.6728201970108785s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `77bca27260034e99a005985cff905e48` at `1.6859800349920988s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `0d4b466a58e24b428045833ed40329ee` at `2.078096513985656s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `cbcd7bc9a1cf4d8194eefa10d1715cba` at `2.08811497798888s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `44591378a5054361a96cf5b2557b621f` at `2.4966430549975485s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `2425380f83d144bd97dd4eed722487d5` at `2.5094649069942534s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `50ad4f83afe146f293bc0f95f779d7ad` at `2.87723228399409s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `1770d01c72274d74a57401386d9fb304` at `2.891801279038191s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `35df26da9727429f99f8f2f5b98a70bd` at `3.2712216330110095s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `b1b73617146440a1987d87c5d2173fd8` at `3.2859109740238637s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `ebf5336e3ac647d584499167b2bc8887` at `3.671745349012781s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `1bfd75dce0a247409550f0597234a14e` at `3.685700350033585s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 2368 of 2368 eligible samples. 0 violated the rule.
Value: `{"eligible": 2368, "verified": 2368}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 25 of 25 eligible samples. 0 violated the rule.
Value: `{"eligible": 25, "verified": 25}`

### F6-03 — Macro horizon: NOT_APPLICABLE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 609 of 609 eligible samples. 0 violated the rule.
Value: `{"eligible": 609, "verified": 609}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 25}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 39, "games": {"asteroid_capitalist": {"count": 2, "median_s": 17.906643000000003, "p95_s": 20.755687}, "blarglike": {"count": 3, "median_s": 24.562548, "p95_s": 37.043067}, "cavebots": {"count": 28, "median_s": 7.018442, "p95_s": 14.302325}, "off_line": {"count": 6, "median_s": 6.0053885000000005, "p95_s": 20.451619}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 1971, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889E13-20261205T002515Z_r01_asteroid_capitalist": 21.671709485992324, "V889E13-20261205T002515Z_r01_blarglike": 35.51355821901234, "V889E13-20261205T002515Z_r01_cavebots": 19.265424226003233, "V889E13-20261205T002515Z_r01_off_line": 35.37121452798601}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 36.000/36.000s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 70.600/72.000s=0.981 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 36.0001, "observed_s": 36.0001}, "blarglike": {"fraction": 0.9805610031166839, "lifecycle_s": 71.9996, "observed_s": 70.6}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.60020000000003, "observed_s": 299.60020000000003}, "off_line": {"fraction": 0.0, "lifecycle_s": 65.8004, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 61.600/65.800s=0.936 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 36.0001, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 71.9996, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60020000000003, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9361675612914208, "lifecycle_s": 65.8004, "observed_s": 61.6002, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889E13-20261205T002515Z_r01_asteroid_capitalist": 21.671709485992324, "V889E13-20261205T002515Z_r01_blarglike": 35.51355821901234, "V889E13-20261205T002515Z_r01_cavebots": 19.265424226003233, "V889E13-20261205T002515Z_r01_off_line": 35.37121452798601}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889E13-20261205T002515Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 20.801092142995913, "first_observation_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.01517744897864759, "provisional_before_first_decision": true, "validated_objective_delay_s": 20.80080355895916}, "V889E13-20261205T002515Z_r01_blarglike": {"actionable_guidance_delay_s": 34.799681029981, "first_observation_id": "V889E13-20261205T002515Z_r01_blarglike:0", "objective_request_delay_s": 10.20921828597784, "provisional_before_first_decision": true, "validated_objective_delay_s": 34.79944270197302}, "V889E13-20261205T002515Z_r01_cavebots": {"actionable_guidance_delay_s": 17.40129304700531, "first_observation_id": "V889E13-20261205T002515Z_r01_cavebots:0", "objective_request_delay_s": 0.011186840012669563, "provisional_before_first_decision": true, "validated_objective_delay_s": 17.401089243998285}, "V889E13-20261205T002515Z_r01_off_line": {"actionable_guidance_delay_s": 34.80089836003026, "first_observation_id": "V889E13-20261205T002515Z_r01_off_line:0", "objective_request_delay_s": 14.20501262601465, "provisional_before_first_decision": true, "validated_objective_delay_s": 34.800660703971516}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `66ba292bfe5547ac978d9a4ad828650b` at `Nones`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_blarglike/trace.jsonl` event `b6513a533b774e479e4de6de42d4dd92` at `Nones`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_cavebots/trace.jsonl` event `53b1b615018e4794b02ba226b07a33df` at `Nones`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_off_line/trace.jsonl` event `b110c8f141cf49dfa7ddf8a4817607bf` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 1525, "association_rate": 0.0, "associations": [{"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "18b5d982efce42bdad09a39fd1932ea1", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "3b45d6ef31fa4524b963516dae841045", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "5e955047d4464aefb068eeab750b3dcc", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "b4dff9d97ff64875bd0e8a1a41c3ff7a", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "926665daaedf4745bc5a4774a19060c0", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "c1db86d24d9f4343a3c83c0ff6b95dd4", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "ab263a1edd954ac4babf2f4e5550261c", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "ce7c01dd5c1147bf85c1411679805b66", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "025714e325ff47aaa948e23f33858c6d", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "3b7746e832d44931b88eaade5da30635", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "196f72ccce354e39b861f0586583595b", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "0fd1b8f108b04a64910c429b573c8481", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "7f230bd6c74d4f0e8c6ea3f109225428", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "7f1c5034489d4c55a5ca111288e5b629", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "9a3a3fc412ee430aafc12e60524f54e3", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "981b7d5832d94055ab75eaf46db8ea54", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "c5a54db7ae384654b9aee3059a934ece", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "ee92317679804af0a0884d1aefff40ca", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "515d0dd44aaa4b348d325cd2892499ae", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "4f6e25d400344f8db12dd1a3338856a2", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "2c04a3e6fc344331920c3fd5476034da", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "d33e4bbea8224e7f9a2c267704b44927", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "39490ad72f4e4c838b14729548e2b273", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "32c5fbf97da3423d84f51c19bab7770a", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "8dd9f7ae04ef4001a9dced310049a349", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "2451602b7c1c41468737be0f69bca02e", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "712295edfa404ad6a681b823fe12b699", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "b9a490c38abf47638f7d62ef95e03c1f", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "068ffae57d9a4a9e91f2352417bccf57", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "0503542da2f047c882464b7a029ea740", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "09fb033b0d924e5dac1ed7673a44ffad", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}, {"episode_id": "V889E13-20261205T002515Z_r01_asteroid_capitalist", "guidance_event_id": "709fce21faf340f2923e802da298f4ac", "guidance_request_id": "8a77d6fba0ed4b51aa5c29ac8d58753c", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `18b5d982efce42bdad09a39fd1932ea1` at `21.001077279972378s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `3b45d6ef31fa4524b963516dae841045` at `21.200813480012584s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `5e955047d4464aefb068eeab750b3dcc` at `21.400590426987037s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `b4dff9d97ff64875bd0e8a1a41c3ff7a` at `21.601315183972474s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `926665daaedf4745bc5a4774a19060c0` at `21.800596779969055s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `c1db86d24d9f4343a3c83c0ff6b95dd4` at `22.000552012003027s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `ab263a1edd954ac4babf2f4e5550261c` at `22.20035148097668s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `ce7c01dd5c1147bf85c1411679805b66` at `22.40092604601523s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `025714e325ff47aaa948e23f33858c6d` at `22.60055953299161s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `3b7746e832d44931b88eaade5da30635` at `22.800946605973877s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `196f72ccce354e39b861f0586583595b` at `23.000825263967272s`.
Evidence: `episodes/V889E13-20261205T002515Z_r01_asteroid_capitalist/trace.jsonl` event `0fd1b8f108b04a64910c429b573c8481` at `23.20074709301116s`.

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
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 471}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 264, "events": 2278, "malformed": 0, "scene_transitions": 0, "trial_events": 2014}`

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


