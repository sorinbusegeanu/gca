# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "gcastarter", "benchmark_version": "V4.5.107-GCA-Starter", "duration_override_s": 30.0, "duration_s_per_game": 30.0, "games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "headless": true, "model": "qwen4-35b-a3b-compact", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "20261231T134831Z_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.017432822947787738, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.017432822947787738, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "historical_context", "compatible": false, "reference": "V4.5.106-GCA-Starter"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V4.5.52-GCA-Starter"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 7898, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 923, "http_requests": 2, "model_calls": 2, "prompt_tokens": 16752}, "bytes_written": 11064574, "dropped": 0, "dropped_essential": 0, "events": 1882, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0001194649375975132, "instrumentation_overhead_s": 0.30518036405555904, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.0855275911744684, "total_instrumentation_overhead_s": 0.30518036405555904, "trace_bytes": 11064574, "trace_writer": {"bytes_written": 11064574, "dropped": 0, "dropped_essential": 0, "events": 1882, "flush_complete": true, "flush_duration_s": 0.0001194649375975132, "instrumentation_overhead_s": 0.30518036405555904, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.0855275911744684, "total_instrumentation_overhead_s": 0.30518036405555904, "trace_bytes": 11064574, "write_errors": 0, "writer_busy_s": 0.22905615018680692, "writer_terminated": true, "written": 1882}, "write_errors": 0, "writer_busy_s": 0.22905615018680692, "writer_terminated": true, "written": 1882}, {"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 549, "http_requests": 2, "model_calls": 2, "prompt_tokens": 18228}, "bytes_written": 3374670, "dropped": 0, "dropped_essential": 0, "events": 1962, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0001176509540528059, "instrumentation_overhead_s": 0.13024119986221194, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.04254038259387016, "total_instrumentation_overhead_s": 0.13024119986221194, "trace_bytes": 3374670, "trace_writer": {"bytes_written": 3374670, "dropped": 0, "dropped_essential": 0, "events": 1962, "flush_complete": true, "flush_duration_s": 0.0001176509540528059, "instrumentation_overhead_s": 0.13024119986221194, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.04254038259387016, "total_instrumentation_overhead_s": 0.13024119986221194, "trace_bytes": 3374670, "write_errors": 0, "writer_busy_s": 0.2932901594322175, "writer_terminated": true, "written": 1962}, "write_errors": 0, "writer_busy_s": 0.2932901594322175, "writer_terminated": true, "written": 1962}, {"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 773, "http_requests": 2, "model_calls": 2, "prompt_tokens": 17563}, "bytes_written": 10555051, "dropped": 0, "dropped_essential": 0, "events": 1332, "finalized": true, "flush_complete": true, "flush_duration_s": 8.496013469994068e-05, "instrumentation_overhead_s": 0.2989672359544784, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 10, "saturation": 0, "serialization_s": 0.07068490888923407, "total_instrumentation_overhead_s": 0.2989672359544784, "trace_bytes": 10555051, "trace_writer": {"bytes_written": 10555051, "dropped": 0, "dropped_essential": 0, "events": 1332, "flush_complete": true, "flush_duration_s": 8.496013469994068e-05, "instrumentation_overhead_s": 0.2989672359544784, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 10, "saturation": 0, "serialization_s": 0.07068490888923407, "total_instrumentation_overhead_s": 0.2989672359544784, "trace_bytes": 10555051, "write_errors": 0, "writer_busy_s": 0.24062898801639676, "writer_terminated": true, "written": 1332}, "write_errors": 0, "writer_busy_s": 0.24062898801639676, "writer_terminated": true, "written": 1332}, {"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 813, "http_requests": 2, "model_calls": 2, "prompt_tokens": 5136}, "bytes_written": 4640832, "dropped": 0, "dropped_essential": 0, "events": 2621, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00010907510295510292, "instrumentation_overhead_s": 0.13106404012069106, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.04754777392372489, "total_instrumentation_overhead_s": 0.13106404012069106, "trace_bytes": 4640832, "trace_writer": {"bytes_written": 4640832, "dropped": 0, "dropped_essential": 0, "events": 2621, "flush_complete": true, "flush_duration_s": 0.00010907510295510292, "instrumentation_overhead_s": 0.13106404012069106, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.04754777392372489, "total_instrumentation_overhead_s": 0.13106404012069106, "trace_bytes": 4640832, "write_errors": 0, "writer_busy_s": 0.13392068608663976, "writer_terminated": true, "written": 2621}, "write_errors": 0, "writer_busy_s": 0.13392068608663976, "writer_terminated": true, "written": 2621}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 457, "mean_s": 0.054852, "p95_s": 0.0753, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 384, "mean_s": 0.06105117148520852, "p95_s": 0.18265129905194044, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 457, "mean_s": 0.149874, "p95_s": 0.2841, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 69, "trace_errors": 69}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `7066e1df8c314777a2e75f4eeaef068f` at `16.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `41ddcc3d3a4f4a8ea272283ddf9a3a76` at `16.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `67149996cb434cd2881e825e9b0896ba` at `17.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `90e9f73f33a84025ae53817b961fdf66` at `17.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `bc57194cdf1145608e0aa795f8cf8a87` at `17.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `0f2fd04234d5450fb94daa29dba91b96` at `18.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a2057d8e08e046d9b426b8f19abee4e1` at `18.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `eea1aab3780c405ea6009705801829d0` at `19.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f386a0696b1b4e968cdf3ad94155ba31` at `19.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `fdef41a6e75844f39677072c3ef0d716` at `19.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `b4a14830a6804875909d0302eedaeee4` at `20.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `0fc80e808f764f8fbc288ff748ba08c3` at `20.6s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 8, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 8, "successful_responses": 8, "valid_empty_actions": 0, "valid_empty_requests": 0}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 8, "responses": 8, "unmatched": 0}`

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "official_executor_teardown": {"count": 0, "samples": []}, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: PASS
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 75, "lifecycle_owner_samples": 75, "lifecycle_samples": 75, "recovery": null}, "blarglike": {"decision_count": 93, "lifecycle_owner_samples": 93, "lifecycle_samples": 93, "recovery": null}, "cavebots": {"decision_count": 67, "lifecycle_owner_samples": 67, "lifecycle_samples": 67, "recovery": null}, "off_line": {"decision_count": 149, "lifecycle_owner_samples": 149, "lifecycle_samples": 149, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "asteroid_capitalist": {"completed_actions": 24, "completed_execution_ids": {"count": 24, "samples": ["09586d30c1154df4977ad4e687329e2b", "0b3794cbff3546baa831ea31d107fb72", "0dfb42949c08485ca64765ced2023dca", "29642bcc297040309230c867ce957b9c", "35b8ba67203f41c39b9c7f328c5754bf"]}, "completed_programs": 24, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 28, "cpu_suppressed_by_lifecycle": 28, "dispatched_actions": 28, "effective_actions": 24, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 28, "samples": ["013416e22ab741aeb40c604fffd3577e", "09586d30c1154df4977ad4e687329e2b", "0b3794cbff3546baa831ea31d107fb72", "0dfb42949c08485ca64765ced2023dca", "1274f172e812432ea8945b6413a4002c"]}, "physical_inputs": 44, "selected_action_decisions": 28, "selected_decisions": 75, "selected_execution_ids": {"count": 28, "samples": ["013416e22ab741aeb40c604fffd3577e", "09586d30c1154df4977ad4e687329e2b", "0b3794cbff3546baa831ea31d107fb72", "0dfb42949c08485ca64765ced2023dca", "1274f172e812432ea8945b6413a4002c"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}, "blarglike": {"completed_actions": 46, "completed_execution_ids": {"count": 46, "samples": ["04feb858a9354aa3923d9e2c2a056602", "06d1080fa60d42f78927fd2f5a5cfe67", "0e9bb695821e49ecb027bc5faf59e1f2", "2c5d3d8755974abb8116f4b8de5ed51a", "3160147cbbd24a4c8c3ac4d6444fd89b"]}, "completed_programs": 46, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 47, "cpu_suppressed_by_lifecycle": 47, "dispatched_actions": 46, "effective_actions": 46, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 46, "samples": ["04feb858a9354aa3923d9e2c2a056602", "06d1080fa60d42f78927fd2f5a5cfe67", "0e9bb695821e49ecb027bc5faf59e1f2", "2c5d3d8755974abb8116f4b8de5ed51a", "3160147cbbd24a4c8c3ac4d6444fd89b"]}, "physical_inputs": 46, "selected_action_decisions": 47, "selected_decisions": 93, "selected_execution_ids": {"count": 47, "samples": ["04feb858a9354aa3923d9e2c2a056602", "06d1080fa60d42f78927fd2f5a5cfe67", "0e9bb695821e49ecb027bc5faf59e1f2", "2c5d3d8755974abb8116f4b8de5ed51a", "3160147cbbd24a4c8c3ac4d6444fd89b"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}, "cavebots": {"completed_actions": 8, "completed_execution_ids": {"count": 8, "samples": ["138ac0b9ad934146a88b7dd82c84adb7", "39c2ff3a4d414bfca2e544e6dd0e3c82", "55549120ef9148d59a55c2c606deb32d", "7c11a886808340c2b513d102e2a20d85", "82fba1d392ec4b8e82eff2b8b3537613"]}, "completed_programs": 8, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 23, "cpu_suppressed_by_lifecycle": 23, "dispatched_actions": 23, "effective_actions": 8, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 23, "samples": ["138ac0b9ad934146a88b7dd82c84adb7", "278fdc7e487a48f783bfe892256ebf96", "39c2ff3a4d414bfca2e544e6dd0e3c82", "40f8e9477dd2421cb8ce9682ce359f25", "55549120ef9148d59a55c2c606deb32d"]}, "physical_inputs": 23, "selected_action_decisions": 23, "selected_decisions": 67, "selected_execution_ids": {"count": 23, "samples": ["138ac0b9ad934146a88b7dd82c84adb7", "278fdc7e487a48f783bfe892256ebf96", "39c2ff3a4d414bfca2e544e6dd0e3c82", "40f8e9477dd2421cb8ce9682ce359f25", "55549120ef9148d59a55c2c606deb32d"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}, "off_line": {"completed_actions": 74, "completed_execution_ids": {"count": 74, "samples": ["0740b711b7834609ae98111b9e1e1f56", "12ce76ef32064b6d9e4603470fee1a85", "1311b0076f244f21829d89079c1fd8d4", "15bbf61caa23412699ab220c58638e41", "187f0b5e930e45b8adb66ceb60ae7b70"]}, "completed_programs": 74, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 75, "cpu_suppressed_by_lifecycle": 75, "dispatched_actions": 74, "effective_actions": 74, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 74, "samples": ["0740b711b7834609ae98111b9e1e1f56", "12ce76ef32064b6d9e4603470fee1a85", "1311b0076f244f21829d89079c1fd8d4", "15bbf61caa23412699ab220c58638e41", "187f0b5e930e45b8adb66ceb60ae7b70"]}, "physical_inputs": 105, "selected_action_decisions": 75, "selected_decisions": 149, "selected_execution_ids": {"count": 75, "samples": ["0740b711b7834609ae98111b9e1e1f56", "12ce76ef32064b6d9e4603470fee1a85", "1311b0076f244f21829d89079c1fd8d4", "15bbf61caa23412699ab220c58638e41", "187f0b5e930e45b8adb66ceb60ae7b70"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 152, "interrupted": 2, "started": 154}, "terminal_executions": 152}`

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
Value: `{"deadline_comparisons": 0, "games": {"asteroid_capitalist": {"count": 2, "median_s": 4.901957902009599, "p95_s": 4.93739772005938}, "blarglike": {"count": 2, "median_s": 4.1321346840122715, "p95_s": 4.338891417020932}, "cavebots": {"count": 2, "median_s": 4.486608229926787, "p95_s": 4.528834986034781}, "off_line": {"count": 2, "median_s": 2.3229071910027415, "p95_s": 2.588977989042178}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"asteroid_capitalist": {"fraction": 0.08860759493670887, "lifecycle_s": 15.799999999999999, "observed_s": 1.4000000000000001}, "blarglike": {"fraction": 0.027397260273972598, "lifecycle_s": 29.200000000000003, "observed_s": 0.7999999999999999}, "cavebots": {"fraction": 0.034013605442176874, "lifecycle_s": 29.4, "observed_s": 1.0}, "off_line": {"fraction": 0.013513513513513513, "lifecycle_s": 29.599999999999998, "observed_s": 0.39999999999999997}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 15.799999999999999, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 29.200000000000003, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 29.4, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 29.599999999999998, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: INSUFFICIENT_EVIDENCE
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{}`

### E-05 — Strategic initialization latency: INSUFFICIENT_EVIDENCE
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261231T134831Z_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261231T134831Z_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261231T134831Z_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261231T134831Z_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: INSUFFICIENT_EVIDENCE
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 0, "association_rate": null, "associations": {"count": 0, "samples": []}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`

### V82-01 — Indicator discovery and objective association: NOT_APPLICABLE
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Objective reward capability is disabled for this run.

### V82-02 — Indicator measurement integrity: NOT_APPLICABLE
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Objective reward capability is disabled for this run.

### V82-03 — Indicator temporal consistency: NOT_APPLICABLE
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Objective reward capability is disabled for this run.

### V82-04 — Objective reward semantics: NOT_APPLICABLE
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Objective reward capability is disabled for this run.

### V82-05 — Reward attribution: NOT_APPLICABLE
Expected: Attributed outcomes reference eligible physical executions.
Observed: Objective reward capability is disabled for this run.

### V82-06 — Objective reward learning influence: NOT_APPLICABLE
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: Objective reward capability is disabled for this run.

### V82-07 — Objective reward duplicate prevention: NOT_APPLICABLE
Expected: Each reward event produces at most one learning update.
Observed: Objective reward capability is disabled for this run.

### V82-08 — Evaluator isolation: NOT_APPLICABLE
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Objective reward capability is disabled for this run.

### V82-09 — Objective extraction runtime budget: NOT_APPLICABLE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Objective reward capability is disabled for this run.

### V82-10 — Offline reward/progress alignment: NOT_APPLICABLE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Objective reward capability is disabled for this run.

### F9-05 — Contextual learning retention and trial interruption: INSUFFICIENT_EVIDENCE
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 0, "malformed": 0, "scene_transitions": 0, "trial_events": 0}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 384 | 186.853 | 0.06105117148520852 / 0.18265129905194044 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 8 | 3.893 | 3.96090200173785 / 4.93739772005938 | 8 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 8 (100.0%) |

Physical execution owners (from confirmed action feedback): {"gamescaling": 19}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 75 | 0.039015968140835564 / 0.06533260107971728 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 2 | 4.901957902009599 / 4.93739772005938 | 2 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/2 | 0.0% | no accepted, applicable guidance influence record (2) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 75 | 0 / 0 | 44 | 0 | 20.0 | 0 |
| 30.0–30.538173253880814 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `cc3590d40a3b40098cdb1c7bc29acd46` |
| 1.6 | 0 | 0 | 0.0 | 0 | `a4f183e151864b3d86e71ac2f0548a99` |
| 2.8 | 0 | 0 | 0.0 | 0 | `de6bf301ef9c42059031be78e16315e5` |
| 3.8 | 0 | 0 | 0.0 | 0 | `d3c88bbd506b4cdcb2d82c9ada93b991` |
| 4.8 | 0 | 0 | 0.0 | 0 | `8b4bcde945804235a51c07fc37156767` |
| 5.8 | 0 | 0 | 0.0 | 0 | `a8d740deae514193aa8a6da14f2fa3ff` |
| 6.8 | 0 | 0 | 0.0 | 0 | `402409a5ddb348358a077eba53717796` |
| 7.8 | 0 | 0 | 0.0 | 0 | `a218e3019b3d4a3ca97328b919a6af73` |
| 8.8 | 0 | 0 | 0.0 | 0 | `9656515ff6234774bc7aaa28e272f5c9` |
| 9.8 | 0 | 0 | 0.0 | 0 | `472a423eef034a9899a4aecdbe848d6e` |
| 10.8 | 0 | 0 | 0.0 | 0 | `286dc266b5b8466b865dd9d2b25d8596` |
| 11.8 | 0 | 0 | 0.0 | 0 | `e6e8136f1d75446f82c08d26ea239ac6` |
| 12.8 | 0 | 0 | 0.0 | 0 | `79e1b65e810f4d61b3254dfd46c98681` |
| 13.8 | 0 | 0 | 0.0 | 0 | `fbbd23cb627a4294a75be5e852208cd4` |
| 14.8 | 20 | 20 | 0.003472222222222222 | 20 | `1d020f2aa89e440db86f6dfd2abe189a` |
| 16.0 | 20 | 20 | 0.003472222222222222 | 0 | `e6af48df67d64d67821979e70c1f0793` |
| 17.8 | 20 | 20 | 0.003472222222222222 | 0 | `389f5b67538b4e469ad929451e38886b` |
| 19.8 | 20 | 20 | 0.003472222222222222 | 0 | `a48bc001e57949a8a1bc249ab7a2e153` |
| 21.8 | 20 | 20 | 0.003472222222222222 | 0 | `7b7288aa87d04fa28ab6d3fa4cc8db8d` |
| 23.8 | 20 | 20 | 0.003472222222222222 | 0 | `38fbc7b3077545ad93be2126b0d63d82` |
| 25.8 | 20 | 20 | 0.003472222222222222 | 0 | `1be184bee8d84fff9a644b86772ca956` |
| 27.8 | 20 | 20 | 0.003472222222222222 | 0 | `dae6bacd7cbb45f1953eaf73d5ab00e6` |
| 29.8 | 20 | 20 | 0.003472222222222222 | 0 | `3ddb57407f2243a3890329b684f1b4cf` |
| 30.0 | 20 | 20 | 0.003472222222222222 | 0 | `33cf385b11604c4dadecabaa53ad6c77` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** no explicit component failure classification
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** insufficient_outcome_evidence=2

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 93 | 0.08043707705413301 / 0.1845662770792842 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 2 | 4.1321346840122715 / 4.338891417020932 | 2 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/2 | 0.0% | no accepted, applicable guidance influence record (2) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 93 | 0 / 0 | 46 | 0 | 1.0 | 0 |
| 30.0–32.20745594892651 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `6847d36081f947fe8028a61ee29298e2` |
| 1.4 | 0 | 0 | 0.0 | 0 | `83e5bf1d1899452682648021875b6400` |
| 2.4 | 1 | 1 | 0.0 | 1 | `27390f7c084d4375a828a5cb1391e9bb` |
| 3.4 | 1 | 1 | 0.0 | 0 | `455c9e1981f24db397b9098dd3b81e45` |
| 4.4 | 1 | 1 | 0.0 | 0 | `58adaf317456460aabb152512aa8049b` |
| 5.4 | 1 | 1 | 0.0 | 0 | `df0f1a58ddff4438a3eba8723c6b98ee` |
| 6.4 | 1 | 1 | 0.0 | 0 | `5638c2fd4c3f42569efcf6d137a39c2a` |
| 7.4 | 1 | 1 | 0.0 | 0 | `8017d4258bf14ae489ed260d193dd76a` |
| 8.4 | 1 | 1 | 0.0 | 0 | `530733543dc448df96063aec0944e5c8` |
| 9.4 | 1 | 1 | 0.0 | 0 | `4f29e8d87ddc4943b55c3116334d866d` |
| 10.4 | 1 | 1 | 0.0 | 0 | `c9eaa5f51dab49318ddf36a3daf1e67b` |
| 11.4 | 1 | 1 | 0.0 | 0 | `4f702ea6c30f4b6a8896644e86cdf526` |
| 12.4 | 1 | 1 | 0.0 | 0 | `e5f655a4fdb74217ac1ad42444786666` |
| 13.4 | 1 | 1 | 0.0 | 0 | `8adef8656b8948d2849c84e3a99abdac` |
| 14.4 | 1 | 1 | 0.0 | 0 | `3fb83df3d13f4580aa45709e269cf95d` |
| 16.2 | 1 | 1 | 0.0 | 0 | `41580268711c4656b1d4e9085bb71fdc` |
| 18.2 | 1 | 1 | 0.0 | 0 | `1137abc834f94cd6976c41ad0f770c59` |
| 20.2 | 1 | 1 | 0.0 | 0 | `8d8a81d9c94949779e5ec3c6c60eadfe` |
| 22.2 | 1 | 1 | 0.0 | 0 | `6385ba964b9f4f41919ba56fe2ce8ac1` |
| 24.2 | 1 | 1 | 0.0 | 0 | `99ad3d193d304991a0975e1f1648ec2d` |
| 26.2 | 1 | 1 | 0.0 | 0 | `8a5d4b7e3e0a4a1d9f0c199c4813c44b` |
| 28.2 | 1 | 1 | 0.0 | 0 | `0e0d808a27f44129be800ba241233703` |
| 30.0 | 1 | 1 | 0.0 | 0 | `026346555dbb4860afb3a25c42746b48` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** no explicit component failure classification
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** insufficient_outcome_evidence=2

## cavebots

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 67 | 0.12589415409532723 / 0.1954885870218277 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 2 | 4.486608229926787 / 4.528834986034781 | 2 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/2 | 0.0% | no accepted, applicable guidance influence record (2) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 67 | 0 / 0 | 23 | 0 | 29.0 | 0 |
| 30.0–30.300080760149285 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `60c42fe13ecc48c987654ed41a4faa43` |
| 1.4 | 1 | 1 | 0.0016666666666666668 | 1 | `218666ead6684e058314b7b5f92a79d6` |
| 2.4 | 2 | 2 | 0.0033333333333333335 | 1 | `ae7ad391483d48a184ed6bdff6b94358` |
| 3.4 | 3 | 3 | 0.005 | 1 | `aabd1e237e2e42dd8b481bc2463df982` |
| 5.0 | 5 | 5 | 0.008333333333333333 | 2 | `c56a9ad8114445ed9e49ca8f8634c6b4` |
| 7.0 | 7 | 7 | 0.011666666666666667 | 2 | `0db126d7301748769d98304ddec959d2` |
| 8.8 | 9 | 9 | 0.015 | 2 | `3c7fbc7285764452a517a86c56faa3a8` |
| 10.8 | 11 | 11 | 0.018333333333333333 | 2 | `db814c590dd045d8a46f5cdacc928e29` |
| 12.0 | 12 | 12 | 0.02 | 1 | `361e4321c6024532a8b25067c8e3d21b` |
| 13.4 | 13 | 13 | 0.021666666666666667 | 1 | `a2cd0a3c3eb440d280830edef940c300` |
| 15.4 | 15 | 15 | 0.025 | 2 | `2bd0afc335e04e429125f98c35926ff0` |
| 17.2 | 17 | 17 | 0.028333333333333332 | 2 | `8016e54681d64c298b61cbcc61966f3d` |
| 19.2 | 19 | 19 | 0.03166666666666667 | 2 | `b068a1b96f3e4de5bd9042c15ebc2a78` |
| 21.2 | 21 | 21 | 0.035 | 2 | `0b2ddb45628543f98b01857c413e4a47` |
| 23.2 | 23 | 23 | 0.03833333333333333 | 2 | `c962bb5089e64b9c8036453fd70998a0` |
| 25.2 | 25 | 25 | 0.041666666666666664 | 2 | `5f5284fdeeb6483598fab537f477b2f2` |
| 27.2 | 27 | 27 | 0.045 | 2 | `07dee034f8f34a1089f22518b611ff6b` |
| 29.2 | 29 | 29 | 0.04833333333333333 | 2 | `73d4398552594b0c830f0cf13c4c9296` |
| 30.0 | 29 | 29 | 0.04833333333333333 | 0 | `6b2ca7d617934168a456e495698f2706` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** no explicit component failure classification
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** insufficient_outcome_evidence=2

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 149 | 0.03088520637138328 / 0.054670073091983795 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 2 | 2.3229071910027415 / 2.588977989042178 | 2 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/2 | 0.0% | no accepted, applicable guidance influence record (2) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 149 | 0 / 0 | 105 | 0 | 9.0 | 0 |
| 30.0–30.25985056697391 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `9888ad47912b477db2238d443c782a25` |
| 1.2 | 2 | 2 | 0.002560819462227913 | 2 | `79f61d53280147f19627fac431d5e78a` |
| 2.2 | 6 | 6 | 0.0076824583866837385 | 4 | `d804223ad0924697a000da593448a989` |
| 3.2 | 10 | 10 | 0.012804097311139564 | 4 | `89a6681792324619b641dedbc6607587` |
| 4.2 | 14 | 14 | 0.01792573623559539 | 4 | `39ed3bafe2e148a19ea039b871a437a1` |
| 5.2 | 14 | 14 | 0.01792573623559539 | 0 | `cbe5ab721b494595a84b11fb12d8517c` |
| 6.2 | 4 | 14 | 0.01792573623559539 | -10 | `ae45fc73ecd1481fb62c6013adc9e7ed` |
| 7.2 | 7 | 14 | 0.01792573623559539 | 3 | `51299d5ce72344a08bcb0371506ba142` |
| 8.2 | 7 | 14 | 0.01792573623559539 | 0 | `8ab7dacc84a741e1968a1036ddf5cf6b` |
| 9.2 | 7 | 14 | 0.01792573623559539 | 0 | `fc7d1a4ad3cd45c8938b22693ff1b7e8` |
| 10.2 | 2 | 14 | 0.01792573623559539 | -5 | `92dd29ec2555424abcf77712087d076b` |
| 11.2 | 5 | 14 | 0.01792573623559539 | 3 | `fd2b351b8efc45729921db0f92bef375` |
| 12.2 | 9 | 14 | 0.01792573623559539 | 4 | `6a56838cebc44cabbb44fa7eeb29862d` |
| 13.2 | 9 | 14 | 0.01792573623559539 | 0 | `eb61301ecafe4ced95a35de3e66788ef` |
| 14.2 | 2 | 14 | 0.01792573623559539 | -7 | `50500a85c82944a8b625468e390dada1` |
| 15.2 | 4 | 14 | 0.01792573623559539 | 2 | `c0b43fa311ad428e9579dd246eecd715` |
| 16.2 | 6 | 14 | 0.01792573623559539 | 2 | `78d50a5ebdc2487ab64f4e66a2060da5` |
| 17.2 | 6 | 14 | 0.01792573623559539 | 0 | `d91a391599924cfa909289cefad8e6a7` |
| 18.2 | 6 | 14 | 0.01792573623559539 | 0 | `dcd612c01bc04eeb9dc712dab3d11289` |
| 19.2 | 5 | 14 | 0.01792573623559539 | -1 | `754cbb3dd6404c27b6e9322278f59af5` |
| 20.2 | 9 | 14 | 0.01792573623559539 | 4 | `b39373a9dab04c038d316bdfb9142c7f` |
| 21.2 | 9 | 14 | 0.01792573623559539 | 0 | `97a67fb9b96348e9ba585475de2ab8f1` |
| 22.2 | 9 | 14 | 0.01792573623559539 | 0 | `1ee6d031f45d463db357e07b9f18eef0` |
| 23.2 | 5 | 14 | 0.01792573623559539 | -4 | `d01a0f3995c9444fbaf828e6846730cd` |
| 24.2 | 5 | 14 | 0.01792573623559539 | 0 | `27916cd5dabb495aa98b489bdd96d877` |
| 25.2 | 9 | 14 | 0.01792573623559539 | 4 | `11c2213f1eea49e39ebdc0fdad620a3c` |
| 26.2 | 2 | 14 | 0.01792573623559539 | -7 | `911c82bd367341588082c1c28a7b7f50` |
| 27.2 | 7 | 14 | 0.01792573623559539 | 5 | `a00fe8e4be754aefbed831acc7d18f61` |
| 28.2 | 9 | 14 | 0.01792573623559539 | 2 | `138585fdb1bd4dc797794fa050bbea5a` |
| 29.2 | 9 | 14 | 0.01792573623559539 | 0 | `cde81a09904b4e4fb653227f5f3f1073` |
| 30.0 | 9 | 14 | 0.01792573623559539 | 0 | `42117cda37af4fa098da45ae974e7739` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** no explicit component failure classification
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** insufficient_outcome_evidence=2

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| asteroid_capitalist | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |
| blarglike | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |
| cavebots | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |
| off_line | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| asteroid_capitalist | 67 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |
| blarglike | 89 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |
| cavebots | 63 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |
| off_line | 128 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 56 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 93 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 46 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 149 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=56.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=93.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=46.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=149.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — 20261231T134831Z_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8970b3b999334b9b81be19c307ccd5f7
- **0.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ecde3cde0cc840a4954378c5fbfa4420
- **0.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b9b0d7ced3044d46a9a4f85bd18e4503
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:12; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2754fd12f06543c3ab0bec50d5ee0a31
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 643c3b72d6014a61a285f6057572cf93
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: aaf04fbf2caa4daab3ed94650d5bed45
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ab17fbd426a45328e87b9aebe4de1f1
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:20; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 869b35604d9e499aa1b0cd433ed826a8
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 14c7b93e47294b15b2a69812ae29f9ed
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: d50c450bd4864c44b2e90fba85858f13
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 86d39f84321e47cb8a050f3ea40c69e1
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:32; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7f22c17cf987480e8f77a1fbe9869747
- **1.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3379f36c45054226b12f046af936b445
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:36; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: 46c15944dcdb429e931e23e3cbb87c8a
- **2.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: ff4dd69af5cb4852891c624b8b71037f
- **2.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 39054d315c59453fab41f90f59d5082f
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:40; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 6 times through 3.2s; refs: 9d6030d3c03d495692252fe247d5daf7, 41a6800d49404a799995860b86d770bf, 2a00f77f645d41848797da821a29e58b, +3 trace refs
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01a6fe6c5a994dc0ab689560678d8a05
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 971bac38f711418386df76e504d0f4a6
- **3.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: de5069da4d4f4fd39a83c37c1b8bda20
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9a998ea6cd7347c7af8da34089871d4e
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: be6671299ae84de0bdde4accb683066c
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ece6f8d5559c4e328dfa8d42ac8b5a29
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: f12c38abaed04919aa3cd1709b7ad678
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 087bac19883c424fb17407a77a839741
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9df51cb70eb4481693ac47310691139b
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12948d9dcd6946d4ba692da075e2ee87
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 871c4258f7054ec196c070d3b7789cc1
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 07e6684b764d4831a826b9ec8c9eb968
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 735d3a57cb0f48698bc7612d33629b0a
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c4e8c9bf3f6f43b3b6271acd4d7afe8a
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 041cc50cb6ed42f09935f5571b5bbe01
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9a7dc133cf65425fafe631c3aa6702d2
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a47ad48b4604b29b1e8bcbd14936e0e
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8f0ac06bbdc042a886a4579743cbc18f
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: b06c4c532bdd4c4b86e3d715c36dfdda
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8e4d9b0bbef6473ab4ae6d6b233449ad
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d5d349c5780b4086a73dcd50cc17847b
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be9ca1ecc2ea4294953744695a71cbcc
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ac26322fc4f4410b8251e1c873f437e4
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 91ad9f2a160f485b87ac2277978e9628
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8230c17e20634d60a40f140eee335188
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1dcc95a589df4d4eaa8be47a629334f9
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 4f0c4a49e31e461593094ef68ba448a9
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 59ab90d520e7456da1fe4ebd4fadf20b
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3ddb68a56a614f0e84d11376d1d7130f
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b1fce065ce674df3b35ef5c318e9bde3
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "a"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 21e9e52b69044852930c0ab86a09bd7b
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 70d7f254c9fe4663a620704253657c13
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3f95a5fef0c4b289480d7814082c9c8
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 060347a40a7b4e53af49f8da7072c4b5
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "d"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: e569e4432aa343e08d3f3aef0d560a23
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3f76436734f4023b4d3294727c5cb0e
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c477b77718c485b880c1652d9632efc
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e6cfb0f9b844c25a101fee3c1a5a7ee
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: c50c9eb8989b44e7ac6c13add0b19fe8
- **7.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51232b180fd040a5b97b84b9872f1738
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f9932de313d487bb2ebde4545d148bc
- **7.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 668c922ec1e140deb00adb842d521733
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "s"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 6fce99421dd54c32beb9bcac07e4bad4
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a2c90e355ffd491d943d74f6338a5f0a
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc9e956988024441903cee534ec9a509
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6fcb5215c9704a6698793c516a868f95
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "w"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 31551ed64f32435dae98b517b12cbea6
- **8.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ea2597bc3ae46bab5c0d6ce1054c13f
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 42eb9ef71c474c1998977402883867e7
- **8.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d353b58b37224581ac849944f7490ec3
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: ca1ac0d2d0614e3e86e57b7701272bec
- **8.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28faad18ae474907a1677630f7c7b1b8
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d7fda79ebc144f16b406ae9c3ed09047
- **8.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f558d822e437432aa314848a7985b0e8
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "s"]}, {"buttons": [], "duration_ms": 0; visual=unclear; refs: bdc5a8e7758b4f4bae22d41b1bbb7672
- **8.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 56884165ae044554bff7ad2f0ab353da
- **8.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e432b9206664461af4fc62615fa5b16
- **9.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 365f38d0009a432aadb414150b615539
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "w"]}, {"buttons": [], "duration_ms": 0; visual=unclear; refs: ec1d33cb72b84f1c8059b36847c52d3a
- **9.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8b95f948fdde4033a30c8c500bba5b5d
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d2dd6507296c486dacb818922772ef4e
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86139149623f45a1ab978d793219403d
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp", "a"]}, {"buttons": [], "duration_ms": 0, "; visual=unclear; refs: 59bc01288917483e88cba33050a27425
- **9.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7a4edbc7a4ee4615b5ae8324589974cb
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 974834f9043b4f22a6b7313e396e53ea
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 58ac29afc19d4ebf99f2fd724204d499
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp", "d"]}, {"buttons": [], "duration_ms": 0, "; visual=unclear; refs: 703021663441437c857b06c2292f1bb2
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6580489d42274cf7a21d69f6238aab92
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 407077a1dc7040cda97a4bc24c00012f
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ec1ac677bf54031830c4b1918a4882c
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a", "s"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: 9103e544046941ea8db68b7a61b34d1d
- **10.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b6500852ab1246aa8e193fb361499dc8
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a18d314ef1fd4f848fc1a21ad7ca25b9
- **10.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 327aba1fb67e4101b6ea76171d0920cc
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a", "w"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: e691d360158d40468d58095c1efc9c94
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb9baacb499a48ceb5ff495de7218a99
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 31fb8a50d3da45f4b6c7eb28f36fd910
- **11.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 951b4ac1a71748b6aeddbb8295a7c5f4
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d", "s"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: 8416511df9b44324b209dfb19831ade7
- **11.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a971ce99a7b46a489e6e6611c648124
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1dc1db0ef09b4de59cea78a03c4d2477
- **11.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc86546eee6c49c2ba09316c66589f1d
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d", "w"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: a303ab96583448a5ba0fd46d65c052d2
- **11.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ddead94b6ca04ee988ab16209b653de7
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ffbc667ad44849ea8ff0e5c9437585d5
- **11.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4b672634d59f4d1cb3f846cc08c18189
- **11.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:236; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 200, "y2": 200}, "tool": "drag"}; visual=unclear; refs: 6750bcfc14574b3cb192ea86e88bd451
- **12.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 200}; refs: 3b807601f4294b6994ccbef542a63fd5
- **12.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: d9575d0671ed4e2090125ffd9cd03acc
- **12.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:240; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 13.2s; refs: 93aa09f5e4854ab8817e8f86e9618eb2, 269b34b9f3cf46d7a397767e462d7759, 9927d906c56143f58202d7da3dc85b0b, +4 trace refs
- **12.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2411857f490448b393ade49c458deeca
- **13.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:268; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 400, "y2": 400}, "tool": "drag"}; visual=unclear; refs: 50d69acac6a84ece84a33629e8050e6a
- **13.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 400}; refs: b5bee80025294a0988b635318e18c132
- **13.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 30c26246da0f4e21a1984c4607f822af
- **13.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:272; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 14.8s; refs: 9391244ff1604bbc9334893f923dee5d, 41d908e5290741d099724e624a680d32, 59d8723c7c8148ff95100f92ada0f1fa, +4 trace refs
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6ac7187790fc440a9db70ac18abd6ad3
- **15.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:300; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 600, "y2": 600}, "tool": "drag"}; visual=unclear; refs: 37d9689ac85f480e939dfdcbbb62f0ad
- **15.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 600}; refs: 1a715a74ab1a4d8ca35b4bad4ea9460a
- **15.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 6c0d24d172a244d8a97b7f11f1c232da
- **15.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:304; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 16.0s; refs: 218fa46cddbe48bd8c9368a96eb28df9, a7be84edcbd04c0b87d75b2e8a6e4db2, 1e122ae3992440cfb3536b69497889e5
- **15.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71e2466b214d43d9b33282627154cc93
- **17.00s | G4** Action execution cancelled; refs: 2dd0284e08ac4886a3fa986b479af32b
- **17.40s | G4** Action execution cancelled; refs: c061ade34a14466fb1a1563a1583357d
- **17.80s | G4** Action execution cancelled; refs: bc394f262eeb488391b4b86b5233f206
- **18.20s | G4** Action execution cancelled; refs: 361664cb818847c1861f2732fb67a169
- **18.60s | G4** Action execution cancelled; refs: 3e5c177165fa4d78beb074cf75faadac
- **19.00s | G4** Action execution cancelled; refs: 25bc038a85fd4c95a860766f3e4d6b2b
- **19.40s | G4** Action execution cancelled; refs: a66857f18b6c44249301ad3803d30b28
- **19.80s | G4** Action execution cancelled; refs: 3ed8b16b267146ada3c1bddcc3655bc9
- **20.20s | G4** Action execution cancelled; refs: adbdd7b6744a46dd8ef8394d8c41aaab
- **20.60s | G4** Action execution cancelled; refs: 49c16b9636d841a5b877adfdab88098a
- **21.00s | G4** Action execution cancelled; refs: 6d99d4749c244c34a984b6a52f842b47
- **21.40s | G4** Action execution cancelled; refs: a759ad8aa2044bfe9f78b7ef953ca8bf
- **21.80s | G4** Action execution cancelled; refs: 958d0d5132364794a4d2be3aef5431d9
- **22.20s | G4** Action execution cancelled; refs: 0eedd06a965c4dad87050dd11291afab
- **22.60s | G4** Action execution cancelled; refs: 476b87004b8f4a71bbcffdc6dd927223
- **23.00s | G4** Action execution cancelled; refs: 1304262e789d471b891f09619bbcdb79
- **23.40s | G4** Action execution cancelled; refs: 6901a75654f9430281bedd5b70defe46
- **23.80s | G4** Action execution cancelled; refs: 58257a5a75ff4e73a7d4903c4ae3d275
- **24.20s | G4** Action execution cancelled; refs: 51da718b3405432cbb78a2b69b2c7b65
- **24.60s | G4** Action execution cancelled; refs: 3ae443ce90eb4f6ab1015b9818959deb
- **25.00s | G4** Action execution cancelled; refs: bfc050ae46fe4898b64b2dee8c4a4809
- **25.40s | G4** Action execution cancelled; refs: e4db842e1f044d98a43111b42deac7ea
- **25.80s | G4** Action execution cancelled; refs: 4f6eed5116724773b9079546634f94af
- **26.20s | G4** Action execution cancelled; refs: 6e9353a0520b4455bb6a0f44ca41bd61
- **26.60s | G4** Action execution cancelled; refs: ae6bf6e805a24a1c89679a9d05e92677
- **27.00s | G4** Action execution cancelled; refs: 05e9920de95c4828b1e25996efb4029b
- **27.40s | G4** Action execution cancelled; refs: e3b13dd01d614063b1b95510a71dfaf5
- **27.80s | G4** Action execution cancelled; refs: 1997e34f3af64aa888f18981f25133c6
- **28.20s | G4** Action execution cancelled; refs: b7c1c4a460c34f1c800a74f63cafc7e8
- **28.60s | G4** Action execution cancelled; refs: 6467c11cd20c4cafbe65bf635dad238b
- **29.00s | G4** Action execution cancelled; refs: 35a77eaed9fa45969b9e34c43dd1a102
- **29.40s | G4** Action execution cancelled; refs: 5cd91a28d4414c86ac4eee73d55c586c
- **29.80s | G4** Action execution cancelled; refs: fc237159cdb84191a91527eb96079d6f
- **30.54s | G4** Inputs released during interruption; refs: 10454e81103d4375abd3dd738c3170bc

