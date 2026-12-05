# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E09", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: FAIL
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 0/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": false, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 0, "expected": 4, "missing": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "run_id": "V889E09-20261204T235132Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.020905156316688007, "errors": [], "expected_aggregate": 0.020905156316688007, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_reference", "compatible": false, "reference": "V8.8.9-E08"}, {"classification": "incomplete_current_run", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6817, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 2898961, "dropped": 0, "dropped_essential": 0, "events": 1376, "flush_complete": true, "flush_duration_s": 4.8802001401782036e-05, "instrumentation_overhead_s": 0.05935923877405003, "producer_overhead_s": 0.004404058214277029, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.040953965624794364, "total_instrumentation_overhead_s": 0.06376329698832706, "trace_bytes": 2898961, "write_errors": 0, "writer_busy_s": 0.09668178233550861, "writer_terminated": true, "written": 1376}, {"bytes_written": 4544100, "dropped": 0, "dropped_essential": 0, "events": 2421, "flush_complete": true, "flush_duration_s": 6.219599163159728e-05, "instrumentation_overhead_s": 0.10244305728701875, "producer_overhead_s": 0.007498663675505668, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 21, "saturation": 0, "serialization_s": 0.07138775481143966, "total_instrumentation_overhead_s": 0.10994172096252441, "trace_bytes": 4544100, "write_errors": 0, "writer_busy_s": 0.18088521441677585, "writer_terminated": true, "written": 2421}, {"bytes_written": 2681354, "dropped": 0, "dropped_essential": 0, "events": 1309, "flush_complete": true, "flush_duration_s": 0.00010400597238913178, "instrumentation_overhead_s": 0.06350400514202192, "producer_overhead_s": 0.004579477419611067, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 12, "saturation": 0, "serialization_s": 0.04417456570081413, "total_instrumentation_overhead_s": 0.06808348256163299, "trace_bytes": 2681354, "write_errors": 0, "writer_busy_s": 0.11643638019450009, "writer_terminated": true, "written": 1309}, {"bytes_written": 3426164, "dropped": 0, "dropped_essential": 0, "events": 1707, "flush_complete": true, "flush_duration_s": 7.112300954759121e-05, "instrumentation_overhead_s": 0.06964782031718642, "producer_overhead_s": 0.004603880224749446, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 34, "saturation": 0, "serialization_s": 0.042046351823955774, "total_instrumentation_overhead_s": 0.07425170054193586, "trace_bytes": 3426164, "write_errors": 0, "writer_busy_s": 0.0866414497140795, "writer_terminated": true, "written": 1707}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 986, "mean_s": 0.05024781947261663, "p95_s": 0.100883, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 986, "mean_s": 0.006686103759598633, "p95_s": 0.01377, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 720, "mean_s": 0.2629845335362511, "p95_s": 0.30941291607450694, "threshold_s": 2.0}`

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
Evidence: `episodes/V889E09-20261204T235132Z_r01_off_line/trace.jsonl` event `ae2808dc2b3343dd83b795c2c5669288` at `56.762938968022354s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "48a5299110a0406383370c4ce4a928c3"}, {"episode_id": "V889E09-20261204T235132Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "c1ad48f31a084f00b116cffdc95172ab"}, {"episode_id": "V889E09-20261204T235132Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "74eeda5b90d447a9b9addb134a372bd3"}, {"episode_id": "V889E09-20261204T235132Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "fe016aa88c2f489785aa01225ddef0fb"}, {"episode_id": "V889E09-20261204T235132Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ae92074c1e04478f81ce74ebf0accfbb"}, {"episode_id": "V889E09-20261204T235132Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "803b7963179243bd8e1f9f2b633e55d8"}, {"episode_id": "V889E09-20261204T235132Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "424bf5b169f647a3be2c1a550281180f"}], "proposals": 11, "requests": 12, "responses": 12, "unmatched": 7}`
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `8e92a87018f440d7a9138102b98cf149` at `38.08019798999885s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_blarglike/trace.jsonl` event `99a73d35beb7465bb236de739e997ee9` at `66.74237130401889s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_blarglike/trace.jsonl` event `48dc463dde0643b8aa24048ca353b4a1` at `66.7424186830176s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_cavebots/trace.jsonl` event `2a7064ce1ede48d5ac0a7b8bfc551ec8` at `38.79093839699635s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_off_line/trace.jsonl` event `2e08f343ddff4a689ee65f4ad5aef92e` at `56.762987119029276s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_off_line/trace.jsonl` event `10464f465634433cb1d92a581a893082` at `56.76299864001339s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_off_line/trace.jsonl` event `649fbef2f7054336a6ccaecf0a733178` at `56.763039616984315s`.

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
Value: `{"asteroid_capitalist": {"decision_count": 187, "lifecycle_samples": 186, "recovery": null}, "blarglike": {"decision_count": 331, "lifecycle_samples": 330, "recovery": null}, "cavebots": {"decision_count": 186, "lifecycle_samples": 185, "recovery": null}, "off_line": {"decision_count": 282, "lifecycle_samples": 281, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 76, "completed_without_physical_dispatch": 0, "cpu_opportunities": 184, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 92, "effective_actions": 76, "physical_inputs": 218, "selected_decisions": 184}, "blarglike": {"completed_actions": 132, "completed_without_physical_dispatch": 0, "cpu_opportunities": 324, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 133, "effective_actions": 132, "physical_inputs": 267, "selected_decisions": 324}, "cavebots": {"completed_actions": 50, "completed_without_physical_dispatch": 0, "cpu_opportunities": 183, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 80, "effective_actions": 50, "physical_inputs": 170, "selected_decisions": 183}, "off_line": {"completed_actions": 56, "completed_without_physical_dispatch": 0, "cpu_opportunities": 262, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 56, "effective_actions": 56, "physical_inputs": 270, "selected_decisions": 262}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5638888888888889, "execution_states": {"cancelled": 406, "completed": 314}, "terminal_executions": 720}`
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `b2b44b240e1843b0baea805c83df032e` at `1.679725668975152s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `3161d60b58354226af838e4d212a30e0` at `1.6883630310185254s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `e85aae364b7f4871ad709513fd8530f4` at `2.085313248971943s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `9e02c53cb4d448ada5d9ad68c00df54b` at `2.0936130969785154s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `70b4d8f9d0a24bdfab47876cedc0d380` at `2.477722598996479s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `d52143440e884241aaa71403cf5eebfd` at `2.4897745240014046s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `63a6301130f4446eb60df57cf728e364` at `2.880771661992185s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `1c3d15b891a0428b84d853ee21eae6fe` at `2.894795620988589s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `6f2a2ada2aef46328d6a6f4d18c18ab9` at `3.275458620977588s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `cfaa28e698db40bc80535351ae9aaae7` at `3.286034883989487s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `bff3d940743741a1bafa2d26b0352ac2` at `3.6740619849879295s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `96e1de6a0bab49ed9e52c997ecf6a26e` at `3.6836764119798318s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 982 of 982 eligible samples. 0 violated the rule.
Value: `{"eligible": 982, "verified": 982}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 5 of 5 eligible samples. 0 violated the rule.
Value: `{"eligible": 5, "verified": 5}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 1 of 1 eligible samples. 0 violated the rule.
Value: `{"eligible": 1, "verified": 1}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 254 of 254 eligible samples. 0 violated the rule.
Value: `{"eligible": 254, "verified": 254}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 2}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 12, "games": {"asteroid_capitalist": {"count": 2, "median_s": 18.5613435, "p95_s": 22.752506}, "blarglike": {"count": 3, "median_s": 21.206925, "p95_s": 34.530833}, "cavebots": {"count": 2, "median_s": 18.360321499999998, "p95_s": 20.195118}, "off_line": {"count": 5, "median_s": 5.550719, "p95_s": 21.056217}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 586, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889E09-20261204T235132Z_r01_asteroid_capitalist": 23.6725836499827, "V889E09-20261204T235132Z_r01_blarglike": 32.127936250995845, "V889E09-20261204T235132Z_r01_cavebots": 18.384083739016205, "V889E09-20261204T235132Z_r01_off_line": 35.95795082999393}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 37.200/37.200s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 64.600/66.000s=0.979 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 36.999/36.999s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 37.2003, "observed_s": 37.2003}, "blarglike": {"fraction": 0.9787893618020633, "lifecycle_s": 65.9999, "observed_s": 64.6}, "cavebots": {"fraction": 1.0, "lifecycle_s": 36.999, "observed_s": 36.999}, "off_line": {"fraction": 0.0, "lifecycle_s": 56.2008, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 52.000/56.201s=0.925 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 37.2003, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 65.9999, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 36.999, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.925260850379354, "lifecycle_s": 56.2008, "observed_s": 52.0004, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889E09-20261204T235132Z_r01_asteroid_capitalist": 23.6725836499827, "V889E09-20261204T235132Z_r01_blarglike": 32.127936250995845, "V889E09-20261204T235132Z_r01_cavebots": 18.384083739016205, "V889E09-20261204T235132Z_r01_off_line": 35.95795082999393}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889E09-20261204T235132Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 22.80200533400057, "first_observation_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.014297984016593546, "provisional_before_first_decision": true, "validated_objective_delay_s": 22.801674671994988}, "V889E09-20261204T235132Z_r01_blarglike": {"actionable_guidance_delay_s": 31.4000118469703, "first_observation_id": "V889E09-20261204T235132Z_r01_blarglike:0", "objective_request_delay_s": 10.013905664964113, "provisional_before_first_decision": true, "validated_objective_delay_s": 31.399739474989474}, "V889E09-20261204T235132Z_r01_cavebots": {"actionable_guidance_delay_s": 16.599183879967313, "first_observation_id": "V889E09-20261204T235132Z_r01_cavebots:0", "objective_request_delay_s": 0.009643442986998707, "provisional_before_first_decision": true, "validated_objective_delay_s": 16.598963716998696}, "V889E09-20261204T235132Z_r01_off_line": {"actionable_guidance_delay_s": 35.400566848984454, "first_observation_id": "V889E09-20261204T235132Z_r01_off_line:0", "objective_request_delay_s": 14.205205428996123, "provisional_before_first_decision": true, "validated_objective_delay_s": 35.40037349599879}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `ab3cc41224174dbf86c73cf156675f3a` at `Nones`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_blarglike/trace.jsonl` event `ed93e52b48ac46c89323845ddef50e6e` at `Nones`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_cavebots/trace.jsonl` event `111f71d04a974f829d037977d76f3f1e` at `Nones`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_off_line/trace.jsonl` event `aabd9dcfc7b74d7984bed805fe14c817` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 190, "association_rate": 0.0, "associations": [{"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "ab08e19b5eb34c46bf903aee954ebda6", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "801891eaa2c3408c94d028461fbcdbfd", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "ce7f52cfdaeb42689d19c94d88e94de4", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "bfc47179df7f4384b544bfaa4fd1df7b", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "6a9bc6dc53ae42759d58cbe6fc6a470d", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "b2c309ddc05d4d0ba9038c67b7ed758a", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "911ba1a97e064b569b0573c495db66f0", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "9cf52a11f6bb47e7b0a620cbfcf760e2", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "b21bb518ce6c409b8fb3acb9e7ecce6c", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "6fd3f4286b7842de850473e861f0d329", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "2f0d18925bba41ab814f011b9908379d", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "cf49886254c74702a8017b9dad2653bf", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "08a6548ef2c94b1eb5c928585aa1402f", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "c4ec1e91d0aa41e392e3a5f9fb68de82", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "bcd8b561e1614be29d2d76f4c0fdd621", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "e2f9bb5719234d0aaffcb4dda608d968", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "b2e07f38c9da49618bd473ca2ec1e273", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "73337acbf73441c48e0db02befe5559e", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "0c8511d8ef3344ba9d50b8a15d5fc61f", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "8868e0125ed448e3acfdf7fe5179b30b", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "3ada740949474e2b95abed7ff0ff63fe", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "57c6b1e2de004dddbd8b229acf541fd6", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "464ebc7c831d412093b5198b2858b781", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "d1520a5e6d0e4cbebdfb8fecfbced5db", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "4ab4f3778f274d2b8ad3444c11522045", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "ea8c73fae86d4f8e82f3e9ba30b68d5d", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "a20ba407b2654453ae6197fd40e4f35e", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "4c9518e2132c40ecaedf302f9040be83", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "1995e71811aa4682bc8eda9bc7ba95a2", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "23bb015af9074eb1a8447de2943f4638", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "22e2bf1351254262a73985655675e233", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}, {"episode_id": "V889E09-20261204T235132Z_r01_asteroid_capitalist", "guidance_event_id": "73722db33e4f47d2b95f029fd38a2a24", "guidance_request_id": "8fae1412b0ff48dda5fde73221aa5735", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `ab08e19b5eb34c46bf903aee954ebda6` at `23.001342515985016s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `801891eaa2c3408c94d028461fbcdbfd` at `23.201144799997564s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `ce7f52cfdaeb42689d19c94d88e94de4` at `23.401245713990647s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `bfc47179df7f4384b544bfaa4fd1df7b` at `23.60108146996936s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `6a9bc6dc53ae42759d58cbe6fc6a470d` at `23.80226300394861s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `b2c309ddc05d4d0ba9038c67b7ed758a` at `24.00207149895141s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `911ba1a97e064b569b0573c495db66f0` at `24.200617633003276s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `9cf52a11f6bb47e7b0a620cbfcf760e2` at `24.401281163969543s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `b21bb518ce6c409b8fb3acb9e7ecce6c` at `24.600895754992962s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `6fd3f4286b7842de850473e861f0d329` at `24.800768741988577s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `2f0d18925bba41ab814f011b9908379d` at `25.001333717955276s`.
Evidence: `episodes/V889E09-20261204T235132Z_r01_asteroid_capitalist/trace.jsonl` event `cf49886254c74702a8017b9dad2653bf` at `25.200441146967933s`.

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
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 197}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 39, "events": 895, "malformed": 0, "scene_transitions": 0, "trial_events": 856}`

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
| B-02 | Game and episode coverage | Covered | B-02 | FAIL |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | PASS |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


