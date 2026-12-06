# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 10.76224900316447, "source_observations_complete": true, "updates": 5988}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `bda72045774b44fa876bcb920eeb1687` at `0.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `097dba8538944f05a712867ce32e2f48` at `0.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a1b1bf6515cc424195bf2d0399bb7817` at `0.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a72708431bae40989502d428f3d9c767` at `1.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f8ea6b273aa141c5957ee0969a71a019` at `1.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `2202cba62619454c80e268df6ae0ce09` at `1.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `401539be516942d7aab6b352d7fbdbd0` at `1.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `53026648417e47429702ea285fb6f92c` at `1.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `448e3f9376534832bc6440edbf188ea0` at `2.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `3876ec88df2742c095be3b1a18b7f9ec` at `2.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `3ee5a20a6a3c402c90803b0c99c77117` at `2.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `4e70179757094d8ca9714ca04b23ab61` at `2.6s`.

### S-02 — Input-grounded player identity evidence: INSUFFICIENT_EVIDENCE
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 0, "physical_input_events": 0, "spatial_updates": 5988}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "20261206_1618_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0577803786100441, "errors": [], "expected_aggregate": 0.0577803786100441, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V9"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: FAIL
Expected: Trace events are valid JSON objects with required fields.
Observed: Malformed JSONL lines or events missing required trace fields were found.
Value: `{"event_count": 41170, "malformed_lines": ["artifact read: /home/zodrak/gca/data/experiments/V10/20261206_1618/episodes/20261206_1618_r01_off_line/trace_metrics.json: ArtifactReadError: missing artifact: /home/zodrak/gca/data/experiments/V10/20261206_1618/episodes/20261206_1618_r01_off_line/trace_metrics.json"]}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 11779275, "dropped": 0, "dropped_essential": 0, "events": 10437, "flush_complete": true, "flush_duration_s": 0.0001143860281445086, "instrumentation_overhead_s": 0.41252805694239214, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.20954557607183233, "total_instrumentation_overhead_s": 0.41252805694239214, "trace_bytes": 11779275, "write_errors": 0, "writer_busy_s": 1.4606940568774007, "writer_terminated": true, "written": 10437}, {"bytes_written": 10893760, "dropped": 0, "dropped_essential": 0, "events": 9805, "flush_complete": true, "flush_duration_s": 0.00032843800727277994, "instrumentation_overhead_s": 0.3568198276916519, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.17088925535790622, "total_instrumentation_overhead_s": 0.3568198276916519, "trace_bytes": 10893760, "write_errors": 0, "writer_busy_s": 0.743459768651519, "writer_terminated": true, "written": 9805}, {"bytes_written": 10756702, "dropped": 0, "dropped_essential": 0, "events": 9938, "flush_complete": true, "flush_duration_s": 5.0655973609536886e-05, "instrumentation_overhead_s": 0.3632439930806868, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.1826327018206939, "total_instrumentation_overhead_s": 0.3632439930806868, "trace_bytes": 10756702, "write_errors": 0, "writer_busy_s": 0.8135129868751392, "writer_terminated": true, "written": 9938}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5992, "mean_s": 0.05726, "p95_s": 0.0813, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5988, "mean_s": 0.02267304590759006, "p95_s": 0.0353551100124605, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5992, "mean_s": 0.092533, "p95_s": 0.1241, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: INSUFFICIENT_EVIDENCE
Expected: Model inference and response parsing complete successfully.
Observed: No inference lifecycle evidence.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0}`

### T-04 — Tactical recommendation age and processing stages: INSUFFICIENT_EVIDENCE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is unavailable s; successful requests 0/0; stage samples 0.
Value: `{"recommendation_age_s": {}, "stage_latency_s": {}, "submitted": 0, "successful": 0}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 0, "selected": 0, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "gga-4:off_line", "expected": "response or inference terminal", "id": "3e9caff6f09f4fe6821eb321e6f81d0c"}], "proposals": 0, "requests": 96, "responses": 95, "unmatched": 1}`
Evidence: `episodes/gga-4:off_line/trace.jsonl` event `149c198e913e4ded9005ed7aeab9e5f8` at `297.0s`.