### blarglike — 20261231T134831Z_r01_02_blarglike_blarglike

- **0.60s | G4** Action execution cancelled; refs: fe8aa01efbd8474a9272586e2cd7d19b
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7f00c05c7f9f4feba392f12152b0db87
- **0.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 34a30ba994b4456484ecc48431f71334
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aad613b319334b269a0d5b9c24440d7b
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:16; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a3727f44b1148338311ec5da1e11882
- **1.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d15bec4568a04d5dac1606f43a99084e
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 97f28cda914048129ad2544c6dfc39da
- **1.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5825454324d3495783b744d8cc13c894
- **1.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:24; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 83ccfce175cd431f82c776c88825ad85
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 965fd705867e40008238aa69cfc1afaa
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 691aa2eedfaf43f2bc65a38ae4095e6b
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 73a77673b904454b8783f99c478f3063
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:32; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d882d8835a2545bb8617d474761b8f27
- **1.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e806ee02086c43b3bedd1370af10875a
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 16c7c2d6a4e2459699db514919707af5
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bfaacb228fc7408cb775f248ee270c60
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:40; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2af0b90cd942459b986725b9f0475d9a
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ce68943ad194655bf7978adee34e57e
- **2.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f9aa93548c174baaa434e3da92a44c56
- **2.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39e6062d28d24b4c875d5b7c38e07499
- **2.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:48; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 010314f69aeb47a3b21ead38ff05ddf4
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8b2f925a8bdc4851a1ef5837f8facb61
- **2.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: b8e0e42af277484db037ae1f824bbef2
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 602500f7dd3649189c438f5e151f14ab
- **2.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:56; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6898268ef244b1495ecdbaaee106c6f
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94d851fe97024f389b1e213a0cb0fdda
- **3.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5a64fc22f3b741248d60ae4d536f3e53
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d55b1623cd744bc9678c73934133855
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:64; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a830a744165d418d8f5026da4acf37b0
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 911268b2862945aabdb7f57ae1e5eb30
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 6d134a9269be4a3d964ae6b79a572446
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83aa4871d44e4d5aaad11f068def717d
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ce7962f080c4040b8c953ed56aa6c99
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee2feaca89064201a6bd50166ac54c1c
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3d83021f2f9a468ab1f5661814e113fa
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eaa0b60b4c974f12b45967d2ef1fb39e
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 27a857ae91d744dc978b034941f27f81
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6935a150631840a6a25eb38fffe5ed0d
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d794210179f14a9d99d350f37759d7d2
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72541640533d436ea2d588b8d8fa5968
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7205a056fc14cf89cd4dbe54c66c2c4
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 287fb0f2092e44dca0c58b92ce20e79c
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 63acda5470004f879f03bdcf85e48f9a
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 173acb7a965942a394ab17e8b169419b
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 40b8cc306308427aa51f2c246cb881fd
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f979be143da94dafa943be30980b3cd0
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6ef5b8e516b34393a505dc856a4ebe7d
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 48948af87a5f48c182ee68213c60cb13
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9030f15acffd4114844d5c524f8b0c27
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f6c4ae6c4274a7897b3c722fa969492
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 603d3cd27a92495d982dabda969a6fd3
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fbd4ba3e9de64e308205bef81ef357cb
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6fc9664caaed47e1841f58f010be9709
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 411c1db380e646f5ac09efcbf4e5dc6a
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5017d365dcf042f896074b5b16a9a66b
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90cceb466db64708940810fd97acaf98
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 282a657716e347f29d2940c8c1fe6a25
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f02132646eda45c3b911e9f66d34933a
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 5d846bd237314a5a8eea5253443d3e0c
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 26761eb05e2c45ef877469b0c997c5b7
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1df7eebd3fd4174978b611b1d64c8a4
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bd1210b4d85c42c6aa3cef8f1a07ee6a
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fa5de507734042b28e2dffa3fe6afeed
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ad36dd1d5be1415e8eda88ab5e1a229c
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7bb70d7785d24e43bd5f6b091f923203
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 687a9f7da33642f4a51d57cabb2d093f
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e44ce7b462d74759a35fb40dea79884c
- **7.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: effd1f855ba34b19baa53bd5cc1ba9c4
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7fc450335289413a8c33e75fddd52912
- **7.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 502660e6e55f4ac58c219cf110660f33
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 57eb760012794b41a3ee8550bde10fc6
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d9f8ab6f518f4d80b2dd29dcbc836ab4
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bd25956af39546ab8ce0e53a020a25f4
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f1172c28f2f4e958380f2f35c72f9ed
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 74793a73760a4483b0c2f57d10c8ae1d
- **8.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ea12fcc609564e13a8faa339d5626e46
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 230926f65b374e399656efb0ef2ca104
- **8.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b3c5ca2340fb4891a33f4bd7a7851fa4
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 10d55ac232b44a88b34cb66a29cb02f2
- **8.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c402e5389d8b4f9caf0b0c563a7aaa69
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae2fe65da043443e9d958741590f3232
- **8.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 937263ebe3de4853a34bc2087066960a
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3fd9a4fabf3e402ba0d5a51e579cedb9
- **8.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3fbd3ace84cb4c4d9a22e7d6198357d7
- **8.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09946f6417604e2791f28cf250960687
- **9.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ccee81eef824897bafe0d25271c7e2d
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 958f76c262eb42eb8662fba915580898
- **9.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1783412584ab406cb78caff42a0a622d
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bd97bfb059d045fe912a5f1b693921c7
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77e0ba60dde54b72809992b5b8a31b5d
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 37b740544fe145a2bc4a55ea8e39d8c2
- **9.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e040ba0fe24443ba75ff4fd038efb93
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 869127b5e92a4817a96df4d01f154422
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 30b1aa7963f240c8853e942480909b8b
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 05ee213305454217b3eb6a98d7bacc1a
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1eb739c2c980471c8610a2cf0c5f7f0b
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b0d85b1a196494ab5e1d1f45338db26
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e910841e5294436b21333506ed59be1
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: aa3281447e504142aaa3bc4fedbf3d6c
- **10.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 21c19a3cb3b441188265550c99f27e2e
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8f898964336e44c9847c13357199ae83
- **10.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 881f2178d3db4c5f898453f9ff779318
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 50d3dd66609344629c5b9d8fe5161757
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c691a00cc8a4e6987dc6a2d1603ca9a
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d067a3bdce854a9fa85fd29a64fdbd71
- **11.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c469826816204011aa97607896ffe33a
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 98f5db93c97142949a792ce4c6916197
- **11.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac587f73e20c433fa892515c7ef28872
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f483bbd4c56749849a91944da9441fa4
- **11.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d962a397f85040bbae3c8ca05873936f
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 12db0bd07b9e47d7a491b332af140601
- **11.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f72047ecc21043d1b774924456549735
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa8166f6f5fd488b97bf6eb28a657a77
- **11.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d5cd980e18264faca588b6ec63c177cc
- **11.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 5a8ff26d25054105bb66d1d3c4936f73
- **12.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc71ca684af04bcd8d5347bc0a164c88
- **12.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c98a71db9c8a4706aba58e32727a1e84
- **12.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64400ce2e230449099a2875dd925dbc2
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5c93b03b65454936bd086018fa5bc43f
- **12.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ebb375f2054496fac49735d3b8c88da
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf2601b1a816477e99f301e0c61a8638
- **12.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d3bf7b9b5214dda805696dc34e792cb
- **12.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a78c74754eb04d1389f097681b7ac0c3
- **12.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 59b7fa6e43bc49aa89b28cfbab4f2d21
- **12.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7e52f0449f4f412fbacea3efbfa425a1
- **13.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97a1b962e5824a6b8c23b6a3fdd90c92
- **13.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5bc17eb5ca7945699e38592763ba2410
- **13.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8bea59567f5a4c99920c6b3a8a2e7991
- **13.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63ec70a126dc4ac4bac4d1387a36c29f
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6ed232dcd6da49b193ff4bdfa87f27ee
- **13.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 1b01a33fabcd4e65a6fa8ac1a8436fca
- **13.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b8ba67437075476cb18432edc598b704
- **13.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 44d17fe609db4782b9a8b4225505f06a
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc08788c24b24f55baba27bae7c1aba9
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 03b42aa16ca24dc08756f94031f1a8b0
- **14.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ade21f7394864717bfbe5dfc0a77d14b
- **14.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 588c7c8fc284450289603d6f3954be78
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 08b403256f7f4621a915ad488771679a
- **14.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b92e5b85f3af418a9fb9d36e7f0d4949
- **14.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ebca22c7c2f84107a0e40dd0e0ad5ce4
- **14.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 761c62ce4dd34491b2d171524b3ec7ae
- **14.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c8cf4adac2946689713292e7eb6cc21
- **15.00s | G4** Action execution cancelled; refs: f3bacbccfdf94fc3ab4f4354521ef727
- **15.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: b51e7f3213d9451cacc00ab50dfbe1be
- **15.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c54154bb282d4d45b07ffada58a2523f
- **15.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90fc48d309dd4081b39b0461e5e1da32
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3daebe5039ff448f95f3007063291541
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be92175262674910bb8d7a23166027be
- **15.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7c97a0f33dfa4f89b3e47b4f0142d513
- **16.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 52b7ab1016f249238931566c0a2724d1
- **16.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3087ac5030e94020af18e13d32ae2af5
- **16.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 87b4e7223bcb47c3aa5b0095f0b66b6d
- **17.00s | G4** Action execution cancelled; refs: 24951eca0dcb48e7aa804540addb4f3a
- **17.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 941d77816ead45b59ffdace2de3fb331
- **17.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f0a40bad61ad497b900eda1b80708352
- **17.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 79db432aacf3426eb7ad4eee2fb934fe
- **17.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 76d80c9852a44dbab396c81ebfff2055
- **17.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 22f6a0e79c12477da9aec1ecc53b234b
- **18.20s | G4** Action execution cancelled; refs: d1d8a07cac254beea884c1cb09ee3f1d
- **18.60s | G4** Action execution cancelled; refs: cd7d29be509d4a7585f1fa58c36b02a1
- **18.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d8cf1c62c8be4b2ca3982423d3d9bd42
- **19.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 08b2e7971c7f48ad81bfe706d46134be
- **19.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff12bb83442b4800929a3a78284b5774
- **19.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 221cc9020b61425185ef0618f0364b2e
- **20.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5694706b5d84425ea56fd74df554f7db
- **20.60s | G4** Action execution cancelled; refs: d0aaf9fc21e743658cac9aac4bdca6ea
- **20.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 92b37b39b4d44f67bb17d84d82ae3c22
- **21.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d50ee9cdf8da4628b83e4115ef0e8850
- **21.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 551dac32116941248a9085c3ce8448f5
- **21.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3824befd30824b49a00288c7704b7849
- **21.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a443cab150e480cbea4ed95fd470e6a
- **21.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 59fd487091bb4238bbce80db22c5bad0
- **22.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 32c1eda4f6c0477d9b803429a415673d
- **22.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c43e9bdec4742838e53973c076f3861
- **23.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf9217890e3a4348abed3a2e54e641ab
- **23.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 80983bc6a8444378ba0e1e3fe5b372c9
- **23.80s | G4** Action execution cancelled; refs: 24cb8ef713d34916b8b03c78881d738a
- **23.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 214179d28f6a476aadd91dbaca667b54
- **24.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 06d0aca27a2f400c8ff5179e64357635
- **24.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6b391cfa3f464efe9f9b8dbbf54060cb
- **25.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2afb05bf9c6643208cc48aa3525aaabf
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c663b753aa754730964d75a5113b9f3d
- **25.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a6ed3f806a714a218c0cc41a46daa9aa
- **25.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 97e8716b8049417187e1a8a1e055736e
- **25.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 573e6a2041194587b9d01a575fa26f2e
- **25.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2b8880bca25647f289ed35e4838ef6ec
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eb71c7540fa54b49b4830e842f91bb78
- **26.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 20f34d7d3c554b128a21d6f6bf023d58
- **26.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef5856424a81452f83521e2973fd867c
- **26.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:532; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ce868fb5c4847cc87c354d8be4332cc
- **27.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f098900900084fd39258891b6db0d26d
- **27.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 324c302a1ba64678aaec6e511a5ffb50
- **27.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88e2151a2c7045aba7be732229e3633c
- **27.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0e5e0045887844b2adac05925d760ce2
- **27.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 033b82fac63741cdaffa1b14035b8061
- **28.20s | G4** Action execution cancelled; refs: 624b624f8b5f46629a91f757640a0d5f
- **28.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1ca7bd18f0df42398996d8d49f744303
- **28.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2815c411a7e3498f8cb59512584bef1b
- **28.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ab2728a95ce47bc83e1104a5a2cb35a
- **28.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:572; action={"params": {}, "tool": "skip"}; visual=unclear; refs: efdbf7092b2c4041a2272cbbdb690715
- **29.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3035fb6739f5407985f5d4c1c73cb698
- **29.40s | G4** Action execution cancelled; refs: ffcb5a9984c943f3aa9957aa413ce16f
- **29.40s | G4** Action execution cancelled; refs: aa145fd100b04d6aa18ad4f8b0d924c0
- **29.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 918f6e5c4c0c42e39a67fe6fb408a2a9
- **32.21s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 6f0a2cb865664d06a880cffe400f86de
- **32.21s | G4** Inputs released during interruption; refs: c000ce66fbda4d869cfb66945c69fe25

