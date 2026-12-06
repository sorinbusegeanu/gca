# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V9", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: FAIL
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 0/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": false, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 0, "expected": 4, "missing": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "run_id": "20261206_1136_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": [], "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_current_run", "compatible": false, "reference": "V8.8.9"}, {"classification": "incomplete_current_run", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: FAIL
Expected: Trace events are valid JSON objects with required fields.
Observed: Malformed JSONL lines or events missing required trace fields were found.
Value: `{"event_count": 33737, "malformed_lines": ["artifact read: /home/zodrak/gca/data/experiments/V9/20261206_1136/episodes/20261206_1136_r01_off_line/trace_metrics.json: ArtifactReadError: missing artifact: /home/zodrak/gca/data/experiments/V9/20261206_1136/episodes/20261206_1136_r01_off_line/trace_metrics.json"]}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 9493946, "dropped": 0, "dropped_essential": 0, "events": 8993, "flush_complete": true, "flush_duration_s": 2.6249908842146397e-06, "instrumentation_overhead_s": 0.46188774378970265, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.20894900267012417, "total_instrumentation_overhead_s": 0.46188774378970265, "trace_bytes": 9493946, "write_errors": 0, "writer_busy_s": 1.7527274378808215, "writer_terminated": true, "written": 8993}, {"bytes_written": 8645771, "dropped": 0, "dropped_essential": 0, "events": 8309, "flush_complete": true, "flush_duration_s": 0.00011356297181919217, "instrumentation_overhead_s": 0.3674498179461807, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.1717550415196456, "total_instrumentation_overhead_s": 0.3674498179461807, "trace_bytes": 8645771, "write_errors": 0, "writer_busy_s": 0.9901873880298808, "writer_terminated": true, "written": 8309}, {"bytes_written": 8774474, "dropped": 0, "dropped_essential": 0, "events": 8580, "flush_complete": true, "flush_duration_s": 0.0003228769637644291, "instrumentation_overhead_s": 0.5102017885074019, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 17, "saturation": 0, "serialization_s": 0.20060169621137902, "total_instrumentation_overhead_s": 0.5102017885074019, "trace_bytes": 8774474, "write_errors": 0, "writer_busy_s": 1.4803306539542973, "writer_terminated": true, "written": 8580}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5993, "mean_s": 0.061955, "p95_s": 0.0917, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5988, "mean_s": 0.01960317532615671, "p95_s": 0.033623022958636284, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5993, "mean_s": 0.096518, "p95_s": 0.1447, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 1, "trace_errors": 1}`
Evidence: `episodes/gga-2:blarglike/trace.jsonl` event `ffc7d33c6b354359985e047c41db640e` at `2.8s`.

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
Value: `{"missing_terminals": [{"episode_id": "gga-4:off_line", "expected": "response or inference terminal", "id": "1bd4706a1ac645999c47619576b1d619"}], "proposals": 0, "requests": 106, "responses": 105, "unmatched": 1}`
Evidence: `episodes/gga-4:off_line/trace.jsonl` event `f3f2f61112f54ae9822b290e9542d1cc` at `280.4s`.

