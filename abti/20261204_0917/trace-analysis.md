# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.7", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "20261204_0917_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.089981038376725, "errors": [], "expected_aggregate": 0.089981038376725, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.8.6"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 50947, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 24874600, "dropped": 0, "dropped_essential": 0, "events": 12644, "flush_complete": true, "flush_duration_s": 9.387699537910521e-05, "instrumentation_overhead_s": 0.5744952833629213, "producer_overhead_s": 0.035333599895238876, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 133, "saturation": 0, "serialization_s": 0.37318389312713407, "total_instrumentation_overhead_s": 0.6098288832581602, "trace_bytes": 24874600, "write_errors": 0, "writer_busy_s": 0.9084645982075017, "writer_terminated": true, "written": 12644}, {"bytes_written": 24783774, "dropped": 0, "dropped_essential": 0, "events": 13588, "flush_complete": true, "flush_duration_s": 5.360099021345377e-05, "instrumentation_overhead_s": 0.5627904526772909, "producer_overhead_s": 0.04032057596486993, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 144, "saturation": 0, "serialization_s": 0.3769526291580405, "total_instrumentation_overhead_s": 0.6031110286421608, "trace_bytes": 24783774, "write_errors": 0, "writer_busy_s": 0.9468358436424751, "writer_terminated": true, "written": 13588}, {"bytes_written": 26491480, "dropped": 0, "dropped_essential": 0, "events": 13745, "flush_complete": true, "flush_duration_s": 3.800101694650948e-05, "instrumentation_overhead_s": 0.6435853797593154, "producer_overhead_s": 0.0407042890728917, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 124, "saturation": 0, "serialization_s": 0.4280261115927715, "total_instrumentation_overhead_s": 0.6842896688322071, "trace_bytes": 26491480, "write_errors": 0, "writer_busy_s": 1.2208843147964217, "writer_terminated": true, "written": 13745}, {"bytes_written": 20173013, "dropped": 0, "dropped_essential": 0, "events": 10966, "flush_complete": true, "flush_duration_s": 9.233300806954503e-05, "instrumentation_overhead_s": 0.4586096461280249, "producer_overhead_s": 0.021928815578576177, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 243, "saturation": 0, "serialization_s": 0.2663548508717213, "total_instrumentation_overhead_s": 0.4805384617066011, "trace_bytes": 20173013, "write_errors": 0, "writer_busy_s": 0.5633371815201826, "writer_terminated": true, "written": 10966}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.055606918779186124, "p95_s": 0.097383, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.006886794529686457, "p95_s": 0.0121, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3711, "mean_s": 0.26864643384148595, "p95_s": 0.3082060289452784, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 1 decision boundaries were missed.
Value: `{"attributed_boundaries": 1, "attribution": [{"clock": "recorded", "event_id": "d3360b216ec544478940198c86c7ef92", "game": "cavebots", "missed": 1, "observation_id": "20261204_0917_r01_cavebots:425", "phase_overlap": {"steady_capture": 1}, "previous_observation_id": "20261204_0917_r01_cavebots:424"}], "count": 1, "phase_boundary_overlaps": {"steady_capture": 1}}`
Evidence: `episodes/20261204_0917_r01_cavebots/trace.jsonl` event `d3360b216ec544478940198c86c7ef92` at `85.3710723130207s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: 2 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 2, "post_episode_parse_failures": 2}`
Evidence: `episodes/20261204_0917_r01_off_line/trace.jsonl` event `bd1e55b124b5436fbe9f584d21b5d3f5` at `300.3596762420202s`.
Evidence: `episodes/20261204_0917_r01_off_line/trace.jsonl` event `84d19df2dca145ff8b32cd87b72f78b4` at `300.3598630219931s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "20261204_0917_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "2b49248b52f2459cb8eeb71d31ac556b"}, {"episode_id": "20261204_0917_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "62a6c55454de4c1e8b224fed06fef0aa"}, {"episode_id": "20261204_0917_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "f633c867389a4640af7952f924e7eaf5"}, {"episode_id": "20261204_0917_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "921ffd945e3f43429dafa368818dfadb"}, {"episode_id": "20261204_0917_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "8ce0ab3d29a14452892a1208f94031b0"}, {"episode_id": "20261204_0917_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "7376db70e95e4ea1bfde2303512880a5"}, {"episode_id": "20261204_0917_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "e5dff391876841148e58d97e8b64c12c"}, {"episode_id": "20261204_0917_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "e98d839a105f4f2a9379c0c8f3e91931"}, {"episode_id": "20261204_0917_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "75367aabc1c44ccda1bdc1ef6e9851a2"}, {"episode_id": "20261204_0917_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "a1574df7203c4b4c8cc6c62bba54aab8"}, {"episode_id": "20261204_0917_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "d737875c58ef4d71a0a966bcf6e53d46"}, {"episode_id": "20261204_0917_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "d558d41f110f41ddb950515394d4b59d"}, {"episode_id": "20261204_0917_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "c1c326aa8dc846b9874c3e1bec937e51"}, {"episode_id": "20261204_0917_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "197ce18771104d818085d4a598ce4098"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ca21d077187d4e6fa0acc041f62be961"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "61b48e4bbfa24aac85b52fe691bce0d5"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ac95158e7834458fb1d05a76332c5165"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "0f2e339397ff401bb72fa1dc75989849"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "4e63dffa711c4839ba2cb5bd8bf8d1e5"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "8be77adbd9974454b9b25e1a0a14f2fa"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "a323dc3f62184f96ac6b4a5d0fc09d4c"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "0d432d6856324f518c069569dd971eaa"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "569c5bd242254726bf83378404437cd5"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "869a48fa2f26430a98e21018123344c3"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "06d5323bfb8b40f7a7274ae6cf700840"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b6615a2f691c4d94a8348016274f2aa5"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "168786541bc14e00a8eb04d32f988e14"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "8f3e76757ce54c95a9fc0aba474e7d2f"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b95e029442d14fc09763c54348d164e7"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "0b0b6b950f7a4f37b906f543d127cb83"}, {"episode_id": "20261204_0917_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "7c0893cc1e3641af8156ff0544f57d76"}], "proposals": 81, "requests": 87, "responses": 87, "unmatched": 31}`
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `5f29b22e84c047da88b07e10e59d350a` at `300.65978765601176s`.
Evidence: `episodes/20261204_0917_r01_blarglike/trace.jsonl` event `f59902b805a7423c94a6d465575cd767` at `300.50749916999484s`.
Evidence: `episodes/20261204_0917_r01_blarglike/trace.jsonl` event `9a9abf469c6a45c3b6c45c26dc0f6cb7` at `300.5075467689894s`.
Evidence: `episodes/20261204_0917_r01_blarglike/trace.jsonl` event `97fa9fccd8294bb59e1e554f7093af9c` at `300.5075912630127s`.
Evidence: `episodes/20261204_0917_r01_blarglike/trace.jsonl` event `997202cdf54946d8bbeececad78ce7b8` at `300.5076020130073s`.
Evidence: `episodes/20261204_0917_r01_blarglike/trace.jsonl` event `a3c5d6bd74544e57850141bd817f1285` at `300.50764672699734s`.
Evidence: `episodes/20261204_0917_r01_blarglike/trace.jsonl` event `55fb332ddcee4c3f80340b341ba9245a` at `300.5076905300084s`.
Evidence: `episodes/20261204_0917_r01_cavebots/trace.jsonl` event `1bc7f2cd7b774d02887e6a6facdffdf3` at `301.55619506101357s`.
Evidence: `episodes/20261204_0917_r01_cavebots/trace.jsonl` event `d9ff8a9086864d158838e9bc7952d73f` at `301.55631735999486s`.
Evidence: `episodes/20261204_0917_r01_cavebots/trace.jsonl` event `1cd64a2137e243dba621c4844258ad79` at `301.55635095300386s`.
Evidence: `episodes/20261204_0917_r01_cavebots/trace.jsonl` event `0de661fe29374c78acb105bc68780e32` at `301.55635950900614s`.
Evidence: `episodes/20261204_0917_r01_cavebots/trace.jsonl` event `fa78d91981aa430a8004ae0874ef2cc0` at `301.55639288100065s`.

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
Value: `{"asteroid_capitalist": {"completed_actions": 775, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 914, "effective_actions": 775, "physical_inputs": 2102, "selected_decisions": 1499}, "blarglike": {"completed_actions": 1491, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1491, "effective_actions": 1491, "physical_inputs": 2982, "selected_decisions": 1484}, "cavebots": {"completed_actions": 748, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1117, "effective_actions": 748, "physical_inputs": 3491, "selected_decisions": 1499}, "off_line": {"completed_actions": 188, "completed_without_physical_dispatch": 3, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 185, "effective_actions": 188, "physical_inputs": 865, "selected_decisions": 1472}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 65 of 65 eligible samples. 0 violated the rule.
Value: `{"eligible": 65, "verified": 65}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 16 of 16 eligible samples. 0 violated the rule.
Value: `{"eligible": 16, "verified": 16}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2463 of 2463 eligible samples. 0 violated the rule.
Value: `{"eligible": 2463, "verified": 2463}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 32}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 83, "games": {"asteroid_capitalist": {"count": 21, "median_s": 12.030638, "p95_s": 24.592125}, "blarglike": {"count": 16, "median_s": 11.394648499999999, "p95_s": 36.772951}, "cavebots": {"count": 17, "median_s": 19.115556, "p95_s": 29.66951}, "off_line": {"count": 29, "median_s": 6.552206, "p95_s": 19.001483}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5269, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: FAIL
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"20261204_0917_r01_blarglike": 36.90625387898763, "20261204_0917_r01_cavebots": 96.55039348601713, "20261204_0917_r01_off_line": 25.75671824699384}}`
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `711a585ca9f64f4faf30e6cc65d4f27b` at `0.2006s`.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.602/299.602s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6007, "observed_s": 299.6007}, "blarglike": {"fraction": 0.9953267690253671, "lifecycle_s": 299.6, "observed_s": 298.1999}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.6021, "observed_s": 299.6021}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.601, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.401/299.601s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6007, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6021, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859823565341904, "lifecycle_s": 299.601, "observed_s": 295.4013, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: WARNING
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"20261204_0917_r01_blarglike": 36.90625387898763, "20261204_0917_r01_cavebots": 96.55039348601713, "20261204_0917_r01_off_line": 25.75671824699384}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"20261204_0917_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 17.400456800998654, "first_observation_id": "20261204_0917_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.011809697025455534, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "20261204_0917_r01_blarglike": {"actionable_guidance_delay_s": 36.200592376000714, "first_observation_id": "20261204_0917_r01_blarglike:0", "objective_request_delay_s": 10.012483234022511, "provisional_before_first_decision": true, "validated_objective_delay_s": 36.20038160998956}, "20261204_0917_r01_cavebots": {"actionable_guidance_delay_s": 19.8028045190149, "first_observation_id": "20261204_0917_r01_cavebots:0", "objective_request_delay_s": 0.007364315999438986, "provisional_before_first_decision": true, "validated_objective_delay_s": 94.80271487502614}, "20261204_0917_r01_off_line": {"actionable_guidance_delay_s": 25.200542374979705, "first_observation_id": "20261204_0917_r01_off_line:0", "objective_request_delay_s": 4.805623587977607, "provisional_before_first_decision": true, "validated_objective_delay_s": 25.200206635985523}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `1ec7bfe8bad740ab920758d61de3ed01` at `Nones`.
Evidence: `episodes/20261204_0917_r01_blarglike/trace.jsonl` event `ad87b2804f104ada84500c51fef0b0ad` at `Nones`.
Evidence: `episodes/20261204_0917_r01_cavebots/trace.jsonl` event `19eed657fa8842e7ad04f247e63b97d4` at `Nones`.
Evidence: `episodes/20261204_0917_r01_off_line/trace.jsonl` event `dd3e5dc6a8da44f7886849558862b6ff` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 3441, "association_rate": 0.0, "associations": [{"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "0e097773727e46af9b7fb1404f4e2910", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "2b96a041fd794738aa5b481795f925ac", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "512080d30d36433eb32760d7ddc38e7a", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "59fa837df182405293a017f06a7c1fbc", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "48f51bf2dd624f1795246d44be204b56", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "f272ccacf9d04d02a7883b2941e5a706", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "7744bbb00438452c94570245a9930aa2", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "430532bf79ae46de93bd6ac110ce6b25", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "92a4634c68a44b37ae6272c2665bf0c0", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "d85f73e0241f4faabe2f958f7c0107d6", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "d054a93d9ed24b3984fe5ddeccdcc3ee", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "6edeeb32be114698b6959d743d94820e", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "575b03c049d5431ba396eaa355adc451", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "0f58ed2591054683b62e25cfc2f1e7ab", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "e79d020520ca4019a987acf36d768712", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "7503e452ca1c4565a29baec0614d2cb2", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "82ea8f4899e14f1cbec465cf3eeded78", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "871507a8d2634b1385d981c5412ef753", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "c281d777f65c4cdaba8744288dc1e734", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "3bc466aa260841309850d1cb9adf72b7", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "c235caca38644136bfda1eafe823994f", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "1ed890ab587e47c1bdb5d2379b98cd82", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "8f85f4961e2c4134a509e3d38bb51055", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "bf7964d6f4c94f8a822397cc0119062d", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "10fd91f0a9414d799c34ccdd04d26da8", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "7cf3d6ede96d4c35892433786d518ef9", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "391a956ebed04e92bbc0905166fd4aa2", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "e3302f695e9d428a944c40c80b81c50f", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "a15a209c8cf54ebb8c80ed557fdbccbe", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "b91e9d47d9d14859b33e553ed89a475a", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "add1df645784419b9be5e02264792d1a", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}, {"episode_id": "20261204_0917_r01_asteroid_capitalist", "guidance_event_id": "daa03fab193b456d8c8b789bc50f52ab", "guidance_request_id": "be7d96b7bd0c4fe382b49888b85bb602", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `0e097773727e46af9b7fb1404f4e2910` at `17.600843812018866s`.
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `2b96a041fd794738aa5b481795f925ac` at `17.801191939011915s`.
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `512080d30d36433eb32760d7ddc38e7a` at `18.00056354800472s`.
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `59fa837df182405293a017f06a7c1fbc` at `18.200373733008746s`.
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `48f51bf2dd624f1795246d44be204b56` at `18.400491205014987s`.
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `f272ccacf9d04d02a7883b2941e5a706` at `18.600878686003853s`.
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `7744bbb00438452c94570245a9930aa2` at `18.80087373801507s`.
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `430532bf79ae46de93bd6ac110ce6b25` at `19.001752041018335s`.
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `92a4634c68a44b37ae6272c2665bf0c0` at `19.20101982500637s`.
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `d85f73e0241f4faabe2f958f7c0107d6` at `19.410330831015017s`.
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `d054a93d9ed24b3984fe5ddeccdcc3ee` at `19.600977808004245s`.
Evidence: `episodes/20261204_0917_r01_asteroid_capitalist/trace.jsonl` event `6edeeb32be114698b6959d743d94820e` at `19.809199434996117s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 16/16.
Value: `{"discovery_events": 16, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 328}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 328}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 328, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 672}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 328, "score_samples": 1195}`

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Covered | F1-01 | FAIL |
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


