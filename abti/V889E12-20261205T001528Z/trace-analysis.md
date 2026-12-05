# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E12", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: FAIL
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 0/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": false, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 0, "expected": 4, "missing": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "run_id": "V889E12-20261205T001528Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.030395326504481436, "errors": [], "expected_aggregate": 0.030395326504481436, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_reference", "compatible": false, "reference": "V8.8.9-E11"}, {"classification": "incomplete_current_run", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 15077, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 15608858, "dropped": 0, "dropped_essential": 0, "events": 7266, "flush_complete": true, "flush_duration_s": 6.607401883229613e-05, "instrumentation_overhead_s": 0.4436403621220961, "producer_overhead_s": 0.014577364490833133, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 78, "saturation": 0, "serialization_s": 0.2469217797042802, "total_instrumentation_overhead_s": 0.45821772661292925, "trace_bytes": 15608858, "write_errors": 0, "writer_busy_s": 1.003881819662638, "writer_terminated": true, "written": 7266}, {"bytes_written": 6503553, "dropped": 0, "dropped_essential": 0, "events": 3410, "flush_complete": true, "flush_duration_s": 4.291097866371274e-05, "instrumentation_overhead_s": 0.17758398072328418, "producer_overhead_s": 0.00752262951573357, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 21, "saturation": 0, "serialization_s": 0.10771592106902972, "total_instrumentation_overhead_s": 0.18510661023901775, "trace_bytes": 6503553, "write_errors": 0, "writer_busy_s": 0.28450016357237473, "writer_terminated": true, "written": 3410}, {"bytes_written": 4956613, "dropped": 0, "dropped_essential": 0, "events": 2166, "flush_complete": true, "flush_duration_s": 5.812902236357331e-05, "instrumentation_overhead_s": 0.14365142886526883, "producer_overhead_s": 0.0048468103632330894, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.07949986739549786, "total_instrumentation_overhead_s": 0.14849823922850192, "trace_bytes": 4956613, "write_errors": 0, "writer_busy_s": 0.24923809454776347, "writer_terminated": true, "written": 2166}, {"bytes_written": 4876781, "dropped": 0, "dropped_essential": 0, "events": 2231, "flush_complete": true, "flush_duration_s": 7.223495049402118e-05, "instrumentation_overhead_s": 0.1238648101571016, "producer_overhead_s": 0.004148241248913109, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 29, "saturation": 0, "serialization_s": 0.06109007552731782, "total_instrumentation_overhead_s": 0.1280130514060147, "trace_bytes": 4876781, "write_errors": 0, "writer_busy_s": 0.18152260431088507, "writer_terminated": true, "written": 2231}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1407, "mean_s": 0.06188634399431414, "p95_s": 0.110358, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1407, "mean_s": 0.008598310208227395, "p95_s": 0.016682, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 927, "mean_s": 0.2724780558428638, "p95_s": 0.3219160931184888, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 4, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0}`