### cavebots — 20261231T134831Z_r01_03_cavebots_cavebots

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 84728187ca294b8ab67bdb93db2bf1b3
- **0.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 59518e626fd448b4b1d751e891634ed2
- **0.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: feaab690600d470cbdf1d38a9277c437
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:12; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cbf2d4816fb74d8a9e4b28e0999f4d62
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d4759b986b14353bf265222feaa0d04
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 11c69229b194488f840e09371eaa6708
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1327bc654eed432e81418a1ef5ffccda
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:20; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0b1c06a15a544b4b835ec9777646547e
- **1.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 93184f34a3fa44c696002ea026e7c8ee
- **1.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:24; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 49324c6b054a4ee2a2451e73fe228456
- **1.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4a78498b2c6f4f1fa694c1c7ef8b98e9
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:28; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 29be06ea2fc64559a8c844eecd18c9ea
- **1.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da6f593e9a8a4308ab1ebd4bcd8517f4
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:32; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 64972b9a41154d6e9a1d3f7b50a5282a
- **1.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 945dc09bf51f4e51b5afae6329ec88df
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:36; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 25d0a584a2e2448394551403a25fea97
- **2.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 96888b6be02c4c95a510b456acb84817
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:40; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: e7e6d8094ddd448483e3a7f9be70a91b
- **2.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 739480dc02ec4e3599cbe2d07b5c9c54
- **2.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:44; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8295463426c14770a08c6a36db06fe1c
- **2.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1838a53c59a94635a406e8d728172be6
- **2.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:48; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: da68adea7d904cc59d5e7d890d647e8b
- **2.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6bf9138ed8604a25a1ffbe7226f26f84
- **2.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:52; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c0be2cbba894344aabc30193145aa95
- **2.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 20db25faf1584103a93afb2db2acdd21
- **2.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 11d09aeb0a9343b5baa5a75b34fd5ac7
- **3.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94bf821ef4bf4d1f8bbaaa47ac5b6391
- **3.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:60; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6a125c4eda89478393203b14471ce02c
- **3.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 85bf90cbf7f84cfa951d7aebb8f8f673
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: b206fe7507154bbe81268797e5d07074
- **3.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9859262693d4475eb109c6240a234ad6
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:68; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f06b739f0683406c9c331d8cfb5f33ff
- **3.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2472e65b51a415b82ed63d41d8e27d1
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:72; action={"params": {"button": "right", "hold_ms": 200, "x": 200, "x2": 200, "y": 180, "y2": 180}, "tool": "drag"}; visual=unclear; refs: 6b6b567214474de7a078f0b55f9fc8d7
- **3.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 200, "y": 180}; refs: 12d15779ab8140ed84522b3d16061cc9
- **3.80s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 760f598647d243e899813d843ea7e987
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:76; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 5.0s; refs: ee6f18fb7f0f4403b85f69ce8b1e15d1, df205c22cea947dd8d25c6816187cf75
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 70a053edf9374e3d919644041ae70335
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:108; action={"params": {"button": "right", "hold_ms": 200, "x": 200, "x2": 200, "y": 360, "y2": 360}, "tool": "drag"}; visual=unclear; refs: 9471bf4f1a4e42828abcfdd0c903bda2
- **5.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 200, "y": 360}; refs: 7d69a81cbabe4ffbbafda113ff74a362
- **5.80s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: aa03305b8d904094a6d2d8e87728bd14
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:116; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 6.6s; refs: 74d8417adf4843c4a7574b51b71acc5d, b955ccdd6513463ba8a7f256985985e1
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 445163f761274d2b8f45c12c28afe9a4
- **7.40s | G4** Action execution cancelled; refs: 2753972d61c145898011d806b2613f93
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:148; action={"params": {"button": "right", "hold_ms": 200, "x": 200, "x2": 200, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; refs: b175ce63a1a2454cb6b5c32705a5ee9a
- **7.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 200, "y": 562}; refs: f8f72b5532f54a80973a4236446ab924
- **7.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 18ac029f9454403b9e3c3cfdc97feace
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:152; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 8.8s; refs: 31e88bc873854876a37a3ffa49280892, 3655f7dc65e54dfd859dd2fed30d2eb5, 2abd3fdb133940cdbbd8e2f47b79e001
- **8.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d33e20ee3474b6a82fb037e162d9345
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:184; action={"params": {"button": "right", "hold_ms": 200, "x": 200, "x2": 200, "y": 720, "y2": 720}, "tool": "drag"}; visual=unclear; refs: b60297ce2e3642fbadf02374a2b3286f
- **9.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 200, "y": 720}; refs: 22ece9ced5034a60bcaf05aad9f8512e
- **9.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: e0b82cfb21ff49b1b58ebaf3c92f6bf8
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:192; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 10.4s; refs: 3162da4fb2124ff39c2c0db366190f15, 40dd9b2fe3224cab8097cc4b98639d0c, 3842e4a68f03430197142f4c547cae7b
- **10.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cee3be8f01e247d78ecbb465dfc877a9
- **10.80s | G4** Action execution cancelled; refs: 4b801bf530ca4df084fe507e74e792a8
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:224; action={"params": {"button": "right", "hold_ms": 200, "x": 400, "x2": 400, "y": 360, "y2": 360}, "tool": "drag"}; visual=unclear; refs: ccb3ec75398946d5ac961e073ee3c30b
- **11.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 400, "y": 360}; refs: 3e0c7ae5b7bc4388a0e277a8d02b7cf7
- **11.40s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 495b579db53942308cae0b366578fe32
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:228; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 12.2s; refs: 1bbb452a3c044010965066c43e17aad5, 92b8814261904e968f4a81513b911fe4, 93ee8bf8ed2b408e9c425116c5b8521a, +2 trace refs
- **11.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dedfe575a7b94fd294cdebd5159dc5d0
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:248; action={"params": {"button": "right", "hold_ms": 200, "x": 400, "x2": 400, "y": 540, "y2": 540}, "tool": "drag"}; visual=unclear; refs: f56b22a7bb9f4e6999024004f0e65b22
- **12.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 400, "y": 540}; refs: ec2014029f89416094dfb7ff81b9e834
- **12.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: c2c73718f60e4e6ab1a522ef5479c291
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3ee018f56464d55813620ffa9345067
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab6cf82b0cd24b1286c6286fbfd3d881
- **14.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:284; action={"params": {"button": "right", "hold_ms": 200, "x": 400, "x2": 400, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; refs: 21d3797b2f314ce0a9fcb2f83e032c3d
- **14.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 400, "y": 562}; refs: d5e2d7c1d49245e189dd497e8b739c67
- **14.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 15bbe4f675184fa49e959327d963a0d1
- **14.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f1cc30855de5480f9be36a4a0348749f
- **15.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8b77e3626a4846e99a97993a96214095
- **16.40s | G4** Action execution cancelled; refs: 4adc24e329554913a01792de7bfecb46
- **16.80s | G4** Action execution cancelled; refs: 7a2a9f765f7744a0bf88753340ba2faf
- **16.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:336; action={"params": {"button": "right", "hold_ms": 200, "x": 600, "x2": 600, "y": 360, "y2": 360}, "tool": "drag"}; visual=unclear; refs: 3ed1cbf1add3438f95a37884f4ada1bb
- **17.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 600, "y": 360}; refs: 8bcf1d634b5645fe87e416841f4b2627
- **17.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 589cd9f417ff4ee9946e6f5ad450f204
- **17.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:344; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 18.0s; refs: 8aa45d06efcd4ac0bfbc6b7fbd98b01c, f14876d658a847319187c9c8174794ac, 542e8fcbe7fa489395e6c8cb32ba5918
- **17.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e7e4a0a50f2d428bacc5d1da8d34028d
- **18.80s | G4** Action execution cancelled; refs: 2c4c92eec08242088ced89f13be1568b
- **18.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:376; action={"params": {"button": "right", "hold_ms": 200, "x": 600, "x2": 600, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; refs: a6046c9b5a7e4095a80229d23e521ba6
- **19.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 600, "y": 562}; refs: afada8807bb24d79af5c341502c92529
- **19.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 7635f870b6af46b5a81658c97444baeb
- **19.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:384; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 20.0s; refs: 479c8f1dfe0946b5b4e631ca41fc9aa0, 9623ab6e8bbb49f2b83ab3e58b34edcb
- **19.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5bec2f3e42c34a32b8a2bd61a8da3866
- **20.80s | G4** Action execution cancelled; refs: 905169b9a6364760a2f45ac031d44d54
- **20.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:416; action={"params": {"button": "right", "hold_ms": 200, "x": 800, "x2": 800, "y": 180, "y2": 180}, "tool": "drag"}; visual=unclear; refs: 036ddac0e4e746ad9fa37d3f3009b7b5
- **21.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 800, "y": 180}; refs: 94ffee2ac9d44be8bdb04c478bd983b1
- **21.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: bc77a842c86842a5988d2b8c200900b8
- **21.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:424; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 22.0s; refs: 651fc9eff073423782f9f4d69e23b24e, 85fa9740df974ea8868ade19c9012058, fd3f0d485bce4179a329d65504a6e1a7
- **21.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bbc8baf96f844242aa2152fd736ffccc
- **22.80s | G4** Action execution cancelled; refs: 44eac06a14c54710883bf3730ebbf902
- **22.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:456; action={"params": {"button": "right", "hold_ms": 200, "x": 800, "x2": 800, "y": 540, "y2": 540}, "tool": "drag"}; visual=unclear; refs: 294c2d9aa6a94ca894cf7168a5a1bd5c
- **23.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 800, "y": 540}; refs: fbd01c264815445fa6cdb1380aeeb6a5
- **23.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 453c6b12ec1b41a59ad4d26cda563609
- **23.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:464; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 24.0s; refs: 88da1252710d48a7ab8d772197d6cfb0, 4e2b940c3e4d446a98d526f5831824e8, ff96e5f72a0e41d5b51cdcbe0e10d3f4
- **23.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4234e96b9b1e4f9788511e3ab098c484
- **24.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:488; action={"params": {"button": "right", "hold_ms": 200, "x": 800, "x2": 800, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; refs: 00324166979349309921f4764a99bcb8
- **24.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 800, "y": 562}; refs: 0e448050a2374c30894d1adc59627f42
- **24.80s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: fb193b7e230b4dc896eb855fae4f8956
- **24.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:496; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 25.2s; refs: 67b827cfdceb4611b8be60f3b14c1412, fb153788e944488f89f91970a3e3a842
- **25.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 48dbfd14f8014ebc8011d9d59313a236
- **26.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:520; action={"params": {"button": "right", "hold_ms": 200, "x": 800, "x2": 800, "y": 720, "y2": 720}, "tool": "drag"}; visual=unclear; refs: d911bb3d4b224f3e8389a5e3515d3880
- **26.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 800, "y": 720}; refs: 95bb0048052f493d8f1d689f0e24e229
- **26.40s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 36714340c5824505aa3521ce6331bc49
- **26.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:528; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 27.2s; refs: e541b1b077d9489393f4c53ea454d6c7, 9f3535259cd144cba8f83ae7e0b1fd72
- **26.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8679bed3290d4d83988ca3a582022520
- **27.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:552; action={"params": {"button": "right", "hold_ms": 200, "x": 1000, "x2": 1000, "y": 180, "y2": 180}, "tool": "drag"}; visual=unclear; refs: 53f19e8addce4edd9a2d5aa1c831f46e
- **28.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 1000, "y": 180}; refs: a6bd7f40b9964da8bb0b5b30f14debd8
- **28.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: a6afe8957f524f5dab08d86a8ae55af5
- **28.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:560; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 28.8s; refs: 4c915897a0264fa885f4fe08e3b9ffbe, e018e90695ac4df7b57c37c4a3f805da, 4d3bca4ff0d64390a4ba14db3cf53ccb
- **28.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 126c51cca99e4083bfe322bd5b13b019
- **29.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:584; action={"params": {"button": "right", "hold_ms": 200, "x": 1000, "x2": 1000, "y": 360, "y2": 360}, "tool": "drag"}; visual=unclear; refs: b0945536e5024326ba7e801aebb6b4a4
- **29.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 1000, "y": 360}; refs: 2cce63d0a27a4cfb976345a5116eb111
- **29.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: d3eebb6cdbfa4638aca724039d247843
- **29.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: accd445bc9274ad9b92e617b81c05129
- **30.30s | G4** Inputs released during interruption; refs: fc7099247cef4d12af8f8edba623be07

