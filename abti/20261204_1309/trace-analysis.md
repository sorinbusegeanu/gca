# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.8-B", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "20261204_1309_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.05258589415279556, "errors": [], "expected_aggregate": 0.05258589415279556, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_reference", "compatible": false, "reference": "V8.8.8-C"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 69512, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 31426476, "dropped": 0, "dropped_essential": 0, "events": 17400, "flush_complete": true, "flush_duration_s": 7.440999615937471e-05, "instrumentation_overhead_s": 1.0289170049945824, "producer_overhead_s": 0.02862100600032136, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 194, "saturation": 0, "serialization_s": 0.5766418151906691, "total_instrumentation_overhead_s": 1.0575380109949037, "trace_bytes": 31426476, "write_errors": 0, "writer_busy_s": 2.9695231715450063, "writer_terminated": true, "written": 17400}, {"bytes_written": 26149461, "dropped": 0, "dropped_essential": 0, "events": 16599, "flush_complete": true, "flush_duration_s": 6.484100595116615e-05, "instrumentation_overhead_s": 0.7989888136507943, "producer_overhead_s": 0.027989195834379643, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 140, "saturation": 0, "serialization_s": 0.46797470713499933, "total_instrumentation_overhead_s": 0.826978009485174, "trace_bytes": 26149461, "write_errors": 0, "writer_busy_s": 1.3553788444842212, "writer_terminated": true, "written": 16599}, {"bytes_written": 31959905, "dropped": 0, "dropped_essential": 0, "events": 18187, "flush_complete": true, "flush_duration_s": 7.392896804958582e-05, "instrumentation_overhead_s": 1.0203419905155897, "producer_overhead_s": 0.027787181257735938, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 225, "saturation": 0, "serialization_s": 0.5536717539653182, "total_instrumentation_overhead_s": 1.0481291717733257, "trace_bytes": 31959905, "write_errors": 0, "writer_busy_s": 2.983909734291956, "writer_terminated": true, "written": 18187}, {"bytes_written": 30202179, "dropped": 0, "dropped_essential": 0, "events": 17322, "flush_complete": true, "flush_duration_s": 7.422995986416936e-05, "instrumentation_overhead_s": 0.7412439728504978, "producer_overhead_s": 0.02420889277709648, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 229, "saturation": 0, "serialization_s": 0.385364462970756, "total_instrumentation_overhead_s": 0.7654528656275943, "trace_bytes": 30202179, "write_errors": 0, "writer_busy_s": 1.0520461344858631, "writer_terminated": true, "written": 17322}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.05278370346897932, "p95_s": 0.106146, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.009040360907271514, "p95_s": 0.015577, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5972, "mean_s": 0.26180179435612216, "p95_s": 0.3168407952180132, "threshold_s": 2.0}`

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
Evidence: `episodes/20261204_1309_r01_blarglike/trace.jsonl` event `76efd8d0e87e4175b36e171b9ffdf838` at `300.5218237810186s`.
Evidence: `episodes/20261204_1309_r01_off_line/trace.jsonl` event `c835ac8a811e4267b475720a2403d08b` at `300.36184141098056s`.
Evidence: `episodes/20261204_1309_r01_off_line/trace.jsonl` event `a645afba48574956810854c4ad25099d` at `300.3628050739644s`.

