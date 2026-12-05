# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E10", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: FAIL
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 0/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": false, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 0, "expected": 4, "missing": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "run_id": "V889E10-20261204T235554Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0272872681694941, "errors": [], "expected_aggregate": 0.0272872681694941, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_reference", "compatible": false, "reference": "V8.8.9-E09"}, {"classification": "incomplete_current_run", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 8269, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 2787697, "dropped": 0, "dropped_essential": 0, "events": 1332, "flush_complete": true, "flush_duration_s": 5.7978963013738394e-05, "instrumentation_overhead_s": 0.06270960217807442, "producer_overhead_s": 0.0045303875813260674, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.041160744323860854, "total_instrumentation_overhead_s": 0.06723998975940049, "trace_bytes": 2787697, "write_errors": 0, "writer_busy_s": 0.09832483081845567, "writer_terminated": true, "written": 1332}, {"bytes_written": 4650045, "dropped": 0, "dropped_essential": 0, "events": 2441, "flush_complete": true, "flush_duration_s": 7.466995157301426e-05, "instrumentation_overhead_s": 0.103174748190213, "producer_overhead_s": 0.007510506606195122, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 17, "saturation": 0, "serialization_s": 0.07346338912611827, "total_instrumentation_overhead_s": 0.11068525479640812, "trace_bytes": 4650045, "write_errors": 0, "writer_busy_s": 0.17582339572254568, "writer_terminated": true, "written": 2441}, {"bytes_written": 5420810, "dropped": 0, "dropped_essential": 0, "events": 2763, "flush_complete": true, "flush_duration_s": 5.209801020100713e-05, "instrumentation_overhead_s": 0.12769630580442026, "producer_overhead_s": 0.009156475658528507, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 29, "saturation": 0, "serialization_s": 0.09018531441688538, "total_instrumentation_overhead_s": 0.13685278146294877, "trace_bytes": 5420810, "write_errors": 0, "writer_busy_s": 0.23665962769882753, "writer_terminated": true, "written": 2763}, {"bytes_written": 3431909, "dropped": 0, "dropped_essential": 0, "events": 1729, "flush_complete": true, "flush_duration_s": 5.648599471896887e-05, "instrumentation_overhead_s": 0.07254044682485983, "producer_overhead_s": 0.004798674723133445, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 32, "saturation": 0, "serialization_s": 0.043557809374760836, "total_instrumentation_overhead_s": 0.07733912154799327, "trace_bytes": 3431909, "write_errors": 0, "writer_busy_s": 0.09201558603672311, "writer_terminated": true, "written": 1729}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1163, "mean_s": 0.047256699914015474, "p95_s": 0.100129, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1163, "mean_s": 0.0075436965218677295, "p95_s": 0.016578, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 888, "mean_s": 0.2633803316001594, "p95_s": 0.31028968846658245, "threshold_s": 2.0}`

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
Value: `{"failed_requests": 0, "in_episode_parse_failures": 2, "parse_failures": 2, "post_episode_parse_failures": 0}`
Evidence: `episodes/V889E10-20261204T235554Z_r01_cavebots/trace.jsonl` event `8c85a221d9854319bf605f917bc08fbe` at `74.78769917099271s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_off_line/trace.jsonl` event `095f2e71aac74c748bf67c9379b1913e` at `57.76347802300006s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "7ebfd137d503477894e50f9c3e6ec7a2"}, {"episode_id": "V889E10-20261204T235554Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "3e6da08bce4548d28d30b04c4b624bd0"}, {"episode_id": "V889E10-20261204T235554Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "3fd28095e2ae45659de1c77c3607763e"}, {"episode_id": "V889E10-20261204T235554Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "ce7d9fccbabb48b9bf0821eed1fe5a75"}, {"episode_id": "V889E10-20261204T235554Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "672caa149f7b40d7a1d7a3d5f64e41e1"}, {"episode_id": "V889E10-20261204T235554Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "108a8aa23a454fa3818bb5cc4fb490aa"}, {"episode_id": "V889E10-20261204T235554Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "e6b9197afaec454eb3ee827178e2019f"}, {"episode_id": "V889E10-20261204T235554Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "351de4882f444bd1a9231250a1b4d0f6"}], "proposals": 13, "requests": 15, "responses": 15, "unmatched": 8}`
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `eb7070adff4e449d8ad49abdd99879e6` at `36.13777760299854s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_blarglike/trace.jsonl` event `17a2ab2abb2c4ead9d8b9cbd3031b5f8` at `67.11981668299995s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_blarglike/trace.jsonl` event `5fa4368d2bbc488ba90055856ca37458` at `67.11986179702217s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_cavebots/trace.jsonl` event `9218a1ff5e69452392b32b024c03b48b` at `74.7877885689959s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_cavebots/trace.jsonl` event `13a60a5849324b8d9edfe9ddbea92599` at `74.78784913296113s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_off_line/trace.jsonl` event `fe1da3d1af094d74b70bd839b3bacb3c` at `57.76361668400932s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_off_line/trace.jsonl` event `3bd94061eb3749ff9e8e6f080d49325b` at `57.763649335014634s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_off_line/trace.jsonl` event `db27c29204cc41f6a9656377ce2266ab` at `57.76367432199186s`.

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
Value: `{"asteroid_capitalist": {"decision_count": 177, "lifecycle_samples": 176, "recovery": null}, "blarglike": {"decision_count": 333, "lifecycle_samples": 332, "recovery": null}, "cavebots": {"decision_count": 366, "lifecycle_samples": 365, "recovery": null}, "off_line": {"decision_count": 287, "lifecycle_samples": 286, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 71, "completed_without_physical_dispatch": 0, "cpu_opportunities": 174, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 87, "effective_actions": 71, "physical_inputs": 205, "selected_decisions": 174}, "blarglike": {"completed_actions": 145, "completed_without_physical_dispatch": 0, "cpu_opportunities": 326, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 146, "effective_actions": 145, "physical_inputs": 293, "selected_decisions": 326}, "cavebots": {"completed_actions": 121, "completed_without_physical_dispatch": 0, "cpu_opportunities": 363, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 167, "effective_actions": 121, "physical_inputs": 356, "selected_decisions": 363}, "off_line": {"completed_actions": 56, "completed_without_physical_dispatch": 0, "cpu_opportunities": 268, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 56, "effective_actions": 56, "physical_inputs": 261, "selected_decisions": 268}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5574324324324325, "execution_states": {"cancelled": 495, "completed": 393}, "terminal_executions": 888}`
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `14231aed55fb46369531948168a219f6` at `1.7403969099977985s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `7cd8bef068e94e2cb5e236f229b5bfc6` at `1.7491500930045731s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `262034d98a0f4773855ade4e01dd7983` at `2.1345133089926094s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `a532111e4b314beb980bd956d5a72647` at `2.1434216930065304s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `bab46d4801d944c688f7641d01f0716e` at `2.5390881539788097s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `cb35a21d9fc1436fa2e9b2d029576636` at `2.551888838992454s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `2a0df228a21a44b4b85e833d68af87a7` at `2.944703423010651s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `f3fc9958f7f0427fb476803517cd73b0` at `2.9558469660114497s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `e664ddba0d7f46049301b22398c28580` at `3.339331102964934s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `b6398997cc58492c8c775eb2da832b81` at `3.349631502002012s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `6f212a99578f4200a359211a9600dea6` at `3.733690919005312s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `015535c83a7d46b39f17e95d42ebb94b` at `3.744461781985592s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 1159 of 1159 eligible samples. 0 violated the rule.
Value: `{"eligible": 1159, "verified": 1159}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 5 of 5 eligible samples. 0 violated the rule.
Value: `{"eligible": 5, "verified": 5}`

### F6-03 — Macro horizon: NOT_APPLICABLE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 332 of 332 eligible samples. 0 violated the rule.
Value: `{"eligible": 332, "verified": 332}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 4}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 15, "games": {"asteroid_capitalist": {"count": 2, "median_s": 17.509529, "p95_s": 20.087867}, "blarglike": {"count": 3, "median_s": 20.475364, "p95_s": 35.696396}, "cavebots": {"count": 5, "median_s": 5.113238, "p95_s": 22.458965}, "off_line": {"count": 5, "median_s": 5.259083, "p95_s": 18.896348}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 763, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"V889E10-20261204T235554Z_r01_asteroid_capitalist": 21.131441644974984, "V889E10-20261204T235554Z_r01_blarglike": 31.313114165968727, "V889E10-20261204T235554Z_r01_cavebots": 24.382576082949527, "V889E10-20261204T235554Z_r01_off_line": 33.75906337000197}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 35.200/35.200s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 65.000/66.400s=0.979 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 73.000/73.000s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 35.2, "observed_s": 35.2}, "blarglike": {"fraction": 0.9789155673896116, "lifecycle_s": 66.3997, "observed_s": 64.99969999999999}, "cavebots": {"fraction": 1.0, "lifecycle_s": 73.00030000000001, "observed_s": 73.00030000000001}, "off_line": {"fraction": 0.0, "lifecycle_s": 57.19949999999999, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 53.000/57.199s=0.927 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 35.2, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 66.3997, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 73.00030000000001, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9265832743293211, "lifecycle_s": 57.19949999999999, "observed_s": 53.000099999999996, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"V889E10-20261204T235554Z_r01_asteroid_capitalist": 21.131441644974984, "V889E10-20261204T235554Z_r01_blarglike": 31.313114165968727, "V889E10-20261204T235554Z_r01_cavebots": 24.382576082949527, "V889E10-20261204T235554Z_r01_off_line": 33.75906337000197}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889E10-20261204T235554Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 20.201231191051193, "first_observation_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.012527974031399935, "provisional_before_first_decision": true, "validated_objective_delay_s": 20.20079043204896}, "V889E10-20261204T235554Z_r01_blarglike": {"actionable_guidance_delay_s": 30.602454474021215, "first_observation_id": "V889E10-20261204T235554Z_r01_blarglike:0", "objective_request_delay_s": 10.0077104549855, "provisional_before_first_decision": true, "validated_objective_delay_s": 30.602217609004583}, "V889E10-20261204T235554Z_r01_cavebots": {"actionable_guidance_delay_s": 22.601584183983505, "first_observation_id": "V889E10-20261204T235554Z_r01_cavebots:0", "objective_request_delay_s": 0.009013751987367868, "provisional_before_first_decision": true, "validated_objective_delay_s": 22.60135768802138}, "V889E10-20261204T235554Z_r01_off_line": {"actionable_guidance_delay_s": 33.2000845100265, "first_observation_id": "V889E10-20261204T235554Z_r01_off_line:0", "objective_request_delay_s": 14.202994450984988, "provisional_before_first_decision": true, "validated_objective_delay_s": 33.19988894299604}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `13e41913c3dc41fbb8ecb1d08119afae` at `Nones`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_blarglike/trace.jsonl` event `4954495d861740f8beaf3e11639f60e6` at `Nones`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_cavebots/trace.jsonl` event `076451ffcde4416dad3ea46d7541ad77` at `Nones`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_off_line/trace.jsonl` event `c6ee49841d8e415bac26c8fec7baacab` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 313, "association_rate": 0.0, "associations": [{"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "904baaf1087e4906b6164f45b4563bac", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "f93637a9893a420d8f7db4ccfbd276f4", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "c6631c9b0996490d9bce85f3d65a63dc", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "5fc01e577a9e441e9838f18a0ec4d902", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "643e39e62b894e0bbc700fdf7400c9eb", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "b788632b38ba4f82a9dcffa7085b42a5", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "ec0bc596215947f8b0c16b5541840e85", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "045d9985ab8e4c60a614a0673a109201", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "51b79c06e14742e7ae0c98147883d63b", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "fc7a28367b24456a8b4a15314eedafc6", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "9f7e930fcbb8473abdb874b385c0e5b3", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "5b2ac3eb1f194554858a901e138c57d8", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "9ad85c7620674c228991b6c06cc6c978", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "de8274cfb14a48138faf389d16316afa", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "b11603d9ec854fd584c86d04ace67f9a", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "88918fa189b44980bc835c0ec2bf933b", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "b12683f04e864803849186f48cee5b9b", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "79e27f6b0e7f429da6e12dbf7498000e", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "4a3b2b1048e944d1a8cba2819a6c20e0", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "0851536a5f624bac8911d1663d6a3348", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "5c1d2cdd90ca493c83e140a299e97e89", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "1decbc99756b416b8cf4b2335bc86e7a", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "6e23f2aee1ea4affb83d1d404687acef", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "b6575cae0b7046bbb100c75044d1ca41", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "69ff9f22719e43ccbb8df8c335f5e834", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "a0da6ff4908e4a71942c3bdc2df96d9c", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "c00ffd1d26b8407d87b43d4334148b93", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "3154e37aa5854b2c9412394f78728dc2", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "3da5f14b40684ef69e7e70095c869056", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "8a6a86eeac9b44119c8c968242613d7f", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "ab60402eb12343449d99e08f53557808", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}, {"episode_id": "V889E10-20261204T235554Z_r01_asteroid_capitalist", "guidance_event_id": "0b9418e4a24346e19d288c333cb139da", "guidance_request_id": "3c91f2ffc97243c2aebac6d97a629f7c", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `904baaf1087e4906b6164f45b4563bac` at `20.40117664897116s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `f93637a9893a420d8f7db4ccfbd276f4` at `20.601165180967655s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `c6631c9b0996490d9bce85f3d65a63dc` at `20.801111563981976s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `5fc01e577a9e441e9838f18a0ec4d902` at `21.0011431479943s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `643e39e62b894e0bbc700fdf7400c9eb` at `21.20152252499247s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `b788632b38ba4f82a9dcffa7085b42a5` at `21.40114294597879s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `ec0bc596215947f8b0c16b5541840e85` at `21.6010768149863s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `045d9985ab8e4c60a614a0673a109201` at `21.801329824957065s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `51b79c06e14742e7ae0c98147883d63b` at `22.000606930989306s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `fc7a28367b24456a8b4a15314eedafc6` at `22.20053337700665s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `9f7e930fcbb8473abdb874b385c0e5b3` at `22.40068289201008s`.
Evidence: `episodes/V889E10-20261204T235554Z_r01_asteroid_capitalist/trace.jsonl` event `5b2ac3eb1f194554858a901e138c57d8` at `22.601335863000713s`.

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
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 233}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 61, "events": 1067, "malformed": 0, "scene_transitions": 0, "trial_events": 1006}`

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


