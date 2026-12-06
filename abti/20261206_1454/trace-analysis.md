# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V9", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "20261206_1454_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.06198279004837104, "errors": [], "expected_aggregate": 0.06198279004837104, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: FAIL
Expected: Trace events are valid JSON objects with required fields.
Observed: Malformed JSONL lines or events missing required trace fields were found.
Value: `{"event_count": 34598, "malformed_lines": ["artifact read: /home/zodrak/gca/data/experiments/V9/20261206_1454/episodes/20261206_1454_r01_off_line/trace_metrics.json: ArtifactReadError: missing artifact: /home/zodrak/gca/data/experiments/V9/20261206_1454/episodes/20261206_1454_r01_off_line/trace_metrics.json"]}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 9465189, "dropped": 0, "dropped_essential": 0, "events": 9012, "flush_complete": true, "flush_duration_s": 9.304500417783856e-05, "instrumentation_overhead_s": 0.4323080597096123, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.18158508220221847, "total_instrumentation_overhead_s": 0.4323080597096123, "trace_bytes": 9465189, "write_errors": 0, "writer_busy_s": 1.4151927935890853, "writer_terminated": true, "written": 9012}, {"bytes_written": 7983280, "dropped": 0, "dropped_essential": 0, "events": 7725, "flush_complete": true, "flush_duration_s": 0.00014591397484764457, "instrumentation_overhead_s": 0.2923961009946652, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.14138995570829138, "total_instrumentation_overhead_s": 0.2923961009946652, "trace_bytes": 7983280, "write_errors": 0, "writer_busy_s": 0.4189087282284163, "writer_terminated": true, "written": 7725}, {"bytes_written": 8815511, "dropped": 0, "dropped_essential": 0, "events": 8670, "flush_complete": true, "flush_duration_s": 0.00024028198095038533, "instrumentation_overhead_s": 0.43335827463306487, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 12, "saturation": 0, "serialization_s": 0.17965343466494232, "total_instrumentation_overhead_s": 0.43335827463306487, "trace_bytes": 8815511, "write_errors": 0, "writer_busy_s": 1.2291125545743853, "writer_terminated": true, "written": 8670}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5994, "mean_s": 0.057069, "p95_s": 0.081, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5989, "mean_s": 0.016723777843306628, "p95_s": 0.02520187495974824, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5994, "mean_s": 0.08648, "p95_s": 0.117, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 1, "trace_errors": 1}`
Evidence: `episodes/gga-2:blarglike/trace.jsonl` event `25e6896c0d2a47d2b87f8b877bcabae2` at `2.6s`.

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

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 0, "requests": 99, "responses": 99, "unmatched": 0}`

### R-08 — Input ownership and cleanup: INSUFFICIENT_EVIDENCE
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Input ownership evidence unavailable.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-1:asteroid_capitalist:8", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}, {"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-2:blarglike:8", "game_id": "blarglike", "last_observation_id": "gga-2:blarglike:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}, {"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-3:cavebots:8", "game_id": "cavebots", "last_observation_id": "gga-3:cavebots:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}, {"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-4:off_line:8", "game_id": "off_line", "last_observation_id": "gga-4:off_line:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}]`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `3668c734a3d442baaba1773fd92bef4d` at `0.4s`.
Evidence: `episodes/gga-2:blarglike/trace.jsonl` event `8c10d90bbee5427f96a30c793ee7f576` at `0.4s`.
Evidence: `episodes/gga-3:cavebots/trace.jsonl` event `ab43b8633a8e44708cbdeb4eaaf8428c` at `0.4s`.
Evidence: `episodes/gga-4:off_line/trace.jsonl` event `288d3b018d874e0f9d6418ae8a8c7d59` at `0.4s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 1498, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 1495, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 1498, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 1498, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 0, "completed_without_physical_dispatch": null, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1494, "physical_inputs": null, "selected_decisions": 1498}, "blarglike": {"completed_actions": null, "completed_without_physical_dispatch": null, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1476, "physical_inputs": null, "selected_decisions": 1495}, "cavebots": {"completed_actions": 0, "completed_without_physical_dispatch": null, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1494, "physical_inputs": null, "selected_decisions": 1498}, "off_line": {"completed_actions": 66, "completed_without_physical_dispatch": null, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1389, "physical_inputs": null, "selected_decisions": 1498}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 66, "interrupted": 8, "started": 87}, "terminal_executions": 66}`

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
Value: `{"deadline_comparisons": 99, "games": {"asteroid_capitalist": {"count": 28, "median_s": 8.8676505, "p95_s": 14.844449}, "blarglike": {"count": 23, "median_s": 7.914051, "p95_s": 40.873918}, "cavebots": {"count": 23, "median_s": 9.658029, "p95_s": 26.352116}, "off_line": {"count": 25, "median_s": 7.418591, "p95_s": 17.790738}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"gga-1:asteroid_capitalist": 15.14014606497949, "gga-2:blarglike": 31.369279319944326, "gga-3:cavebots": 20.02414711395977, "gga-4:off_line": 30.63485589501215}}`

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
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:asteroid_capitalist": 15.14014606497949, "gga-2:blarglike": 31.369279319944326, "gga-3:cavebots": 20.02414711395977, "gga-4:off_line": 30.63485589501215}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"20261206_1454_r01_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "20261206_1454_r01_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "20261206_1454_r01_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "20261206_1454_r01_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "gga-1:asteroid_capitalist": {"actionable_guidance_delay_s": 14.901719801011495, "first_observation_id": "gga-1:asteroid_capitalist:8", "objective_request_delay_s": -0.001097422034945339, "provisional_before_first_decision": true, "validated_objective_delay_s": 14.925485389016103}, "gga-2:blarglike": {"actionable_guidance_delay_s": 31.07393839303404, "first_observation_id": "gga-2:blarglike:8", "objective_request_delay_s": 10.07683353900211, "provisional_before_first_decision": true, "validated_objective_delay_s": 31.093002159963362}, "gga-3:cavebots": {"actionable_guidance_delay_s": 19.796709743968677, "first_observation_id": "gga-3:cavebots:8", "objective_request_delay_s": -0.00162490300135687, "provisional_before_first_decision": true, "validated_objective_delay_s": 19.818642708996776}, "gga-4:off_line": {"actionable_guidance_delay_s": 30.42276424804004, "first_observation_id": "gga-4:off_line:8", "objective_request_delay_s": 10.030741582042538, "provisional_before_first_decision": true, "validated_objective_delay_s": 30.433481831976678}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261206_1454_r01_asteroid_capitalist/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/gga-2:blarglike/trace.jsonl` event `09a73ec4e365433eb2a95044ff0bdc1b` at `Nones`.
Evidence: `episodes/20261206_1454_r01_blarglike/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/gga-3:cavebots/trace.jsonl` event `43a041cab438473cb4aa54caef20e693` at `Nones`.
Evidence: `episodes/20261206_1454_r01_cavebots/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/gga-4:off_line/trace.jsonl` event `5bc4e9a3df2c4f8d924795d0b96d5b22` at `Nones`.
Evidence: `episodes/20261206_1454_r01_off_line/trace.jsonl` event `None` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 3135, "association_rate": 0.0, "associations": [{"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "66378fc97ff141b6865641a72f491014", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "d64f3f8f76744c9592728bc48f521a1e", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "239293fd00ff4424a831704c15219b6a", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "d7e44f2e6d2c4441a2fd7c1f08d5bf58", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "e8d208ea9c9d4e0fb66ed744a947da9c", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "d2410664d4e64501aa11158b6cc0ef00", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "6e78546a7cbf4f2ca64f8f45d8fa161b", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "061b3188254a42d18c69bfc5f9c2b9d8", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "22598015020348dba3da626b69c2dd66", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "a073c2fc875a4e46bc8ee4bf0600312a", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "5402fac03f424fa198899adb05b2f88e", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "e3807107948648e4ae8d0324eac49b95", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "ba64c5c4486a4248ada770b334db9683", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "919b8807360b41d0a2204f750a8015bb", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "0c36ae7bb1594882a0c58d5dbd5a32af", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "06a2e8e9d0d046ef9b7f3b362de75b55", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "dee92aab218b4e109a210994fe63404f", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "ef9f01b153554085b2fbb99794bf2a55", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "6c0cda8622374f3db3ceca268e72f35c", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "b466bce09d3b4b19bcf2d65e8669ff7b", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "5d06ba061a8b4b4caf36ac18b8eb4716", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "d2ced1be8a2a42459429539c7a4a1b68", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "6b6485150bb64d3fa67a61555111b203", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "b08b358c80e746c19ae3e8b6a3de641d", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "96177a3c95a942aaac0ee0f4848cc692", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "35b4481c97b247579da4a90e7295e2da", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "bd578512ece040adb6438c2cca7f309b", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "7f9c9c7c8ba44df4bea741fedca45ab8", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "39e7dcf061ee4c78b51794201eed42d0", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "d6e0c782586b48c28260472b97e36444", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "0463af0e56854b158502c28574cc3e93", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "c5f592ce4a6e48d08ac12fa6a9eb859e", "guidance_request_id": "75078aa29f9b4a249e50488d46d8f35f", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `66378fc97ff141b6865641a72f491014` at `15.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d64f3f8f76744c9592728bc48f521a1e` at `15.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `239293fd00ff4424a831704c15219b6a` at `15.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d7e44f2e6d2c4441a2fd7c1f08d5bf58` at `15.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e8d208ea9c9d4e0fb66ed744a947da9c` at `16.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d2410664d4e64501aa11158b6cc0ef00` at `16.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `6e78546a7cbf4f2ca64f8f45d8fa161b` at `16.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `061b3188254a42d18c69bfc5f9c2b9d8` at `16.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `22598015020348dba3da626b69c2dd66` at `16.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a073c2fc875a4e46bc8ee4bf0600312a` at `17.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `5402fac03f424fa198899adb05b2f88e` at `17.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e3807107948648e4ae8d0324eac49b95` at `17.4s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 18/18.
Value: `{"discovery_events": 18, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 18}`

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
Value: `{"context_reuses": 0, "events": 5921, "malformed": 0, "scene_transitions": 4, "trial_events": 5917}`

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
| F6-05 | Macro completion and interruption consistency | Partial | R-07 | PASS |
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
| F7-08 | Execution completion and cancellation | Partial | R-07 | PASS |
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
| M-01 | Model request and response completeness | Partial | R-07 | PASS |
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
| T-06 | Request, proposal and execution lifecycle reconciliation | Covered | R-07 | PASS |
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