### T-04 — Tactical recommendation age and processing stages: FAIL
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.310287 s; successful requests 5996/5996; stage samples 29982.
Value: `{"recommendation_age_s": {"count": 5992, "max": 0.363994, "mean": 0.256174, "median": 0.249875, "p95": 0.310287, "p99": 0.321357}, "stage_latency_s": {"arbitration_to_dispatch_s": {"count": 6, "max": 0.002882, "mean": 0.001756, "median": 0.001473, "p95": 0.002882, "p99": 0.002882}, "capture_to_arbitration_s": {"count": 5992, "max": 0.363994, "mean": 0.256174, "median": 0.249875, "p95": 0.310287, "p99": 0.321357}, "capture_to_completion_s": {"count": 5996, "max": 0.230889, "mean": 0.117816, "median": 0.117007, "p95": 0.181364, "p99": 0.19725}, "inference_s": {"count": 5996, "max": 0.073746, "mean": 0.041745, "median": 0.039409, "p95": 0.054166, "p99": 0.057112}, "preprocessing_s": {"count": 5996, "max": 0.065469, "mean": 0.014046, "median": 0.015282, "p95": 0.019238, "p99": 0.020929}, "queue_wait_s": {"count": 5996, "max": 0.011244, "mean": 0.001606, "median": 0.001521, "p95": 0.002903, "p99": 0.004964}}, "submitted": 5996, "successful": 5996}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {"no_useful_intervention": 3671}, "changed_cpu_decision": 0, "cpu_agreement": 1064, "dispatched": 6, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 256, "selected": 1148, "visual_view_counts": {"overview": 5996}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "20261204_1309_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "944cca7ef3924f45b466193639755303"}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "04ced4ecd15b4bcea4b0e94963e059cf"}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "42d69095cb004b529fa8b729fac327bf"}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "431710dde56540cbb0381aade495cef6"}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "06e98c7ae89e49138b6a75b94e97152d"}, {"episode_id": "20261204_1309_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "d6a88063c4b2450e919a0fce797587b6"}, {"episode_id": "20261204_1309_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "86edf77b3b0240a0ac2aab67ff1f6219"}, {"episode_id": "20261204_1309_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "95966273c84948aea073740e62c003f2"}, {"episode_id": "20261204_1309_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "70faf4de94ff4f56b4dc40ff092a6c65"}, {"episode_id": "20261204_1309_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "970a294818b441e8bfa3098f4a0a9d41"}, {"episode_id": "20261204_1309_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "ec59270e8e13499da42151ef9631ef28"}, {"episode_id": "20261204_1309_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "2451f7950f694de0b72e0f7edea3061b"}, {"episode_id": "20261204_1309_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "009ec096acab48a48e31bc48968661fc"}, {"episode_id": "20261204_1309_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "96f49c45dc2e405eba417b2c5f67f475"}, {"episode_id": "20261204_1309_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "dcd248ed1e994e5791d06ccacb9a5f6b"}, {"episode_id": "20261204_1309_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "61dc729712d946c3854f5313b9e093ac"}, {"episode_id": "20261204_1309_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "eb92000b47f646d6882be84f394bcde3"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "17be9c845ae4433b960a4cbb38599d43"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b27280fda76447eb96ad142351be9fd8"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "8282d02a169d4334bcbe2a0500d8d749"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "34924ee9c99e4e3d8b09f4f4e39d2751"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "eb2ecc5277d7444eb79b3cffac05ccbd"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "6b1bc1369e7149c9a94f324b3751b3c1"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "7fb640ab51b64bc1bfbfaa419483eadb"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "e19c2ea5ea554622a10deebf246f798a"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "a0b109b43fe04313b83013647db27939"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "f4392241f5b84ad0ae2460f3746f6993"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "f1d7f2ffca1f40028adec80a1765a2f5"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "57efe9c930d74811aef423e507c543ae"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "5ed8f28dac9e4e91bab2c76ac2238774"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b2dc5225ca0340d0b8e6dde8b2a0bfb2"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ca2faf364d7c4451a3472b8aee866531"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "4e866d6e29a6494cb4b36194f229162a"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "62d97ad13fd84d1a9b29e68f05523af8"}, {"episode_id": "20261204_1309_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "d53b9fc78a8a44b7b022fdda70fff4bd"}], "proposals": 97, "requests": 103, "responses": 103, "unmatched": 35}`
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `6fdfab76b60447daaaf17d0566937b78` at `300.74333943001693s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `c4f365e26f2a4e3abeb7fa168b3c2d6b` at `300.7434063060209s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `883501637bfe4fb0a5be3237db13128f` at `300.7434671400115s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `93d6245e5dad47f38c392fcb18f6a202` at `300.743534526031s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `ee95c5150a4f47dab32ffed42bf6480f` at `300.7435970340157s`.
Evidence: `episodes/20261204_1309_r01_blarglike/trace.jsonl` event `d5a089e2156244bd810ce176893b1d50` at `300.52235328604s`.
Evidence: `episodes/20261204_1309_r01_blarglike/trace.jsonl` event `2364e1d22645414a9a83994170a56e08` at `300.5223942929879s`.
Evidence: `episodes/20261204_1309_r01_blarglike/trace.jsonl` event `7ef928dc7452465c9a5c94c537e74862` at `300.52240410103695s`.
Evidence: `episodes/20261204_1309_r01_blarglike/trace.jsonl` event `02b5ecc05449493c872021bfbe594f59` at `300.5224137789919s`.
Evidence: `episodes/20261204_1309_r01_blarglike/trace.jsonl` event `9abec60848804432a4816dc42c298f75` at `300.52245439600665s`.
Evidence: `episodes/20261204_1309_r01_blarglike/trace.jsonl` event `c60062ff250a40c086bc1b0099bbb814` at `300.52246435399866s`.
Evidence: `episodes/20261204_1309_r01_blarglike/trace.jsonl` event `9ffe7af2520645d0893a49e498cd086b` at `300.5225040290388s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 2, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 3, "effective_actions": 2, "physical_inputs": 9, "selected_decisions": 1499}, "blarglike": {"completed_actions": 12, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 12, "effective_actions": 12, "physical_inputs": 24, "selected_decisions": 1485}, "cavebots": {"completed_actions": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 4, "effective_actions": 0, "physical_inputs": 12, "selected_decisions": 1498}, "off_line": {"completed_actions": 10, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 10, "effective_actions": 10, "physical_inputs": 48, "selected_decisions": 1474}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 77 of 77 eligible samples. 0 violated the rule.
Value: `{"eligible": 77, "verified": 77}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 16 of 16 eligible samples. 0 violated the rule.
Value: `{"eligible": 16, "verified": 16}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 17 of 17 eligible samples. 0 violated the rule.
Value: `{"eligible": 17, "verified": 17}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 51}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 100, "games": {"asteroid_capitalist": {"count": 26, "median_s": 7.5581925, "p95_s": 15.199164}, "blarglike": {"count": 17, "median_s": 9.632011, "p95_s": 36.552236}, "cavebots": {"count": 28, "median_s": 6.8392775, "p95_s": 13.863961}, "off_line": {"count": 29, "median_s": 5.675302, "p95_s": 14.495389}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5596, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"20261204_1309_r01_asteroid_capitalist": 22.122008222038858, "20261204_1309_r01_blarglike": 35.321986386028584, "20261204_1309_r01_cavebots": 21.588097330997698, "20261204_1309_r01_off_line": 30.160693807003554}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.201/299.601s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6006, "observed_s": 299.6006}, "blarglike": {"fraction": 0.9953281134950999, "lifecycle_s": 299.6006, "observed_s": 298.2009}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.60049999999995, "observed_s": 299.60049999999995}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.6006, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.400/299.601s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6006, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6006, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.60049999999995, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859790000420561, "lifecycle_s": 299.6006, "observed_s": 295.3999, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"20261204_1309_r01_asteroid_capitalist": 22.122008222038858, "20261204_1309_r01_blarglike": 35.321986386028584, "20261204_1309_r01_cavebots": 21.588097330997698, "20261204_1309_r01_off_line": 30.160693807003554}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"20261204_1309_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 21.201454307010863, "first_observation_id": "20261204_1309_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.01629697100725025, "provisional_before_first_decision": true, "validated_objective_delay_s": 21.200456182996277}, "20261204_1309_r01_blarglike": {"actionable_guidance_delay_s": 34.60206770099467, "first_observation_id": "20261204_1309_r01_blarglike:0", "objective_request_delay_s": 10.008440546982456, "provisional_before_first_decision": true, "validated_objective_delay_s": 34.60170579201076}, "20261204_1309_r01_cavebots": {"actionable_guidance_delay_s": 19.800496130017564, "first_observation_id": "20261204_1309_r01_cavebots:0", "objective_request_delay_s": 0.010488095984328538, "provisional_before_first_decision": true, "validated_objective_delay_s": 19.80021662497893}, "20261204_1309_r01_off_line": {"actionable_guidance_delay_s": 29.60093311802484, "first_observation_id": "20261204_1309_r01_off_line:0", "objective_request_delay_s": 5.004631471994799, "provisional_before_first_decision": true, "validated_objective_delay_s": 29.600664112949744}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `e3dca2c8537a42c484274eb7b3e5b5c3` at `Nones`.
Evidence: `episodes/20261204_1309_r01_blarglike/trace.jsonl` event `50c5f403fce94e1a95d5e4be7e3565c6` at `Nones`.
Evidence: `episodes/20261204_1309_r01_cavebots/trace.jsonl` event `849a820e8c1c461a9a28220d92de876d` at `Nones`.
Evidence: `episodes/20261204_1309_r01_off_line/trace.jsonl` event `0cd17a8949754ced8db587f2409758da` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 4100, "association_rate": 0.0, "associations": [{"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "857fa385e742466b8124dd8434602fb3", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "60070302b38844da87f9b00c0f496bda", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "f0a59aaf6c8e42a19f73fa35020ddaf3", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "2e51b5761c424070b933fb367a353c3b", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "c6add24c078340df85384ccbf1987c3e", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "13d8284eb895493fa1621ecd146ad0ab", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "c1b70e527d174bb687a9639c315c576e", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "b02871c220cd443d991dc3547aa9317d", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "9475f4a332604516b895cc628c5ddccb", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "19ed1f25322341a1950218538cddbbed", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "3cf6a4f9c4394fe180dbbb94a5df8eb0", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "20b2e2a37c4341398ba76ebf326ae42a", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "8aef408344e040d8863214fe675ba143", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "599ab2170c294edbb33ca629773d6615", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "63b5d512782645c0a00061c751887071", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "4b1d67a912aa48e8bf5b522ead582c8c", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "d05ee97aac5843b39bdc4f2f74e33ee8", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "6faae4ef85e349b09e86dc084fa37370", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "1d1355e62670479996d49d8c3fae176a", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "1e4925d428af4df2b4fcc656ab215caa", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "6c7e22aab55d40259eaa1f9a46f3a6d6", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "9fa7d685c07346b3b3e024e5048002bc", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "92586c1434434bf9bcc6188ec4761f55", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "963cb0deb27e46c1aff9e82e49dbc9b0", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "5a236164b1c7489cae54a53a060dba80", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "06e3517a3b7b4b42834d0ae69c9c422b", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "f5f62be7dabf4c8e9bdb6ca406f1b3af", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "3781780cca0843338f55e2da5d7378a4", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "d6c34a42dc764250bdb94b051f2092a9", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "0636c10edc69451aad3e84452ab3f23b", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "8cd1a8bf24804804976588eaf1859530", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}, {"episode_id": "20261204_1309_r01_asteroid_capitalist", "guidance_event_id": "9a8bbafa15db4508acbaeddfb18d472f", "guidance_request_id": "72f83d44d13141dbbfb3b7ec205e4a66", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `857fa385e742466b8124dd8434602fb3` at `37.20083002798492s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `60070302b38844da87f9b00c0f496bda` at `37.40052563295467s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `f0a59aaf6c8e42a19f73fa35020ddaf3` at `37.60076568997465s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `2e51b5761c424070b933fb367a353c3b` at `37.800750076945405s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `c6add24c078340df85384ccbf1987c3e` at `38.001127081981394s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `13d8284eb895493fa1621ecd146ad0ab` at `38.20194867096143s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `c1b70e527d174bb687a9639c315c576e` at `38.40120243700221s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `b02871c220cd443d991dc3547aa9317d` at `38.601118685968686s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `9475f4a332604516b895cc628c5ddccb` at `38.801182893977966s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `19ed1f25322341a1950218538cddbbed` at `39.00075638998533s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `3cf6a4f9c4394fe180dbbb94a5df8eb0` at `39.20129939599428s`.
Evidence: `episodes/20261204_1309_r01_asteroid_capitalist/trace.jsonl` event `20b2e2a37c4341398ba76ebf326ae42a` at `39.401771048957016s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 11/11.
Value: `{"discovery_events": 11, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 11}`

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
Value: `{"context_reuses": 13, "events": 12091, "malformed": 0, "scene_transitions": 1, "trial_events": 12077}`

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