### R-08 — Input ownership and cleanup: INSUFFICIENT_EVIDENCE
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Input ownership evidence unavailable.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-1:asteroid_capitalist:8", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}, {"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-2:blarglike:8", "game_id": "blarglike", "last_observation_id": "gga-2:blarglike:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}, {"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-3:cavebots:8", "game_id": "cavebots", "last_observation_id": "gga-3:cavebots:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}, {"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-4:off_line:8", "game_id": "off_line", "last_observation_id": "gga-4:off_line:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}]`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `b8ca83a8862a418c9e1ef0b376ae9515` at `0.4s`.
Evidence: `episodes/gga-2:blarglike/trace.jsonl` event `855eb0091aee4906be89feb03596912f` at `0.4s`.
Evidence: `episodes/gga-3:cavebots/trace.jsonl` event `d9f98b8ef6914ec884322a9a634cf2fd` at `0.4s`.
Evidence: `episodes/gga-4:off_line/trace.jsonl` event `9f93885df1524421a72594f3cd9e4b68` at `0.4s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 1496, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 1496, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 1498, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 1498, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 0, "completed_without_physical_dispatch": null, "cpu_opportunities": 1496, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1492, "physical_inputs": null, "selected_decisions": 1496}, "blarglike": {"completed_actions": 0, "completed_without_physical_dispatch": null, "cpu_opportunities": 1496, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1473, "physical_inputs": null, "selected_decisions": 1496}, "cavebots": {"completed_actions": 0, "completed_without_physical_dispatch": null, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1494, "physical_inputs": null, "selected_decisions": 1498}, "off_line": {"completed_actions": 105, "completed_without_physical_dispatch": null, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1337, "physical_inputs": null, "selected_decisions": 1498}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 105, "interrupted": 14, "started": 143}, "terminal_executions": 105}`

### F2-02 — Screenshot freshness: NOT_APPLICABLE
Expected: Decision starts within 200 ms after capture completion.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F5-03 — Proposal freshness: NOT_APPLICABLE
Expected: Recorded acceptance age is within its configured budget.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-03 — Macro horizon: NOT_APPLICABLE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F7-07 — Dispatch reconciliation: NOT_APPLICABLE
Expected: Supported completed commands have a matching physical dispatch.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: INSUFFICIENT_EVIDENCE
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 0}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 94, "games": {"asteroid_capitalist": {"count": 27, "median_s": 6.947669, "p95_s": 14.72277}, "blarglike": {"count": 20, "median_s": 8.9184655, "p95_s": 44.372749}, "cavebots": {"count": 20, "median_s": 9.879667, "p95_s": 27.628064}, "off_line": {"count": 27, "median_s": 7.818416, "p95_s": 17.933137}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"gga-1:asteroid_capitalist": 14.88798521598801, "gga-2:blarglike": 32.087170459970366, "gga-3:cavebots": 18.804160968982615, "gga-4:off_line": 28.21955734596122}}`

