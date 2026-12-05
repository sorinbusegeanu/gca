# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E07", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: FAIL
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 0/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": false, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 0, "expected": 4, "missing": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "run_id": "V889E07-20261204T233721Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.022036918480580453, "errors": [], "expected_aggregate": 0.022036918480580453, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_current_run", "compatible": false, "reference": "V8.8.9-E06"}, {"classification": "incomplete_current_run", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6515, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 2584108, "dropped": 0, "dropped_essential": 0, "events": 1243, "flush_complete": true, "flush_duration_s": 6.627402035519481e-05, "instrumentation_overhead_s": 0.05455231660744175, "producer_overhead_s": 0.004058652149979025, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.03907186759170145, "total_instrumentation_overhead_s": 0.05861096875742078, "trace_bytes": 2584108, "write_errors": 0, "writer_busy_s": 0.10073531634407118, "writer_terminated": true, "written": 1243}, {"bytes_written": 4608007, "dropped": 0, "dropped_essential": 0, "events": 2462, "flush_complete": true, "flush_duration_s": 5.434203194454312e-05, "instrumentation_overhead_s": 0.10348149470519274, "producer_overhead_s": 0.008001502545084804, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 21, "saturation": 0, "serialization_s": 0.07436316163511947, "total_instrumentation_overhead_s": 0.11148299725027755, "trace_bytes": 4608007, "write_errors": 0, "writer_busy_s": 0.1813636646256782, "writer_terminated": true, "written": 2462}, {"bytes_written": 2778199, "dropped": 0, "dropped_essential": 0, "events": 1373, "flush_complete": true, "flush_duration_s": 3.882299643009901e-05, "instrumentation_overhead_s": 0.0674284877604805, "producer_overhead_s": 0.004628172493539751, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.04506461706478149, "total_instrumentation_overhead_s": 0.07205666025402024, "trace_bytes": 2778199, "write_errors": 0, "writer_busy_s": 0.11947261705063283, "writer_terminated": true, "written": 1373}, {"bytes_written": 2797397, "dropped": 0, "dropped_essential": 0, "events": 1433, "flush_complete": true, "flush_duration_s": 6.497197318822145e-05, "instrumentation_overhead_s": 0.0645006048725918, "producer_overhead_s": 0.003967342723626643, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 29, "saturation": 0, "serialization_s": 0.03801323537481949, "total_instrumentation_overhead_s": 0.06846794759621844, "trace_bytes": 2797397, "write_errors": 0, "writer_busy_s": 0.10097506636520848, "writer_terminated": true, "written": 1433}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 945, "mean_s": 0.056920324867724865, "p95_s": 0.102097, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 945, "mean_s": 0.006822855037014766, "p95_s": 0.013701, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 703, "mean_s": 0.26693992617407253, "p95_s": 0.31061967340065166, "threshold_s": 2.0}`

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

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "41c009b8b805424a99bf3f9d7aa6c6e1"}, {"episode_id": "V889E07-20261204T233721Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "a0da72492c084cd1807c7c5c45d2da0f"}, {"episode_id": "V889E07-20261204T233721Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "96b44ac79064491997d71b0f34a0f99f"}, {"episode_id": "V889E07-20261204T233721Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "66ca678f7cf245eca18002de8932e088"}, {"episode_id": "V889E07-20261204T233721Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ffb9f1ae63894e648d574f1909181f1b"}, {"episode_id": "V889E07-20261204T233721Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "0ec02b6cc3454534adf68766bc678a3e"}, {"episode_id": "V889E07-20261204T233721Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "28d74761407e4bbb9d86e8a3821958ed"}], "proposals": 11, "requests": 11, "responses": 11, "unmatched": 7}`
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `7e06f784a52f4494a7b4cddb813e880a` at `33.481257813982666s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_blarglike/trace.jsonl` event `3f22c23c1e6e42fb95bb13701399a9d8` at `67.9312816010206s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_blarglike/trace.jsonl` event `1647feb8396b46d88ccb708dcf9eda15` at `67.93132629501633s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_cavebots/trace.jsonl` event `a2a8aae742304f4689bd6c7bcb875760` at `41.192635215993505s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_off_line/trace.jsonl` event `8832de8be7364b9b99d30483e18f7101` at `49.57731815299485s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_off_line/trace.jsonl` event `430bb37ba3e94cff94a21db0ccd4c32a` at `49.57734681700822s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_off_line/trace.jsonl` event `1a6845ef38684e69bf86babddb0f7118` at `49.57736350799678s`.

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
Value: `{"asteroid_capitalist": {"decision_count": 164, "lifecycle_samples": 163, "recovery": null}, "blarglike": {"decision_count": 337, "lifecycle_samples": 336, "recovery": null}, "cavebots": {"decision_count": 198, "lifecycle_samples": 197, "recovery": null}, "off_line": {"decision_count": 246, "lifecycle_samples": 245, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 67, "completed_without_physical_dispatch": 0, "cpu_opportunities": 161, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 80, "effective_actions": 67, "physical_inputs": 201, "selected_decisions": 161}, "blarglike": {"completed_actions": 140, "completed_without_physical_dispatch": 0, "cpu_opportunities": 333, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 141, "effective_actions": 140, "physical_inputs": 283, "selected_decisions": 333}, "cavebots": {"completed_actions": 60, "completed_without_physical_dispatch": 0, "cpu_opportunities": 195, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 85, "effective_actions": 60, "physical_inputs": 186, "selected_decisions": 195}, "off_line": {"completed_actions": 46, "completed_without_physical_dispatch": 0, "cpu_opportunities": 227, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 46, "effective_actions": 46, "physical_inputs": 222, "selected_decisions": 227}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5547652916073968, "execution_states": {"cancelled": 390, "completed": 313}, "terminal_executions": 703}`
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `f12142a953104db3933d9032c244ee2b` at `1.673579131020233s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `8b4edbdb14004d039215c37118e2a079` at `1.6845570160076022s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `290a22f7e96745838513004d8c62d1f3` at `2.0720598960178904s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `4bc09042778d4f47a6eb0f62b9e25c2c` at `2.0804208039771765s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `ce255eccd4d6496081581a4462cd3775` at `2.474993416981306s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `ad03b3029b034926a7049f22224eadd0` at `2.4875714980298653s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `85374486831842dea4ac540272a53e95` at `2.878292474022601s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `a45bd57db7024852ad848c6644adcb51` at `2.895034047018271s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `57514670b6d042b6ad5078cff2c1d21c` at `3.2733034099801444s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `ed47e1e7cca949bf8b7cbed60d5ff322` at `3.2865645950078033s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `abb2fd0a759e43ddbe204db5e83548a1` at `3.683168403978925s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `44496d9817084b2ca092992073aa1cd5` at `3.6932588620111346s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 941 of 941 eligible samples. 0 violated the rule.
Value: `{"eligible": 941, "verified": 941}`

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
Observed: Verified 263 of 263 eligible samples. 0 violated the rule.
Value: `{"eligible": 263, "verified": 263}`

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
Value: `{"deadline_comparisons": 11, "games": {"asteroid_capitalist": {"count": 2, "median_s": 16.159021, "p95_s": 18.418129}, "blarglike": {"count": 3, "median_s": 22.367057, "p95_s": 34.582062}, "cavebots": {"count": 2, "median_s": 19.541957500000002, "p95_s": 20.395378}, "off_line": {"count": 4, "median_s": 9.8289595, "p95_s": 23.750815}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 545, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889E07-20261204T233721Z_r01_asteroid_capitalist": 19.47190086299088, "V889E07-20261204T233721Z_r01_blarglike": 33.31008598499466, "V889E07-20261204T233721Z_r01_cavebots": 20.58606509299716, "V889E07-20261204T233721Z_r01_off_line": 29.373500554007478}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 32.600/32.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 66.400/67.200s=0.988 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 39.400/39.400s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 32.600100000000005, "observed_s": 32.600100000000005}, "blarglike": {"fraction": 0.9881011019427228, "lifecycle_s": 67.1995, "observed_s": 66.3999}, "cavebots": {"fraction": 1.0, "lifecycle_s": 39.399699999999996, "observed_s": 39.399699999999996}, "off_line": {"fraction": 0.0, "lifecycle_s": 48.9992, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 44.800/48.999s=0.914 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 32.600100000000005, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 67.1995, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 39.399699999999996, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9142904373948962, "lifecycle_s": 48.9992, "observed_s": 44.7995, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889E07-20261204T233721Z_r01_asteroid_capitalist": 19.47190086299088, "V889E07-20261204T233721Z_r01_blarglike": 33.31008598499466, "V889E07-20261204T233721Z_r01_cavebots": 20.58606509299716, "V889E07-20261204T233721Z_r01_off_line": 29.373500554007478}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889E07-20261204T233721Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 18.600169820943847, "first_observation_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.016126557951793075, "provisional_before_first_decision": true, "validated_objective_delay_s": 18.599885648000054}, "V889E07-20261204T233721Z_r01_blarglike": {"actionable_guidance_delay_s": 32.60057154198876, "first_observation_id": "V889E07-20261204T233721Z_r01_blarglike:0", "objective_request_delay_s": 10.209695814992301, "provisional_before_first_decision": true, "validated_objective_delay_s": 32.60035483498359}, "V889E07-20261204T233721Z_r01_cavebots": {"actionable_guidance_delay_s": 18.800975323014427, "first_observation_id": "V889E07-20261204T233721Z_r01_cavebots:0", "objective_request_delay_s": 0.011703238997142762, "provisional_before_first_decision": true, "validated_objective_delay_s": 18.800675328995567}, "V889E07-20261204T233721Z_r01_off_line": {"actionable_guidance_delay_s": 28.799945310980547, "first_observation_id": "V889E07-20261204T233721Z_r01_off_line:0", "objective_request_delay_s": 5.0026725109783, "provisional_before_first_decision": true, "validated_objective_delay_s": 28.79974762996426}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `72e4d2dc5d8b4ef4ba203111110b2139` at `Nones`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_blarglike/trace.jsonl` event `05e1fd3dd134485eb37f9c4f8ad812f8` at `Nones`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_cavebots/trace.jsonl` event `67d8c95b5adc4ff19723f8bbad8a5fbf` at `Nones`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_off_line/trace.jsonl` event `a3252b22d6834f41ac5cd10320b9947b` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 182, "association_rate": 0.0, "associations": [{"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "6c557da86ce844dcba74aec333d542ef", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "dfd71aa822e247a89d1dbdd5212405ec", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "db3bea85ef234300954d6f113935e745", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "c6af59c80984452383eb380c363faa9d", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "34e38e6f897b4f97804e6b5796ddb691", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "1738771b90174c75b4be769e8365a19b", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "40cb7284521149549e1e4fbf0891f8f2", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "114b0bdb277a464182e1675d98fe0923", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "2726c5bc9aff4575826cdbc4ff4f7448", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "c2debf800812437a8206c7eb8b7cb72e", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "7a86470c8e7c4944a1aebf2055d47a44", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "ca88c700d8334c6a849c38984c55adb1", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "1aa4b97fda5c4f508ddaa9f6a6cc40e7", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "90a2e5517ddb46bc984ea792a7acf414", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "b86c4074ad7542a1bc08eeedffe879e2", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "13b595b558674c598784158148888926", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "cc65b1b47be647de89ae81162082dadb", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "f13dd79a0d0a4ba3910a297c531a0423", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "172403d48c1a4fc4b1e18831ad89d7dc", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "8eed1aeddaa9467abe716ad26dd0e166", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "247e5b5c4b9a41cbbc508a832a6d40ad", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "fb69833d048f4894ac358380be012ec5", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "d657a2f186b94743888cd515650b65b3", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "f0014c851fa643c58ad72fc14436e261", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "20ad59222d754ba28a0ab40773488b31", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "8ba8a1bb8db44ca1b567a43b9a5430a9", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "d649f901a0464be29535373b9cd9eb65", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "dccde0b295ab44dbab5ef1d6341f82de", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "ea4b9690ce164d7098a7bf12ab5e53f3", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "55846a6f94974b9abf032c62a70fc1ed", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "1534066bcb204c5baf78ba103d3833a8", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}, {"episode_id": "V889E07-20261204T233721Z_r01_asteroid_capitalist", "guidance_event_id": "63bf9c92183d495c9a3d66a8e19cb127", "guidance_request_id": "36f9992a07944d8abbd35370dbe71fee", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `6c557da86ce844dcba74aec333d542ef` at `18.800636255997233s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `dfd71aa822e247a89d1dbdd5212405ec` at `19.00090026599355s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `db3bea85ef234300954d6f113935e745` at `19.200359122012742s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `c6af59c80984452383eb380c363faa9d` at `19.400650864001364s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `34e38e6f897b4f97804e6b5796ddb691` at `19.600402150012087s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `1738771b90174c75b4be769e8365a19b` at `19.800514495000243s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `40cb7284521149549e1e4fbf0891f8f2` at `20.001371619000565s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `114b0bdb277a464182e1675d98fe0923` at `20.20065205002902s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `2726c5bc9aff4575826cdbc4ff4f7448` at `20.40064975898713s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `c2debf800812437a8206c7eb8b7cb72e` at `20.60092248499859s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `7a86470c8e7c4944a1aebf2055d47a44` at `20.802256255003158s`.
Evidence: `episodes/V889E07-20261204T233721Z_r01_asteroid_capitalist/trace.jsonl` event `ca88c700d8334c6a849c38984c55adb1` at `21.00049541098997s`.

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
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 189}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 19, "events": 845, "malformed": 0, "scene_transitions": 0, "trial_events": 826}`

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