### T-04 — Tactical recommendation age and processing stages: FAIL
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.31491 s; successful requests 1403/1403; stage samples 7138.
Value: `{"recommendation_age_s": {"count": 1403, "max": 0.35186, "mean": 0.265938, "median": 0.256573, "p95": 0.31491, "p99": 0.334107}, "stage_latency_s": {"arbitration_to_dispatch_s": {"count": 123, "max": 0.233074, "mean": 0.204946, "median": 0.20275, "p95": 0.218321, "p99": 0.226333}, "capture_to_arbitration_s": {"count": 1403, "max": 0.35186, "mean": 0.265938, "median": 0.256573, "p95": 0.31491, "p99": 0.334107}, "capture_to_completion_s": {"count": 1403, "max": 0.229185, "mean": 0.131785, "median": 0.127927, "p95": 0.190005, "p99": 0.20814}, "inference_s": {"count": 1403, "max": 0.061183, "mean": 0.046534, "median": 0.048468, "p95": 0.05653, "p99": 0.058587}, "preprocessing_s": {"count": 1403, "max": 0.021711, "mean": 0.014479, "median": 0.015219, "p95": 0.018721, "p99": 0.020403}, "queue_wait_s": {"count": 1403, "max": 0.011424, "mean": 0.001985, "median": 0.001766, "p95": 0.004293, "p99": 0.005375}}, "submitted": 1403, "successful": 1403}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {"no_useful_intervention": 867}, "changed_cpu_decision": 103, "cpu_agreement": 45, "dispatched": 123, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 1400, "selected": 139, "visual_view_counts": {"overview": 1403}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "e1579ae693d84a55af20044b188f30a0"}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "d1e83109c0f54b5582b986d7bcd403ce"}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "6b4866966b194869bbd16e17a5b97da1"}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "55ce3807f7b84ab6ae89498fc55c912e"}, {"episode_id": "V889E12-20261205T001528Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "413b9cf4d44b4cd0bef0fc948398e215"}, {"episode_id": "V889E12-20261205T001528Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "959bcf96277742569e1646d3f0e50d69"}, {"episode_id": "V889E12-20261205T001528Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "a6661a067901498bab513020a4992b26"}, {"episode_id": "V889E12-20261205T001528Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "2b9c79c30eb64588844de172d947fbbf"}, {"episode_id": "V889E12-20261205T001528Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ecd03d41b3424f26b567c0dba5a639c5"}, {"episode_id": "V889E12-20261205T001528Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "7ae167d269724591a97dd7f18b7b7cb0"}], "proposals": 20, "requests": 20, "responses": 20, "unmatched": 10}`
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `2da00c7c9a5f4b83824f25968077559f` at `125.15549791499507s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `8ce1918eafa244d298149a9d929f707e` at `125.15556684398325s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `dba97e96f79a416cb2b70771528a3c2b` at `125.15562276903074s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `8a41992633fa46569894e0176ab29303` at `125.15568428498227s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_blarglike/trace.jsonl` event `85bed82fad5f4b06b07b12af3b182a04` at `65.91394847299671s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_blarglike/trace.jsonl` event `8a2c783e3c0d480dbcf640f011c3f987` at `65.9139971639961s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_cavebots/trace.jsonl` event `944ec91317f8433999b9399ae28e700c` at `44.68955572199775s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_off_line/trace.jsonl` event `c8fbb435cae94214949e81e25807c65d` at `48.97871298401151s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_off_line/trace.jsonl` event `56d5671c79dc4c13be5eaba37ab67358` at `48.978746747015975s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_off_line/trace.jsonl` event `89281eedb1c64a5485d83d3b93788e11` at `48.978769430017564s`.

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
Value: `{"asteroid_capitalist": {"decision_count": 622, "lifecycle_samples": 621, "recovery": null}, "blarglike": {"decision_count": 327, "lifecycle_samples": 326, "recovery": null}, "cavebots": {"decision_count": 215, "lifecycle_samples": 214, "recovery": null}, "off_line": {"decision_count": 243, "lifecycle_samples": 242, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 220, "completed_without_physical_dispatch": 0, "cpu_opportunities": 619, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 238, "effective_actions": 220, "physical_inputs": 629, "selected_decisions": 619}, "blarglike": {"completed_actions": 140, "completed_without_physical_dispatch": 0, "cpu_opportunities": 323, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 141, "effective_actions": 140, "physical_inputs": 283, "selected_decisions": 323}, "cavebots": {"completed_actions": 54, "completed_without_physical_dispatch": 0, "cpu_opportunities": 212, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 69, "effective_actions": 54, "physical_inputs": 226, "selected_decisions": 212}, "off_line": {"completed_actions": 48, "completed_without_physical_dispatch": 0, "cpu_opportunities": 224, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 48, "effective_actions": 48, "physical_inputs": 234, "selected_decisions": 224}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5016181229773463, "execution_states": {"cancelled": 465, "completed": 462}, "terminal_executions": 927}`
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `805ba8a308704adaabb073fb33ff8027` at `1.7311908309930004s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `f0462c4cd86d4a51b2df339192362df1` at `1.7485381640144624s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `27387984debc4b789fd254e14192446a` at `2.142217446002178s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `3af50067ae56458883efc3ca02679214` at `2.15729702898534s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `e8e5658166b64131b77676c87edd949a` at `2.5300726260174997s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `960ddb80253e4d26b9617212159b474d` at `2.543632253014948s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `0024a7122ee54afca89e69138b1c06dc` at `2.944090040982701s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `b0f0a9a5c93240e5841ae5ada1264a9a` at `3.141603812982794s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `821bf94d864446fb9f515d49e63ee7b7` at `3.54283948300872s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `531c659792eb4192b4127f2cf403f782` at `3.9440891389967874s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `107403d9e31c4ac1b004069934525646` at `5.344120936002582s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `c25e8af432a54618901848e8248e8aeb` at `6.741461828001775s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 1403 of 1403 eligible samples. 0 violated the rule.
Value: `{"eligible": 1403, "verified": 1403}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 10 of 10 eligible samples. 0 violated the rule.
Value: `{"eligible": 10, "verified": 10}`