### E-01 — Lifecycle uncertainty: INSUFFICIENT_EVIDENCE
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{}`

### E-02 — Recovery exhaustion: INSUFFICIENT_EVIDENCE
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 2, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:asteroid_capitalist": 14.88798521598801, "gga-2:blarglike": 32.087170459970366, "gga-3:cavebots": 18.804160968982615, "gga-4:off_line": 28.21955734596122}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"20261206_1618_r01_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "20261206_1618_r01_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "20261206_1618_r01_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "20261206_1618_r01_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "gga-1:asteroid_capitalist": {"actionable_guidance_delay_s": 14.645964208000805, "first_observation_id": "gga-1:asteroid_capitalist:8", "objective_request_delay_s": -0.0010926329996436834, "provisional_before_first_decision": true, "validated_objective_delay_s": 14.66920060000848}, "gga-2:blarglike": {"actionable_guidance_delay_s": 31.79310972400708, "first_observation_id": "gga-2:blarglike:8", "objective_request_delay_s": 10.25889635301428, "provisional_before_first_decision": true, "validated_objective_delay_s": 31.811477459967136}, "gga-3:cavebots": {"actionable_guidance_delay_s": 18.575244582025334, "first_observation_id": "gga-3:cavebots:8", "objective_request_delay_s": -0.002710054977796972, "provisional_before_first_decision": true, "validated_objective_delay_s": 18.599624038964976}, "gga-4:off_line": {"actionable_guidance_delay_s": 28.005952757026535, "first_observation_id": "gga-4:off_line:8", "objective_request_delay_s": 10.02088950999314, "provisional_before_first_decision": true, "validated_objective_delay_s": 28.01553073298419}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261206_1618_r01_asteroid_capitalist/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/gga-2:blarglike/trace.jsonl` event `609876d5caa44850bed9de51500f60fd` at `Nones`.
Evidence: `episodes/20261206_1618_r01_blarglike/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/gga-3:cavebots/trace.jsonl` event `9b61309baa554d83aff6f0cbb22684ad` at `Nones`.
Evidence: `episodes/20261206_1618_r01_cavebots/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/gga-4:off_line/trace.jsonl` event `728b82b17a5e403dbbd9511e0e35b93f` at `Nones`.
Evidence: `episodes/20261206_1618_r01_off_line/trace.jsonl` event `None` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 3501, "association_rate": 0.0, "associations": [{"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "fbde034d691b4720aed05810e21da5a5", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "99761d79954442b8bc04695ab02ad336", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "e3e3504f737b4694972994b5d87644e6", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "f9b404bbc8f744468175b6b29430d6a6", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "dca9881ade884e6ca22fd2a4a6bde160", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "6de7da5f7142439cadc93ce82cd4cd77", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "a73ccdeffb4f4233a6b65cc7409772ca", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "c39d513de4c445d4ad95aebbfd559191", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "ed38bfd256b84ca3b387e43e418df26e", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "d00b605f98844235936c5120657e6930", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "34a2f76a6e2249b7b604e47839569963", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "7bb11b51ceb24022bec7409a40e0a5fd", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "76ca2ea3178b4370bdfaf507e31e603c", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "ef6b19d62c604ddabd8dd8918366ada5", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "a6eaa55395e6471687dcd9eb67c7e3e2", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "06accc36668f4e2c9377b8b7927f327f", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "1e5b9fcf3e034330b34dcde2c37b694d", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "234fc11711ba4a20b988470481bbe94c", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "0342ce5567f54bbca84ca37244f930e9", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "b1251e97a190402980a06c8f9949b1e1", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "b783b0bdcb5744f99caeb0772b4920f0", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "6aea94a0b6ba45b69a04af814c03b399", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "ceb17b268d844eb48ab37f8eb6425d3d", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "4b05c687599e44da911fbeb0e337d93b", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "abffa89593654f61a3198bfea276f54a", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "4e2a99cd553d43d7b2c683a4d127fd26", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "75964e7dacc145f6b0e957a395b2564a", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "e03684e0e17d4246853ed545483d5e49", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "14a21b7bc8fd45bc99885f0f0ae5a8d5", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "390ddb95381a45ccbba227ddf45a71ba", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "9b9866cbca354dccab51c4a325419fde", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "b3206a0404ea4bf9a059c935b66a4382", "guidance_request_id": "7ad023bb8b264c5d9ad3e10eeb2f919b", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `fbde034d691b4720aed05810e21da5a5` at `15.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `99761d79954442b8bc04695ab02ad336` at `15.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e3e3504f737b4694972994b5d87644e6` at `15.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f9b404bbc8f744468175b6b29430d6a6` at `15.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `dca9881ade884e6ca22fd2a4a6bde160` at `15.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `6de7da5f7142439cadc93ce82cd4cd77` at `16.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a73ccdeffb4f4233a6b65cc7409772ca` at `16.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `c39d513de4c445d4ad95aebbfd559191` at `16.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `ed38bfd256b84ca3b387e43e418df26e` at `16.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d00b605f98844235936c5120657e6930` at `16.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `34a2f76a6e2249b7b604e47839569963` at `17.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `7bb11b51ceb24022bec7409a40e0a5fd` at `17.2s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 21/21.
Value: `{"discovery_events": 21, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 21}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 1204}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 5970, "malformed": 0, "scene_transitions": 5, "trial_events": 5965}`

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Covered | F1-01 | PASS |
| F1-02 | Objective updates preserve provenance | Unimplemented | — | — |
| F1-03 | Objective consistency across strategy updates | Unimplemented | — | — |
| F1-04 | Intermediate objectives have observable completion criteria | Unimplemented | — | — |
| F1-05 | Objective changes have supporting evidence | Unimplemented | — | — |
| F1-06 | Completed or obsolete objectives are retired appropriately | Unimplemented | — | — |
| F2-01 | Screenshot availability and integrity | Missing evidence | F2-01 | INSUFFICIENT_EVIDENCE |
| F2-02 | Screenshot freshness at decision time | Not applicable | F2-02 | NOT_APPLICABLE |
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
| F5-03 | Strategic proposal freshness | Not applicable | F5-03 | NOT_APPLICABLE |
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
| F6-04 | Macro activation and rejection reasons | Missing evidence | F6-04 | INSUFFICIENT_EVIDENCE |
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
| F7-06 | Exclusive execution ownership | Missing evidence | R-08 | INSUFFICIENT_EVIDENCE |
| F7-07 | Intended versus dispatched input consistency | Not applicable | F7-07 | NOT_APPLICABLE |
| F7-08 | Execution completion and cancellation | Partial | R-07 | WARNING |
| F7-09 | Key and mouse release correctness | Missing evidence | R-08 | INSUFFICIENT_EVIDENCE |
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
| M-02 | Response contract and schema validity | Missing evidence | R-06 | INSUFFICIENT_EVIDENCE |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Missing evidence | R-06 | INSUFFICIENT_EVIDENCE |
| M-05 | Inference latency and latency outliers | Covered | M-05 | PASS |
| M-06 | Context budget utilization | Unimplemented | — | — |
| M-07 | Redundant prompts, screenshots and history | Unimplemented | — | — |
| M-08 | Useful proposal generation relative to inference workload | Unimplemented | — | — |
| T-01 | Trace schema and required fields | Covered | T-01 | FAIL |
| T-02 | Event ID uniqueness | Covered | T-02 | PASS |
| T-03 | Event sequence integrity | Covered | T-02 | PASS |
| T-04 | Timestamp consistency | Unimplemented | — | — |
| T-05 | Correlation ID and reference integrity | Unimplemented | — | — |
| T-06 | Request, proposal and execution lifecycle reconciliation | Covered | R-07 | WARNING |
| T-07 | Trace drops, persistence errors and completeness | Partial | T-03 | PASS |
| T-08 | Consistency between traces and reported aggregate metrics | Partial | R-12 | FAIL |
| B-01 | Benchmark configuration matches declared protocol | Covered | B-01 | PASS |
| B-02 | Game and episode coverage | Covered | B-02 | PASS |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | PASS |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