### R-08 — Input ownership and cleanup: INSUFFICIENT_EVIDENCE
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Input ownership evidence unavailable.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-1:asteroid_capitalist:8", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}, {"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-2:blarglike:8", "game_id": "blarglike", "last_observation_id": "gga-2:blarglike:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}, {"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-3:cavebots:8", "game_id": "cavebots", "last_observation_id": "gga-3:cavebots:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}, {"duration_s": 299.4, "end_s": 299.8, "first_observation_id": "gga-4:off_line:8", "game_id": "off_line", "last_observation_id": "gga-4:off_line:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.4}]`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `ed908f3dc3194432b16ef801b8b2a011` at `0.4s`.
Evidence: `episodes/gga-2:blarglike/trace.jsonl` event `f70c7db01f174e4e8815ceb6419144e6` at `0.4s`.
Evidence: `episodes/gga-3:cavebots/trace.jsonl` event `9ae51289f8e745f5a66998a614a2096f` at `0.4s`.
Evidence: `episodes/gga-4:off_line/trace.jsonl` event `f9f13c8ad5df433aa259324166e07d83` at `0.4s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 1497, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 1495, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 1498, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 1498, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 0, "completed_without_physical_dispatch": null, "cpu_opportunities": 1497, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1490, "physical_inputs": null, "selected_decisions": 1497}, "blarglike": {"completed_actions": 0, "completed_without_physical_dispatch": null, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1471, "physical_inputs": null, "selected_decisions": 1495}, "cavebots": {"completed_actions": 0, "completed_without_physical_dispatch": null, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1492, "physical_inputs": null, "selected_decisions": 1498}, "off_line": {"completed_actions": 77, "completed_without_physical_dispatch": null, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 1373, "physical_inputs": null, "selected_decisions": 1498}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 77, "interrupted": 19, "started": 114}, "terminal_executions": 77}`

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
Value: `{"deadline_comparisons": 105, "games": {"asteroid_capitalist": {"count": 29, "median_s": 7.07826, "p95_s": 16.613233}, "blarglike": {"count": 30, "median_s": 8.014790000000001, "p95_s": 33.874384}, "cavebots": {"count": 25, "median_s": 10.052274, "p95_s": 23.084711}, "off_line": {"count": 21, "median_s": 6.91668, "p95_s": 21.47734}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"gga-1:asteroid_capitalist": 19.570198381959926, "gga-2:blarglike": 34.32596051302971, "gga-3:cavebots": 19.00926777900895, "gga-4:off_line": 29.632797778991517}}`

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
Value: `{"attributed": 0, "covered": 0, "cues": 1, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:asteroid_capitalist": 19.570198381959926, "gga-2:blarglike": 34.32596051302971, "gga-3:cavebots": 19.00926777900895, "gga-4:off_line": 29.632797778991517}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"20261206_1136_r01_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "20261206_1136_r01_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "20261206_1136_r01_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "gga-1:asteroid_capitalist": {"actionable_guidance_delay_s": 19.327843450999353, "first_observation_id": "gga-1:asteroid_capitalist:8", "objective_request_delay_s": -0.0010865720105357468, "provisional_before_first_decision": true, "validated_objective_delay_s": 19.353544167010114}, "gga-2:blarglike": {"actionable_guidance_delay_s": 34.03601063997485, "first_observation_id": "gga-2:blarglike:8", "objective_request_delay_s": 10.043742473004386, "provisional_before_first_decision": true, "validated_objective_delay_s": 34.05617286602501}, "gga-3:cavebots": {"actionable_guidance_delay_s": 18.78214421699522, "first_observation_id": "gga-3:cavebots:8", "objective_request_delay_s": -0.000681361008901149, "provisional_before_first_decision": true, "validated_objective_delay_s": 18.802900711016264}, "gga-4:off_line": {"actionable_guidance_delay_s": 29.421659497951623, "first_observation_id": "gga-4:off_line:8", "objective_request_delay_s": 10.030435109976679, "provisional_before_first_decision": true, "validated_objective_delay_s": 29.43306092201965}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a65e07297be04049aeedc4b86292fa4c` at `Nones`.
Evidence: `episodes/20261206_1136_r01_asteroid_capitalist/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/gga-2:blarglike/trace.jsonl` event `502622061d0d487f8c210552ae46ef67` at `Nones`.
Evidence: `episodes/20261206_1136_r01_blarglike/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/gga-3:cavebots/trace.jsonl` event `5e359ca06fa145a48676cd625ef3ab4e` at `Nones`.
Evidence: `episodes/20261206_1136_r01_cavebots/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/gga-4:off_line/trace.jsonl` event `732c950f93994a38919698b57f8affc5` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 3460, "association_rate": 0.0, "associations": [{"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "4301c13057a14f41984e541ca3a2075f", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "17c4f83ddbd24080aee94db90f71253d", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "4edbe5dad55d472493c7e79954f66485", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "6a1ac077229048919ce41e482d2090cf", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "f88aac70c01f40bfb27799cc5581e5d0", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "0571c586e52b44e58047a24f9a8ff807", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "204b8a173fbb4667a34d03abed8d9f33", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "b6a7f20644ae47979d8874683e4752bc", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "426a8b7917d542afa321d5b925573fed", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "e06322a0340d4199b7b781291e39cd85", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "795f5b80701b4b63aa307931b385c730", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "8edc425044184117b4ecd7ea016af166", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "edcea0117da045558eed3544ce8409c5", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "1f9becfe79154d4ba8d20fe3c9a7bafd", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "967b57ba570e4847afad59af0acb5f86", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "0182b01185c742fdbe2bb89470230428", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "18cc8329d66f4795b8fafd26bda73920", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "42340e809ef245c5b51a895c7e7b7ca7", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "d6acd65223b94f6ca98f556738774fbd", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "ac30d74ff36f490ea061322b50a39edb", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "98b571bf043e49638231432b3e0a8a7f", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "45c668a1041b40bba5c6cd24fb4f9780", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "fdf7c03e58a84ce3a49f6ec761adde9e", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "2aca7ac9495a4aebaec651cb0f1b33d6", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "02345ce7687a4d7a847cd3f56bc4337a", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "09ad7b74757e43a2941f3da1605f6484", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "26c80bff86bf43709b606ad533adfe69", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "15161d1098174fdb8f33285410b8140a", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "509168077f334e5bb6015ea316522384", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "4a8616850db04ba5aacb9474a4f094b5", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "bfdd8d4ddd954f7fa569db7e090e46bb", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}, {"episode_id": "gga-1:asteroid_capitalist", "guidance_event_id": "a78f147763ce49ed81ad300fe09bca2b", "guidance_request_id": "27a05784814d42af8d26146ba3de1dcd", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `4301c13057a14f41984e541ca3a2075f` at `19.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `17c4f83ddbd24080aee94db90f71253d` at `19.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `4edbe5dad55d472493c7e79954f66485` at `20.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `6a1ac077229048919ce41e482d2090cf` at `20.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f88aac70c01f40bfb27799cc5581e5d0` at `20.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `0571c586e52b44e58047a24f9a8ff807` at `20.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `204b8a173fbb4667a34d03abed8d9f33` at `20.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `b6a7f20644ae47979d8874683e4752bc` at `21.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `426a8b7917d542afa321d5b925573fed` at `21.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e06322a0340d4199b7b781291e39cd85` at `21.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `795f5b80701b4b63aa307931b385c730` at `21.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `8edc425044184117b4ecd7ea016af166` at `21.8s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 22/22.
Value: `{"discovery_events": 22, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 22}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 0}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 5800, "malformed": 0, "scene_transitions": 5, "trial_events": 5795}`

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
| B-02 | Game and episode coverage | Covered | B-02 | FAIL |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | PASS |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