### F6-03 — Macro horizon: NOT_APPLICABLE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 343 of 343 eligible samples. 0 violated the rule.
Value: `{"eligible": 343, "verified": 343}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 9}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 20, "games": {"asteroid_capitalist": {"count": 11, "median_s": 6.911291, "p95_s": 19.598801}, "blarglike": {"count": 3, "median_s": 21.272844, "p95_s": 33.427904}, "cavebots": {"count": 2, "median_s": 21.3276215, "p95_s": 22.931606}, "off_line": {"count": 4, "median_s": 9.649598000000001, "p95_s": 23.519252}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 1007, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889E12-20261205T001528Z_r01_asteroid_capitalist": 20.729604197025765, "V889E12-20261205T001528Z_r01_blarglike": 32.308390043035615, "V889E12-20261205T001528Z_r01_cavebots": 24.882007870008238, "V889E12-20261205T001528Z_r01_off_line": 28.973806762020104}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 124.200/124.200s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 64.399/65.200s=0.988 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 42.800/42.800s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 124.2002, "observed_s": 124.2002}, "blarglike": {"fraction": 0.9877070929230278, "lifecycle_s": 65.2002, "observed_s": 64.39869999999999}, "cavebots": {"fraction": 1.0, "lifecycle_s": 42.8, "observed_s": 42.8}, "off_line": {"fraction": 0.0, "lifecycle_s": 48.4001, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 44.201/48.400s=0.913 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 124.2002, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 65.2002, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 42.8, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.913237782566565, "lifecycle_s": 48.4001, "observed_s": 44.2008, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889E12-20261205T001528Z_r01_asteroid_capitalist": 20.729604197025765, "V889E12-20261205T001528Z_r01_blarglike": 32.308390043035615, "V889E12-20261205T001528Z_r01_cavebots": 24.882007870008238, "V889E12-20261205T001528Z_r01_off_line": 28.973806762020104}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889E12-20261205T001528Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 19.80068594199838, "first_observation_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.016091133002191782, "provisional_before_first_decision": true, "validated_objective_delay_s": 19.800421894993633}, "V889E12-20261205T001528Z_r01_blarglike": {"actionable_guidance_delay_s": 31.601510958978906, "first_observation_id": "V889E12-20261205T001528Z_r01_blarglike:0", "objective_request_delay_s": 10.209486120031215, "provisional_before_first_decision": true, "validated_objective_delay_s": 31.60126999701606}, "V889E12-20261205T001528Z_r01_cavebots": {"actionable_guidance_delay_s": 23.000008382019587, "first_observation_id": "V889E12-20261205T001528Z_r01_cavebots:0", "objective_request_delay_s": 0.009298792982008308, "provisional_before_first_decision": true, "validated_objective_delay_s": 22.99976993398741}, "V889E12-20261205T001528Z_r01_off_line": {"actionable_guidance_delay_s": 28.39985795499524, "first_observation_id": "V889E12-20261205T001528Z_r01_off_line:0", "objective_request_delay_s": 4.802823422010988, "provisional_before_first_decision": true, "validated_objective_delay_s": 28.39965525502339}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `bc07f850b79d4785981eb68214c86d2f` at `Nones`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_blarglike/trace.jsonl` event `606964a683134d0d863966f766585d50` at `Nones`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_cavebots/trace.jsonl` event `327a52a81f974ffda9e981ec96baab00` at `Nones`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_off_line/trace.jsonl` event `f773be16a9824d398798ac568a1723d9` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 602, "association_rate": 0.0, "associations": [{"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "9c4e96b4cbd04a32b12b3d61a4794afc", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "47dd14b268f9496b96f4c4f524387de4", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "49d5005684f24eb08a2cbada26a50a0a", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "9f4d36a8e38b4229acfbbd12f8ebb402", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "9e73ba712893428e9712b5ab0750018d", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "3f042d99d7ce40c5a5211f2dc3c38ae1", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "44fdde542d594e57b52cfe2dc3823a29", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "b89ae7ae1bd44f7783d3307c90e4548f", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "a76667e893bd4101a9c20b0caaa80bd3", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "fa76572d84274ba28facd1e6ade79013", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "3aead1a4e2504c3b8a105889531d0d44", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "fb3533806aad4bb9b01d53f8fe32e49d", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "811e0f609e384b2bbbbe6fa67b3f5051", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "cede024623de427095b6d129e651b80b", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "198576d54e5d4dca967e98ecece51746", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "78b939d2bcfe45c8b812f8739e3d82e3", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "eafabb465e0e48e9800aa759363657b2", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "26b7346dd7b647949f4f8200f307e438", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "12c2a017d90e4065baf88cc038032d83", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "7a15ba7d519b41f184babccc226a0407", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "190a788164b547ad803dd382a7449443", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "7e9dfbd9f82a41e695aa1ffb5d5eda3e", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "fcb38b03766d4768a6f5d8024bd4e2f9", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "dbfba82c9ffd412faaccc934032fe696", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "1106745948d74ac3b054ca3047dad55b", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "4d25664800fe4d848afb9522e12c7955", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "6f87ba248f90423db1a883fb3c9e3528", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "80612dc8170847478be4645483b55e40", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "e530a718516e477fab14b4d31b2df19a", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "7b0232446a6b45ad84ea67d9bc5ba483", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "3014d4a27fe44676a5f103e0738f8707", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}, {"episode_id": "V889E12-20261205T001528Z_r01_asteroid_capitalist", "guidance_event_id": "1eb451528310439c91a7002ec2b18095", "guidance_request_id": "1718b884b1ae405096d21a552cada56d", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `9c4e96b4cbd04a32b12b3d61a4794afc` at `20.00084860099014s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `47dd14b268f9496b96f4c4f524387de4` at `20.200902185984887s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `49d5005684f24eb08a2cbada26a50a0a` at `20.401276292977855s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `9f4d36a8e38b4229acfbbd12f8ebb402` at `20.6010318879853s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `9e73ba712893428e9712b5ab0750018d` at `20.800875729008112s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `3f042d99d7ce40c5a5211f2dc3c38ae1` at `21.000584096007515s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `44fdde542d594e57b52cfe2dc3823a29` at `21.200958924018778s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `b89ae7ae1bd44f7783d3307c90e4548f` at `21.40054543100996s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `a76667e893bd4101a9c20b0caaa80bd3` at `21.600544122979045s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `fa76572d84274ba28facd1e6ade79013` at `21.800570267019793s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `3aead1a4e2504c3b8a105889531d0d44` at `22.001917121990118s`.
Evidence: `episodes/V889E12-20261205T001528Z_r01_asteroid_capitalist/trace.jsonl` event `fb3533806aad4bb9b01d53f8fe32e49d` at `22.201254840998445s`.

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
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 280}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 128, "events": 1248, "malformed": 0, "scene_transitions": 0, "trial_events": 1120}`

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