### off_line — 20261231T134831Z_r01_04_off_line_off_line

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b43a07be477948ea8de918789eb03186
- **0.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c3b03a455a454f74a3949645c22c9549
- **0.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e093ecaf0d8148b1a2849fe06309bbb1
- **0.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:8; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e09a48a23b5d4918963ef70d6bae514a
- **0.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6e6b2c013d841e48dba7af7b8caa51e
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e83163b7de8d402aa778ff5c2da9788f
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3c549d5b53ec4bd9810c68f1e275746f
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:16; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1e3f028a01bf423fb6f574d6cf12e447
- **1.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e51df8892faf472fbae361994e01b7e4
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2eb43257a7a54e5cadd5cf8a38584437
- **1.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 700a242fb6114e708bd534ae4a6615c1
- **1.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:24; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a03873b836de42acb17a3deba8434dc7
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 23959daf9fe2450a892079b6e7ec2b6a
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 170fa9c90fa6419faf03dfdf4e895191
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a219b4f6ff5e4b5882a521cde8c2c388
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:32; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 94f9be8f4165458681450284c5690cdf
- **1.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dddcbc6d9af741669a20c58c1f172ba5
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 88b0f7df8fee4293a7ebec575bd072ca
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b79b87546a6d4db2a3b579bb953b1065
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:40; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 37f287522ca14851835a1849a86d85c3
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 995aadb00aea48878e4dcaa76bc1cdae
- **2.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2e8b6b61ced84ea5b924b6d34ba38676
- **2.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7875a93e8b344994863b0864d7f6bab0
- **2.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:48; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 59a2acfe18e0420797b89c9d737b8882
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: baacc3adec494803a8b9922edf3f403e
- **2.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 857c8a9130f446049207be585a80043f
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 24c9326682f74da8aee645ce30a8a376
- **2.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:56; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8ab6559b994408d96261d5be259c320
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8f3bbe0eb6f444b9e195cf6592e9222
- **3.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 27ef826324eb4e4895b6ea82083a0341
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af5c4683e5bd41b3856260aac0f10da8
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:64; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f89480724b2e4f939bd939fc462df63c
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5917410d3b634d32a06a19fc42f73d3a
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9384c4ac48f542b79c0257f6c28d33f7
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 334ba0b054cb43d78b8355feaf5dd1a6
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7dc1832f81ca42dc8389b705bc52dffb
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7bf5308ce2a49ce87585400473b9063
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0fd373d697ef4388afbbaf437baedbb7
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0cfc6aaf605846f6a607edf001c99671
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f355e72612a74a00a31048af7f414dfe
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aad813d4c3d84637961662fe256f3b1d
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ef2cd586b1734b12a66f9448276ca4ff
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c3fe7d7d69834f6fb5216408475192ed
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b4a90b278b346479d22a18b9474f234
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 00c2509e9b1c4721b18917060ff7f785
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b27d19a5cf9349fc8b930fe6679d85da
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c692af0e77be48efb8cc07ea3a5816a3
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6a64ebb7ef0d4c9fa3013db48c7f711e
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc15115086354f48b98b5012f6b3d82b
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 2c1484fd89954a2c844edffbe0272801
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53cc4f984cb94ae29e1495e05d39a73f
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 58f19f4f93524c3c9474e3d4417b9c3e
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e127a025590c4eba8c076841b6f982d0
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: f4d3914db42644b99d90faafefadfec9
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b3aee966da8e4d70ac97d871f627753c
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 43b53347a2864460b539269db8f1a7da
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 893ec9494eed44b99bfb37c931d88baf
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 3041a2436c644a23aa8c29334477566e
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a03a64d1d800477eb7fbe0d37d61d59e
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c47afe4a70e24762b782c4991cfce6c4
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9dfe6f6ce7f4020b4a6511f59740b8d
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: f7949402f14844ab965dbd5f1b8b6bcd
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9ab406a06be4297b533d5b8b3e27262
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bb61eff5b5324c298d8a4eefb6dd7942
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 83ec0a16b1e3429bb53da48493605289
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: c93a4788db7f48eda2b783aa2bd19b85
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28730b92362841a5a52d24882ec7fd97
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fc0a060bfc6d473bb805ee52302c635a
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 264af7ec22d447498f7f48b728fa4e03
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9a8793e71f4e4da8a76963f9c55c7b29
- **7.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d0a7b68626d647a59e9f27d8c0ece01b
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 19457acb13e848dc9cfbfb409729e914
- **7.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 157d7dad2a81441cbfaf18b4d7d17872
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 6ace98269d444e7382631a334d7c3fef
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0224683499bd44bfa29e6399608194ce
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f40cda3db9c94437afb183693b9d323e
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 411caed5d09d4de6a91196baca6a4a16
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: abf8c2ceabd44d0ebdfa684b9a436932
- **8.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 906b6007a16147b58e8e7f8526f3c76e
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1974cf57a3b45ad8a548713a98c61a3
- **8.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba25d62096aa4fafabb9d329f9ae4cb7
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a80fb3e737cb4708a0b65d835f709233
- **8.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5aa059e7852741d082c6b4df15327a67
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a4bc860b60041b8a8d36c84944b2917
- **8.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 79705eeeb5f044568225721464e25bb6
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 27b698ea8f8e47358e1d259ed46070fd
- **8.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ffb03b916d594ac0a0463142fdf3ce1f
- **8.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c663859a18ef41ed8e12da60fffae367
- **9.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a0efd86790c4411d8194fb8b59f2326e
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7d0db6773cfe495f9e00d818812141ea
- **9.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b4417fbc6f914cc2837bbc344a1d4e9e
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2aff8e69cdc54baab99fb214af1dcb54
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 07a87fe315d44709a6e96c22d93f6160
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 13146ccae3bc411a94925b4e5860df2c
- **9.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1d66a2e5bdcd45c3ae9a865c53b91cd0
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6fefec6ce361430c86cad32415331174
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d5b2eb4618148ee876ee0823734b5c2
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 0030b3a6c89640faa895aa1850985216
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 181353c4e6174eab93198916e9510293
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 29515b2d414744c1bc421223b0d2f132
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0acc08a4bf924dfea3a6a04b6cf1d13a
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fc371ef30e4e424a9741bcd4e11ae824
- **10.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9427558591b943ebbad14b3d75bc5e5b
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1cff817991f41fd8438252d44b87446
- **10.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7949266cd5d34a0aa5eff59a64e50130
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 1dd820118754461dae6156f62b48e56e
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e7f70c432f94c5ebd81fa5828d9aa17
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 53e4a7ca98734634b6f6ee6d8ec0af65
- **11.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af5d0412e27e4c4a8842a68fe0e887c0
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f6095211a7fe4be2bce187a5c29e151e
- **11.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dab1a29a804c47eab634713197d2b0da
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee01753f5eec43bcaf17462605b35cfc
- **11.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16ad7f7fdebf47efac96e9303e347fd6
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4387f17890624cc09f7fc0cc58d01106
- **11.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78e967bb31834b879750102efb71bc74
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cffb675877b144e7a658dbd5876a0d2a
- **11.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 39cf1bbd8c9743bba09b74f9ba99e715
- **11.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 5cdec5d377964d8389211a547cc15a46
- **12.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a0a2c8ef3ba241f0b7df0a2a43066a61
- **12.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d61fcfb588b74c118343e4aa477d03d7
- **12.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 69f6e1fb07ef4da7b6497f02369cb15c
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 662786468bc54a4c8c74fe0cba896db7
- **12.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8448c6f042fa4bc1bf1481cdd350185f
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c6aa9bc391f44588ac33fa6e9375fdfc
- **12.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 09039c3b017a43baa31531f5e0cd9026
- **12.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: dde5ad1f79be4c52aa39bdf7a5fe8a4b
- **12.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f44a2887e1145b899ec82fe80d4d11d
- **12.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e75354f50a84a6ea38d9e861b05a9d1
- **13.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 52f6255e8a6e4edb94dced65c5be9ea5
- **13.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 919a79a15a05467daf330436da0aabe0
- **13.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7fd8c76938a64f3c952a76e5aa11efe2
- **13.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03e7f722fe3b44429a6e904e3cf35f9a
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9acf6a7b43d64e1ab4fcf3fdfba3637f
- **13.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 233ca264297e4467990eaa5428492bbf
- **13.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f64a59f5088542a891f24d3dad980657
- **13.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7bd78a679284ebd8a91c18e5177f3ce
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c9c16ddb9da44f3f98f1a252335f9a79
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 0189ed9a8ffb43aba9458e5661c1f532
- **14.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dfebdf4e852f44a289adb36c04252f94
- **14.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6b590f80e7241939ac8b9370ec46327
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7116d3a1caf7499aaca6c7d6d32f8492
- **14.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f772298f3eb54be6a5609b06d0483044
- **14.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b8f46cdba7464518b71eb568a760a838
- **14.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 673bf709402c47ee9359bcdda5e46ab1
- **14.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d14671cf86a746d9980966edce9c1f23
- **14.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 54b5a66e3d774f4fa6cc88c1cacabbb2
- **14.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6b76c227eb4481cbcd83ca6e4f34db0
- **14.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 93c9df89fe3f40869891be37907fc0c2
- **15.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b4b53b08131143eab711f09701766877
- **15.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: a9835538597e407ba74ba8155bf30a00
- **15.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 265da19dc92c43ffb5627e086d889485
- **15.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a6c66d610ec4adea017200718166ee6
- **15.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e7b1a98f1034e8d8ea5a2f3ee83f3c6
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a155f17231284a538bda555ba80af201
- **15.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b697cef09d1448729e6cc51ae2eb9241
- **15.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1f5513096f842c89aacdb9da1b71694
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c9762548e42d41acb310b8238e2c5429
- **15.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 45b32f55c68d4491a8a57e25ae8e01ae
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 98b2bdaf099549f48c285beb304d50c6
- **16.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b00cacc6d34341f3b475f9ee11e8586a
- **16.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8613952a8dc847a8b19c581e887ae6e1
- **16.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: b3cdf5a27e8f41ef9fa1360ba216aa4a
- **16.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68af8fe025874fdfbd84aa927847823a
- **16.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8deeb22f03904b7a9144d934f47d24c6
- **16.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9933167f50d149ff8fc0702ba7877fde
- **16.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: fa3c261840424a3d97f049f5408b4b24
- **16.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c473d65664bd415a829d9ba3ec161f72
- **16.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0190cbcdc5db4b3ebb74b309fdd95181
- **17.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c44758a60855497f916d8fb751493afd
- **17.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 31d5b44306a64bcea0cf520d096394fe
- **17.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe4287cb73b74f5586e7ceb2a63b4e7e
- **17.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a8e495c8f17458ca1329157e9edc282
- **17.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 319280d949b34612b283355286781cf3
- **17.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 35148380abe943168244f2f301351c09
- **17.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d0e0f36d6a8048c5bc8372dfc8cdaae7
- **17.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d4b2226282cb438998912a5e978f0e76
- **17.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b832489973845b9a635029129d342c2
- **17.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: be3ade581f524456a739d797f4c52b04
- **18.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe28eb376a324e90b329c8cda83cc9fa
- **18.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 16167b0231204671a9a3ff77c57a42dd
- **18.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6a6494dec1d45efa8df4ff6a9b62295
- **18.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e8b1d20dc020438cb7acbf37ebdcfb1b
- **18.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de5043910a014696b57cc566e89f9221
- **18.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 00c8773a3513439f844ce81d989fd8dc
- **18.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0471aa70f57d4d3c9230cfc2b0e5f8f7
- **18.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 7bce89d145494d8ab929661a993072b3
- **18.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 123d08d7c1cd4810b850620e9aa1e674
- **18.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6d5c4f1ee6a4d23892162ab586d696d
- **19.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 18afbbc9220c466c9aebb781b5ec39d5
- **19.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: e2a617c0ad7c4090bffd51abf7b64e0c
- **19.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8b24c10936a2473083c7cd1db69fbe82
- **19.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9315ef55671b4119b29f5f1670700ea8
- **19.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1423eff1e240447e91b7b8adb9dbb72a
- **19.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2f5ae1b2988146bcb5a8b84084ca50fb
- **19.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4758c7d17aa3470fab20a205f221280a
- **19.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e2e2d81ea48e4d42ba86b99053b044b8
- **19.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b99b8e085b684625926b36bebb9c0b43
- **19.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: d98f703dca2b470b97369b766159f5c8
- **20.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a0a0f6131dfe4ea784983a58e38687ba
- **20.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 52f9a54bd3114d24b41e97dd33126824
- **20.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cda5d0d957774d57a574c7392c3d6dd3
- **20.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 93e9748bb02d4119ab1b182528e5888f
- **20.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 493b40bc8c1e41ada8c708fbaa9f634e
- **20.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6bb830c220ab4e5ca9e85f5444af0e63
- **20.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7283e5f164134e7bb7e1f0e5b270ab03
- **20.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5c49cb670a2a4cb88140667def41469c
- **20.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d43909950d144d4b9cdb17fad7494fd7
- **20.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bcbef9323b6645d5bbfabb81c9df8cab
- **21.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7cbd870f5e2d45eb97cde54bd2bd4cf8
- **21.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b7e129baad6243b68e279a88ad5b9b0d
- **21.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 528697de575a4bcd85705cd9b050f17e
- **21.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77dea1b7ffcf40179c3822e58913c342
- **21.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d02aa0a2cf4a4db581fc3a5e0a0f3ace
- **21.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 88187bfd421d4147ab9a743eb88a75c9
- **21.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e898658c5a44f04bfa167cbed4d7ce8
- **21.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 15e5e484e7f643d7b00b249dc700c470
- **21.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eb7f612328d2455c8715c8d45bc89215
- **21.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 54d1cfa5113b4e1db69208b65c378aa5
- **22.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d019e0f3bac5472bae87039a92206de5
- **22.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1238eae63dcb4b2ea54bfa555a539ece
- **22.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 342dec7d236246139f17affd6a712bcc
- **22.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: f8b3f6bcddcc4fad89483b8f30ee4079
- **22.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02f06d49b6ea41ad8c99a34fcccdf565
- **22.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 90a078ede88d46659fc4d4e136afe208
- **22.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4c27426ae2cb4176b298971d2af6adb3
- **22.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: cdebebbec295444fad444fcbf8737fd7
- **22.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27724d67cd80424eb8e6fa456e68091c
- **22.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c1470201b9e4596a844b86a86f617fa
- **23.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac60c6b72e3f46e384bb4e2f7597cbcf
- **23.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4ec6bc91e91b4d25a8eed340147b26e8
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6fed41ea46cc461b8d5a35ed7fa8afff
- **23.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa92fdc774144c14aa20d5cdaeb29d58
- **23.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ac71f253a474387b06e689f3dcfe43c
- **23.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 08aa4b924f2a468ea392bdda18e61ebe
- **23.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72a0135ba3494a049db5af07a9e61ab0
- **23.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 02fa0d64ddde441287c020455072051c
- **23.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e2ce8e6b4d9b400dac35cfa7081d3274
- **23.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: e4838e8a3aed45de85e2f045eeb53060
- **24.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f3024bc4db340eabee599bd7d3257ba
- **24.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cba1ca573a1e40b4a7519ee17adedc11
- **24.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 375dd26713ae4d3689f16b7aa5b75906
- **24.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: fe73dcfcecc3461593357e337d844b55
- **24.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 57627ffc5e504417b6693ab8a513f5c0
- **24.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6aa608ec0e4f4edd90aefb747c1ba256
- **24.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7de75c8e8ca482d8baed3e6fa5a785a
- **24.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 44f2cd29d7114ba586c9a841f7a0f203
- **24.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d3709ede087a47e09376a14050f96259
- **24.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cacf041c838947fda2af5b615be85e10
- **25.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f80376743b54fdc93da53e6563cdfd1
- **25.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ff57d943ebd748e7b4c4b842f6c40ad5
- **25.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 04a4c7160b42450593b3516ac5419b3c
- **25.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec5c7ea59e334ecc90ab7bacf394556a
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f8b0495866284300a497a7a9610ef50e
- **25.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9a71921a2ec44fd1b21bb745a7413e2f
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 95c3efe6607341c5938fa8a707f3d1bf
- **25.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0cdfcf4811644fefb305d8918b658cfa
- **25.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec14a69e40b74a268e7a80e9b683c4ea
- **25.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: bc7388f306d04166bf1c3dce8019988d
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 56fa21ee3eb04627bf311d1726885ec6
- **26.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4966df8fa97a466984f58d5df311c545
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e3a173e3ecf44575aad6b210a9085a00
- **26.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b762c10347c640318ce67449ae4f631a
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b7c94a8bcee14dc1832b4fdf60f930c0
- **26.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bae22854ee85417f848ceacfdbd7d49b
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e1660ebad364970ad0096ab1f290ce5
- **26.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: f98e11ba40c6411aa9de37021cda7b00
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c6f72ca14e0047d4810b8c926d783169
- **26.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a39acee7825145928735c947adfad2b4
- **27.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f3c6f9ead6be4932903e86bbaf3c4017
- **27.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 6152601be0784598bdaac01b639c8e27
- **27.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e77ed8fe734f4c96a22bad12223c3d12
- **27.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d08610e0251c495c8e7312f8f7c7b9a6
- **27.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b015865cd414690a58df806e32f8c29
- **27.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d08b987cf638477da5d79039b8d68511
- **27.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 152b246960b84acabce4c84311ba6191
- **27.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d9674e669872499ebab9a59b9ee23c63
- **27.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9714c0fb68524144a1cff679331e047c
- **27.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: af3c1b2b8af945a1bd0cb4dfc2da7155
- **28.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 494658c9b51942df9e137f40a58a2e3f
- **28.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7335bb375374f8297337de2313c793e
- **28.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77a172147d2f4d65921a9e441142778b
- **28.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e4a7d7139afc4c9fa0570fbbe9a8863b
- **28.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53d8de678a624b058722eb49c045532c
- **28.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f1986a7fab8b4483994141ff9906c902
- **28.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d8c4e36a3e04198bc26e1240c04bf83
- **28.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d869eabd5d20458eb9fcc2eb195ba9d2
- **28.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 11ceeb0885fe4a859b5da045359174eb
- **28.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 15aabf4c7c2545b5bd800d1a883dcf9b
- **29.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 504167447bcf48d88efabebbdaa1e8f3
- **29.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: be7b8a36996244889a97ca4a24975404
- **29.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 98a5c54d8883444cb229494701da354c
- **29.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f3c1e91591444f3ab921d559d39491b7
- **29.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 03dbfc8bc295443cb6561e988f920347
- **29.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 91189d9a3b874c2f8d68ad989957028f
- **29.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a843204fddb249bfb248df32879b093a
- **29.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc2da9af741f437ab73f2ac9e602825b
- **29.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 378bdbf8412140ee8fb8e0cbf98b6871
- **29.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 810dfde9e75e47ae8985570449c3da1c
- **30.26s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 3397c35d25274417ad65371e25cca656
- **30.26s | G4** Inputs released during interruption; refs: 74936101fb854d1882f50db68d531130

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 2; Not applicable: 6; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `unavailable`; classification duration: `1.143s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `30s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `43.855s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|

Codex reported 0 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


